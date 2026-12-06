"""Wire schema shared by model generation, validation, CLI, and exports."""


def obj(properties):
    return {"type": "object", "properties": properties,
            "required": list(properties), "additionalProperties": False}


TEXT = {"type": "string"}
INTEGER = {"type": "integer"}
STRINGS = {"type": "array", "items": TEXT}
QUESTION_SCHEMA = obj({
    "family_id": TEXT, "topic": TEXT, "concepts": STRINGS,
    "kind": {"type": "string", "enum": ["write", "trace", "debug", "complete", "explain", "improve", "mcq", "project"]},
    "difficulty": INTEGER, "title": TEXT, "prompt": TEXT,
    "starter_code": TEXT, "sample_input": TEXT, "solution_code": TEXT,
    "expected_stdout": TEXT, "check_stdout": {"type": "boolean"},
    "answer": TEXT, "explanation": TEXT, "hints": STRINGS,
    "mistakes": STRINGS, "alternatives": STRINGS,
    "rubric": {"type": "array", "items": obj({"criterion": TEXT, "weight": INTEGER})},
    "tests": {"type": "array", "items": obj({"name": TEXT, "code": TEXT})},
    "estimated_minutes": INTEGER, "choices": STRINGS, "correct_choice": INTEGER,
})
GENERATION_SCHEMA = obj({"questions": {"type": "array", "items": QUESTION_SCHEMA}})


def schema_errors(value, schema, path="root"):
    """Small strict JSON validator; no runtime dependency on a schema package."""
    errors = []
    kind = schema.get("type")
    expected = {"object": dict, "array": list, "string": str, "integer": int, "boolean": bool}
    if type(value) is not expected[kind]:
        return [f"{path}: expected {kind}"]
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: unsupported value")
    if kind == "object":
        props = schema["properties"]
        for name in schema.get("required", []):
            if name not in value:
                errors.append(f"{path}.{name}: missing")
        if schema.get("additionalProperties") is False:
            errors.extend(f"{path}.{name}: unknown" for name in value if name not in props)
        for name in props.keys() & value.keys():
            errors.extend(schema_errors(value[name], props[name], f"{path}.{name}"))
    elif kind == "array":
        for i, item in enumerate(value):
            errors.extend(schema_errors(item, schema["items"], f"{path}[{i}]"))
    return errors
