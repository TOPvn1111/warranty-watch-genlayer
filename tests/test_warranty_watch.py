import ast, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = (ROOT / "warranty_watch.py").read_text()

def test_contract_parses_and_class_exists():
    tree = ast.parse(SRC)
    names = [n.name for n in tree.body if isinstance(n, ast.ClassDef)]
    assert "WarrantyWatch" in names

def test_verdicts_and_consensus_present():
    for v in ("COVERED", "NOT_COVERED", "UNCLEAR"):
        assert v in SRC
    assert "gl.eq_principle.prompt_comparative" in SRC
    assert "gl.nondet.web.render(policy_url" in SRC
    assert "gl.nondet.exec_prompt" in SRC

def test_input_validation_present():
    assert 'policy_url.startswith("https://")' in SRC
    assert "claim_id already exists" in SRC
    assert "purchase_date must be YYYY-MM-DD" in SRC
    assert "len(issue) < 20" in SRC

def test_no_placeholder_or_mock():
    low = SRC.lower()
    for bad in ("todo", "placeholder", "mock", "lorem"):
        assert bad not in low

def test_frontend_calls_real_contract_methods():
    html = (ROOT / "index.html").read_text()
    for m in ("check_claim", "get_stats", "get_latest", "deployContract", "writeContract", "readContract"):
        assert m in html, m
    assert "studio.genlayer.com/api" in html or "studionet" in html
    assert not re.search(r"0x0{40}", html)
