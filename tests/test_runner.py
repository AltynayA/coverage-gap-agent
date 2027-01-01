from src.agent.runner import run_tests

SOURCE = """\
def sign(x):
    if x > 0:
        return "positive"
    return "other"
"""


def make_project(root, test_code):
    (root / "src").mkdir()
    (root / "tests").mkdir()
    (root / "src" / "sample.py").write_text(SOURCE)
    (root / "tests" / "test_sample.py").write_text(
        "from sample import sign\n\n" + test_code
    )


def test_reports_gaps(tmp_path):
    make_project(tmp_path, "def test_a():\n    assert sign(1) == 'positive'\n")
    result = run_tests(tmp_path)
    assert result.passed
    [info] = result.files.values()
    assert info.missing_lines == [4]
    assert info.missing_branches == [[2, 4]]
    assert result.line_percent == 75.0
    assert result.branch_percent == 50.0


def test_reports_failure_text(tmp_path):
    make_project(tmp_path, "def test_a():\n    assert sign(1) == 'wrong'\n")
    result = run_tests(tmp_path)
    assert not result.passed
    assert "wrong" in result.output


def test_timeout(tmp_path):
    make_project(tmp_path, "def test_a():\n    while True:\n        pass\n")
    result = run_tests(tmp_path, timeout=5)
    assert result.timed_out
