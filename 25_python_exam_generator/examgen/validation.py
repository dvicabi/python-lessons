"""Syntax and teaching checks. Static analysis is NOT a Python sandbox."""
import ast
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from difflib import SequenceMatcher

from .curriculum import topic_closure
from .schema import QUESTION_SCHEMA, schema_errors

NODE_TOPICS = {
    ast.If: "conditions", ast.IfExp: "conditions", ast.While: "while",
    ast.For: "for", ast.List: "lists", ast.Dict: "dicts", ast.Set: "sets",
    ast.Tuple: "tuples", ast.ListComp: "comprehensions", ast.SetComp: "comprehensions",
    ast.DictComp: "comprehensions", ast.GeneratorExp: "iterators", ast.Lambda: "lambda",
    ast.Try: "exceptions", ast.Raise: "exceptions", ast.Yield: "iterators",
    ast.YieldFrom: "iterators", ast.Global: "scope", ast.Nonlocal: "scope",
    ast.Compare: "conditions", ast.BoolOp: "conditions",
}
MODULE_TOPICS = {"numpy": "numpy", "pandas": "pandas", "matplotlib": "matplotlib",
                 "seaborn": "seaborn", "abc": "advanced_oop", "io": "files"}
ALLOWED_MODULES = set(MODULE_TOPICS) | {"math", "random", "statistics", "itertools",
    "collections", "json", "datetime", "functools", "decimal", "fractions", "typing"}
ADVANCED_BUILTINS = {"sum", "min", "max", "any", "all", "enumerate", "zip", "reversed", "sorted"}
DANGEROUS_CALLS = {"exec", "eval", "compile", "__import__", "globals", "locals",
                   "getattr", "setattr", "delattr", "vars", "breakpoint", "exit", "quit"}
DANGEROUS_ATTRIBUTES = {"__globals__", "__subclasses__", "__mro__", "__bases__",
                        "__code__", "__builtins__", "__getattribute__"}


