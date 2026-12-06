"""Regression tests for the actual GitHub-native generation path."""
import ast
import json
from pathlib import Path
import random
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from examgen.github_exams import (TRACKS, save_request, normalize_request, request_from_event,
                                  prose, build_request, history)
from examgen import github_families
from examgen.catalog import FAMILIES
from examgen.config import GenerationError
from examgen.validation import validate_question, verify_trusted_question
from examgen.curriculum import load_curriculum

def request(track, **kwargs):
    return {"version":1,"track":track,"publication":"practice",
            "config":{"seed":"native-smoke-"+track, **kwargs}}

def main():
    test_configs=[
        request("school_read",profile="school_loops",topics=["for","while"],difficulty_min=4,difficulty_max=4,question_count=4,duration_minutes=60),
        request("school_write",profile="school_lists",topics=["for","lists"],difficulty_min=4,difficulty_max=4,question_count=4,duration_minutes=60),
        request("university_read",profile="university_core",topics=["recursion","functions","dicts","oop"],question_count=4,duration_minutes=120),
        request("university_write",profile="sample_exam",variants=2,duration_minutes=120),
    ]
    assert "seven! XY" in prose("mask('seven! XY') מחזירה תוצאה.")
    assert "seven!\n\nXY" not in prose("mask('seven! XY') מחזירה תוצאה.")
    total=0
    with tempfile.TemporaryDirectory() as tmp:
        output=Path(tmp)
        for index,raw in enumerate(test_configs):
            mid=f"demo-{index}"
            m=save_request(raw,mid,output)
            p=output/m["path"]
            assert m["validation"]=="passed"
            assert save_request(raw,mid,output)==m
            for v in m["variants"]:
                label=v["label"]
                data=json.loads((p/f"teacher_{label}.json").read_text())
                questions=data["variants"][0]["questions"]
                assert len(questions)==4
                assert sum(q["points"] for q in questions)==100
                assert all(q["kind"]==TRACKS[m["track"]][1] for q in questions)
                assert all(q["validation"]["status"]=="passed" for q in questions)
                assert len({q["title"] for q in questions})==4
                if m["academic_format"]:
                    assert [q["points"] for q in questions]==[20,15,35,30]
                    assert [sum(isinstance(n,ast.FunctionDef) for n in ast.parse(q["starter_code"]).body) for q in questions]==[1,1,2,2]
                if m["track"]=="school_read":
                    for q in questions:
                        tree=ast.parse(q["starter_code"])
                        loops=[n for n in ast.walk(tree) if isinstance(n,(ast.For,ast.While))]
                        assert len(loops)==1
                        assert sum(isinstance(n,ast.If) for n in loops[0].body)>=2
                        assert any(isinstance(n,ast.If) and any(isinstance(c,ast.If) for c in n.body) for n in loops[0].body)
                student=json.loads((p/f"exam_{label}.json").read_text())
                assert all("solution_code" not in q and "answer" not in q and "tests" not in q for q in student["questions"])
                total+=len(questions)
        raw=request("school_read",profile="school_start",topics=["output"],question_count=1,duration_minutes=15)
        raw["publication"]="student_only"
        m=save_request(raw,"demo-private-files",output)
        p=output/m["path"]
        assert not list(p.glob("solution*")) and not list(p.glob("teacher*")) and not list(p.glob("guide*"))
        assert all("answer" not in q for q in history(output))
        try:
            request_from_event({"issue":{"user":{"login":"visitor"},"author_association":"NONE","title":"[EXAMGEN] X","body":"{}","number":999}},"issues","visitor")
        except GenerationError:
            pass
        else:
            raise AssertionError("untrusted user accepted")
        try:
            normalize_request({**test_configs[0],"config":{**test_configs[0]["config"],"kinds":["write"]}})
        except GenerationError:
            pass
        else:
            raise AssertionError("mixed mode accepted")
    # Exercise every new factory over multiple seeds, independent of the samples.
    curriculum=load_curriculum()
    refs=0
    for f in FAMILIES:
        if not f["id"].startswith(("github_","academic_")):
            continue
        for kind in f["kinds"]:
            for seed in [0,1,2,3,4]:
                q=f["build"](random.Random(seed),kind)
                cfg=normalize_request(request("university_read" if kind=="trace" else "university_write",
                      profile="university_core",topics=[f["topic"]],question_count=1))[3]
                errors,notes=validate_question(q,cfg,curriculum)
                assert not errors,(f["id"],errors)
                result=verify_trusted_question(q)
                assert result["status"]=="passed",(f["id"],result)
                refs+=1
    print(f"GitHub-native smoke passed: {total} questions across 4 tracks, {refs} reference executions, idempotence, publication, owner gate and exact academic format.")

if __name__=="__main__":
    main()
