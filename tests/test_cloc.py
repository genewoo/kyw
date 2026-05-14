"""Unit tests for cloc-based language detection."""

from kyw.cloc import _parse_cloc_csv, detect_by_cloc


CLOC_GO_OUTPUT = """\
files,language,blank,comment,code
1,Go,19,15,256
1,SUM,19,15,256
"""

CLOC_TYPESCRIPT_OUTPUT = """\
files,language,blank,comment,code
303,TypeScript,11702,7400,62393
16,JavaScript,807,593,4906
441,Markdown,33612,189,94698
1,SUM,303,11702,7400
"""

CLOC_CPP_OUTPUT = """\
files,language,blank,comment,code
39,C++,10837,4010,52333
9,C,8756,2435,35922
39,C/C++ Header,7158,7283,34636
1,SUM,87,26751,13728
"""

CLOC_MIXED_OUTPUT = """\
files,language,blank,comment,code
22,Go,567,547,4271
16,Python,418,466,1246
1,HTML,382,0,2261
1,SUM,39,1367,7778
"""

CLOC_JSON_ONLY = """\
files,language,blank,comment,code
81,JSON,0,0,196689
1,SUM,81,0,196689
"""

CLOC_MARKDOWN_ONLY = """\
files,language,blank,comment,code
37,Markdown,2282,378,4941
1,SUM,37,2282,4941
"""

CLOC_EMPTY = ""


def test_parse_go():
    assert _parse_cloc_csv(CLOC_GO_OUTPUT) == "go"


def test_parse_typescript_to_node():
    assert _parse_cloc_csv(CLOC_TYPESCRIPT_OUTPUT) == "node"


def test_parse_cpp():
    assert _parse_cloc_csv(CLOC_CPP_OUTPUT) == "cpp"


def test_parse_mixed_top_wins():
    assert _parse_cloc_csv(CLOC_MIXED_OUTPUT) == "go"


def test_parse_json_only():
    assert _parse_cloc_csv(CLOC_JSON_ONLY) is None


def test_parse_markdown_only():
    assert _parse_cloc_csv(CLOC_MARKDOWN_ONLY) is None


def test_parse_empty():
    assert _parse_cloc_csv(CLOC_EMPTY) is None


def test_detect_by_cloc_integration(tmp_path):
    """Test with a real directory containing a Go file."""
    (tmp_path / "main.go").write_text("package main\n\nfunc main() {}\n")
    result = detect_by_cloc(tmp_path)
    assert result == "go"