def fingerprint(question):
    text = json.dumps({key: question.get(key, "") for key in
                       ["prompt", "starter_code", "sample_input", "choices"]}, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()


def normalized_statement(question):
    # Conservative heuristic: numbers/identifiers alone do not make a new task.
    text = question.get("prompt", "").lower()
    text = re.sub(r"\b\d+(?:\.\d+)?\b", "#", text)
    text = re.sub(r"\b[a-z_][a-z_0-9]*\b", "VAR", text)
    return " ".join(text.split())


def too_similar(left, right):
    a, b = normalized_statement(left), normalized_statement(right)
    # A neutral tracing instruction is shared by many genuinely different programs.
    # Only compare prose as a semantic near-duplicate when their code skeletons
    # also match. This is a conservative heuristic, not an equivalence proof.
    left_code = left.get("starter_code") or left.get("solution_code")
    right_code = right.get("starter_code") or right.get("solution_code")
    if left_code and right_code and _code_shape(left_code) != _code_shape(right_code):
        return False
    return a == b or (min(len(a), len(b)) > 60 and SequenceMatcher(None, a, b).ratio() >= .88)


def _code_shape(code):
    class Normalize(ast.NodeTransformer):
        def visit_Name(self, node):
            return ast.copy_location(ast.Name(id="name", ctx=node.ctx), node)

        def visit_Constant(self, node):
            return ast.copy_location(ast.Constant(value=type(node.value).__name__), node)

        def visit_arg(self, node):
            return ast.copy_location(ast.arg(arg="argument", annotation=None), node)

        def visit_FunctionDef(self, node):
            self.generic_visit(node)
            node.name = "function"
            return node

        def visit_ClassDef(self, node):
            self.generic_visit(node)
            node.name = "class_name"
            return node
    try:
        shape = ast.dump(Normalize().visit(ast.parse(code)), include_attributes=False)
    except (SyntaxError, RecursionError):
        shape = code
    return hashlib.sha256(shape.encode()).digest()


class CodeInspector(ast.NodeVisitor):
    def __init__(self):
        self.topics, self.constructs, self.errors = set(), set(), []
        self.depth = self.max_depth = self.class_depth = 0
        self.function_names = []
        self.method_receivers = []
        self.literal_types = {}
        self.import_aliases = {}

    def generic_visit(self, node):
        if type(node) in NODE_TOPICS:
            self.topics.add(NODE_TOPICS[type(node)])
        if isinstance(node, (ast.Break, ast.Continue, ast.Global, ast.Nonlocal)):
            self.constructs.add(type(node).__name__.lower())
        super().generic_visit(node)

    def visit_For(self, node):
        self.topics.add("for")
        self._loop(node)

    def visit_While(self, node):
        self.topics.add("while")
        self._loop(node)

    def visit_AsyncFor(self, node):
        self.errors.append("async אינו מכוסה במפת הלימוד הנוכחית")

    def visit_AsyncWith(self, node):
        self.errors.append("async אינו מכוסה במפת הלימוד הנוכחית")

    def _known_type(self, node):
        if isinstance(node, ast.Constant):
            return type(node.value)
        if isinstance(node, ast.Name):
            return self.literal_types.get(node.id)
        if isinstance(node, ast.List):
            return list
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            return self._known_type(node.operand)
        return None

    def visit_Assign(self, node):
        self.topics.add("variables")
        for target in node.targets:
            if isinstance(target, ast.Name):
                self.literal_types[target.id] = self._known_type(node.value)
        self.generic_visit(node)

    def visit_AnnAssign(self, node):
        self.topics.add("variables")
        if isinstance(node.target, ast.Name):
            self.literal_types[node.target.id] = self._known_type(node.value)
        self.generic_visit(node)

    def visit_NamedExpr(self, node):
        self.errors.append("ביטוי השמה := אינו מכוסה במפת הלימוד הנוכחית")
        self.generic_visit(node)

    def visit_BinOp(self, node):
        left, right = self._known_type(node.left), self._known_type(node.right)
        # + and * are overloaded: do not label every string/list operation arithmetic.
        if isinstance(node.op, (ast.Add, ast.Mult)) and str in (left, right):
            self.topics.add("strings")
        elif isinstance(node.op, (ast.Add, ast.Mult)) and list in (left, right):
            self.topics.add("lists")
        elif not isinstance(node.op, (ast.Add, ast.Mult)) or (left in (int, float) and right in (int, float)):
            self.topics.add("arithmetic")
        self.generic_visit(node)

    def visit_AugAssign(self, node):
        self.topics.add("variables")
        left, right = self._known_type(node.target), self._known_type(node.value)
        if isinstance(node.op, (ast.Add, ast.Mult)) and str in (left, right):
            self.topics.add("strings")
        elif isinstance(node.op, (ast.Add, ast.Mult)) and list in (left, right):
            self.topics.add("lists")
        elif not isinstance(node.op, (ast.Add, ast.Mult)) or (left in (int, float) and right in (int, float)):
            self.topics.add("arithmetic")
        self.generic_visit(node)

    def visit_UnaryOp(self, node):
        if isinstance(node.op, ast.Not):
            self.topics.add("conditions")
        # A negative literal is a value, not evidence of an advanced arithmetic task.
        self.generic_visit(node)

    def visit_List(self, node):
        if any(isinstance(item, ast.List) for item in node.elts):
            self.topics.add("matrices")
        self.generic_visit(node)

    def _comprehension(self, node):
        self.topics.add("iterators" if isinstance(node, ast.GeneratorExp) else "comprehensions")
        self.topics.add("for")
        prior = self.depth
        for gen in node.generators:
            if gen.is_async:
                self.errors.append("async אינו מכוסה במפת הלימוד הנוכחית")
            self.depth += 1
            self.max_depth = max(self.max_depth, self.depth)
            if self.depth > 1:
                self.topics.add("nested_loops")
            self.visit(gen.target)
            self.visit(gen.iter)
            for condition in gen.ifs:
                self.topics.add("conditions")
                self.visit(condition)
        if isinstance(node, ast.DictComp):
            self.topics.add("dicts")
            self.visit(node.key)
            self.visit(node.value)
        else:
            if isinstance(node, ast.SetComp):
                self.topics.add("sets")
            elif isinstance(node, ast.ListComp):
                self.topics.add("lists")
            self.visit(node.elt)
        self.depth = prior

    visit_ListComp = _comprehension
    visit_SetComp = _comprehension
    visit_DictComp = _comprehension
    visit_GeneratorExp = _comprehension

    def _loop(self, node):
        self.depth += 1
        self.max_depth = max(self.depth, self.max_depth)
        if self.depth > 1:
            self.topics.add("nested_loops")
        self.generic_visit(node)
        self.depth -= 1

    def visit_FunctionDef(self, node):
        self.topics.add("oop" if self.class_depth else "functions")
        if node.decorator_list:
            self.constructs.add("decorators")
            self.topics.add("advanced_oop" if self.class_depth else "functions")
        if node.args.vararg or node.args.kwarg:
            self.topics.add("advanced_arguments")
        old_depth = self.depth
        old_types = self.literal_types.copy()
        for argument in node.args.posonlyargs + node.args.args + node.args.kwonlyargs:
            self.literal_types.pop(argument.arg, None)
        self.depth = 0
        self.function_names.append(node.name)
        receiver = node.args.args[0].arg if self.class_depth and node.args.args else None
        self.method_receivers.append(receiver)
        self.generic_visit(node)
        self.method_receivers.pop()
        self.function_names.pop()
        self.depth = old_depth
        self.literal_types = old_types

    def visit_AsyncFunctionDef(self, node):
        self.errors.append("async אינו מכוסה במפת הלימוד הנוכחית")

    def visit_ClassDef(self, node):
        self.topics.add("oop")
        if node.bases:
            self.topics.add("inheritance")
        if len(node.bases) > 1 or node.decorator_list:
            self.topics.add("advanced_oop")
        if node.decorator_list:
            self.constructs.add("decorators")
        self.class_depth += 1
        self.generic_visit(node)
        self.class_depth -= 1

    def visit_Call(self, node):
        if isinstance(node.func, ast.Name):
            name = node.func.id
            if name in DANGEROUS_CALLS:
                self.errors.append(f"קריאה שאינה מתאימה לשאלת תרגול: {name}")
            if name in self.function_names:
                self.topics.add("recursion")
            if name in ADVANCED_BUILTINS:
                self.topics.add("builtins")
            if name == "sorted":
                self.constructs.add("sort")
            for method, topic in [("input", "input"), ("set", "sets"), ("dict", "dicts"),
                                   ("tuple", "tuples"), ("list", "lists"), ("open", "files")]:
                if name == method:
                    self.topics.add(topic)
            if name == "open":
                mode = node.args[1] if len(node.args) > 1 else next((k.value for k in node.keywords if k.arg == "mode"), None)
                if mode is not None and (not isinstance(mode, ast.Constant) or not isinstance(mode.value, str)
                                         or any(c in mode.value for c in "wax+")):
                    self.constructs.add("file_write")
        if any(isinstance(arg, ast.Starred) for arg in node.args) or any(k.arg is None for k in node.keywords):
            self.topics.add("advanced_arguments")
        if isinstance(node.func, ast.Attribute) and node.func.attr in {"sort", "sorted"}:
            self.constructs.add("sort")
            self.topics.add("builtins")
        if (isinstance(node.func, ast.Attribute) and self.function_names
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == self.method_receivers[-1]
                and node.func.attr == self.function_names[-1]):
            self.topics.add("recursion")
        self.generic_visit(node)

    def visit_Attribute(self, node):
        if node.attr in DANGEROUS_ATTRIBUTES:
            self.errors.append(f"גישה פנימית אסורה: {node.attr}")
        if node.attr in {"save", "savefig", "to_csv", "to_excel", "write_text", "write_bytes", "write", "writelines", "truncate"}:
            self.constructs.add("file_write")
        if (node.attr == "random" and isinstance(node.value, ast.Name)
                and self.import_aliases.get(node.value.id) == "numpy"):
            self.topics.add("numpy_random")
        self.generic_visit(node)

    def visit_With(self, node):
        self.constructs.add("with")
        self.generic_visit(node)

    def visit_Import(self, node):
        self._imports([a.name for a in node.names])
        for alias in node.names:
            self.import_aliases[alias.asname or alias.name.split(".")[0]] = alias.name

    def visit_ImportFrom(self, node):
        self._imports([node.module or ""])
        if node.module == "numpy" and any(a.name == "random" for a in node.names):
            self.topics.add("numpy_random")

    def _imports(self, modules):
        self.topics.add("modules")
        self.constructs.add("imports")
        for module in modules:
            root = module.split(".")[0]
            if root not in ALLOWED_MODULES:
                self.errors.append(f"מודול אינו נתמך בתרגול: {module}")
            if root in MODULE_TOPICS:
                self.topics.add(MODULE_TOPICS[root])
            if module.startswith("numpy.random"):
                self.topics.add("numpy_random")


def inspect_code(code):
    inspector = CodeInspector()
    inspector.visit(ast.parse(code))
    return inspector


def validate_question(q, config, curriculum):
    errors = schema_errors(q, QUESTION_SCHEMA)
    if errors:
        return errors, []
    warnings = []
    learned = set(config["learned_topics"])
    if q["topic"] not in config["topics"]:
        errors.append("השאלה אינה בנושא יעד שנבחר")
    if q["kind"] not in config["kinds"]:
        errors.append("סוג השאלה אינו ברשימה שנבחרה")
    if not config["difficulty_min"] <= q["difficulty"] <= config["difficulty_max"]:
        errors.append("רמת הקושי מחוץ לטווח המבוקש")
    try:
        required = topic_closure(q["concepts"] + [q["topic"]], curriculum)
        if required - learned:
            errors.append("דרישות קדם שלא נלמדו: " + ", ".join(sorted(required - learned)))
        if required & set(config["blocked_constructs"]):
            errors.append("השאלה דורשת נושאים שנחסמו: " + ", ".join(sorted(required & set(config["blocked_constructs"]))))
    except ValueError as exc:
        errors.append(str(exc))
        required = set()
    for name in ["family_id", "title", "prompt", "answer", "explanation"]:
        if not q[name].strip():
            errors.append(f"חסר שדה תוכן: {name}")
    if len(q["prompt"]) > 16000 or len(q["solution_code"]) > 30000:
        errors.append("השאלה גדולה ממגבלת התוכן")
    if len(q["hints"]) < 3 or not q["mistakes"] or not q["alternatives"]:
        errors.append("נדרשים שלושה רמזים, טעויות נפוצות ודרך חלופית")
    if any(not text.strip() for key in ("hints", "mistakes", "alternatives") for text in q[key]):
        errors.append("רמזים, טעויות ודרכים חלופיות חייבים לכלול תוכן")
    if not q["rubric"] or sum(r["weight"] for r in q["rubric"]) != 100 or any(r["weight"] <= 0 for r in q["rubric"]):
        errors.append("משקלי המחוון חייבים להיות חיוביים ולהסתכם ב־100")
    if any(not r["criterion"].strip() for r in q["rubric"]):
        errors.append("כל סעיף במחוון חייב לכלול תיאור")
    if not 1 <= q["estimated_minutes"] <= 240:
        errors.append("משך שאלה לא תקין")
    if q["kind"] == "mcq":
        if len(q["choices"]) < 3 or len(set(q["choices"])) != len(q["choices"]):
            errors.append("נדרשות לפחות שלוש תשובות שונות")
        if not 0 <= q["correct_choice"] < len(q["choices"]):
            errors.append("מפתח התשובה אינו תקין")
    elif q["choices"] or q["correct_choice"] != -1:
        errors.append("אפשרויות תשובה שייכות רק לשאלה אמריקאית")
    if q["kind"] in {"trace", "debug", "complete", "improve"} and not q["starter_code"]:
        errors.append("סוג שאלה זה מחייב קוד לתלמיד")
    if q["kind"] not in {"mcq", "explain"} and not q["solution_code"]:
        errors.append("נדרש פתרון קוד")
    if q["solution_code"] and not q["tests"] and not q["check_stdout"]:
        errors.append("פתרון קוד דורש בדיקות או בדיקת פלט מדויק")
    if q["check_stdout"] and not q["solution_code"]:
        errors.append("בדיקת פלט מחייבת פתרון קוד")
    if not q["check_stdout"] and q["expected_stdout"]:
        errors.append("פלט צפוי הוגדר ללא הפעלת בדיקת פלט")
    if q["kind"] == "trace":
        if q["starter_code"] != q["solution_code"]:
            errors.append("שאלת מעקב מחייבת פתרון קוד הזהה לקוד התלמיד")
        if not q["check_stdout"]:
            errors.append("שאלת מעקב מחייבת בדיקת פלט")
        if q["answer"].rstrip("\n") != q["expected_stdout"].rstrip("\n"):
            errors.append("מפתח שאלת המעקב אינו תואם לפלט הצפוי")
    for field in ["solution_code", "starter_code"]:
        if not q[field]:
            continue
        try:
            inspector = inspect_code(q[field])
        except (SyntaxError, RecursionError) as exc:
            # Fail closed: one syntax error must not hide forbidden constructs elsewhere.
            # Completion uses syntactically valid ... placeholders; debug tasks use logic/runtime defects.
            errors.append(f"{field}: קוד לא תקין ({getattr(exc, 'lineno', '?')})")
            continue
        errors.extend(inspector.errors)
        if inspector.topics - learned:
            errors.append(f"{field}: שימוש בכלים שלא נלמדו: " + ", ".join(sorted(inspector.topics - learned)))
        blocked = (inspector.constructs | inspector.topics) & set(config["blocked_constructs"])
        if blocked:
            errors.append("כלים אסורים: " + ", ".join(sorted(blocked)))
        if inspector.max_depth > config["max_loop_depth"]:
            errors.append("עומק קינון הלולאות חורג מהמותר")
        undeclared = inspector.topics - required
        if undeclared:
            warnings.append(f"{field}: כלים מזוהים שאינם מצוינים במושגי השאלה: " + ", ".join(sorted(undeclared)))
    for test in q["tests"]:
        try:
            ast.parse(test["code"])
        except (SyntaxError, RecursionError):
            errors.append(f"בדיקה לא תקינה: {test['name']}")
    return list(dict.fromkeys(errors)), list(dict.fromkeys(warnings))


def verify_trusted_question(q, timeout=18):
    """Execute ONLY reviewed repository source: factories or authored/*.json.

    Timeout and temporary directory are reliability limits, not a security sandbox.
    Imported uploads and model output never call this function. Authored source
    is executed only through the explicit repository verification command.
    """
    if not q["solution_code"]:
        return {"status": "manual_review", "checks": ["schema", "curriculum"],
                "warnings": ["תשובה עיונית נבדקת באמצעות המחוון"]}
    code = q["solution_code"] + "\n" + "\n".join(t["code"] for t in q["tests"])
    env = {k: v for k, v in os.environ.items() if k in {"PATH", "SYSTEMROOT", "WINDIR", "TMPDIR"}}
    env.update({"PYTHONIOENCODING": "utf-8", "MPLBACKEND": "Agg", "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1"})
    with tempfile.TemporaryDirectory(prefix="exam-check-") as tmp:
        env["MPLCONFIGDIR"] = tmp
        try:
            result = subprocess.run([sys.executable, "-c", code], input=q.get("sample_input", ""),
                                    text=True, capture_output=True, cwd=tmp, env=env, timeout=timeout)
        except subprocess.TimeoutExpired:
            return {"status": "failed", "checks": [], "warnings": ["בדיקת הפתרון חרגה ממגבלת הזמן"]}
    if result.returncode:
        missing = re.search(r"ModuleNotFoundError: No module named '([^']+)'", result.stderr)
        if missing:
            return {"status": "dependency_missing", "checks": ["schema", "curriculum", "syntax"],
                    "warnings": ["חסרה ספריית בדיקה: " + missing.group(1)]}
        return {"status": "failed", "checks": [], "warnings": [result.stderr[-1800:]]}
    if q.get("check_stdout") and result.stdout != q["expected_stdout"]:
        return {"status": "failed", "checks": [], "warnings": ["הפלט אינו תואם את מפתח התשובה"]}
    checks = ["schema", "curriculum", "syntax"]
    if q["tests"]:
        checks.append("reference_tests")
    if q.get("check_stdout"):
        checks.append("stdout")
    return {"status": "passed", "checks": checks, "warnings": []}
