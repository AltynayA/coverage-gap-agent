# run pytest under SlipCover and report results and coverage gaps (cga-13)
import json
import os
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class FileCoverage:
    missing_lines: list
    missing_branches: list  # [from_line, to_line] pairs
    covered_lines: int
    covered_branches: int

    @property
    def total_lines(self):
        return self.covered_lines + len(self.missing_lines)

    @property
    def total_branches(self):
        return self.covered_branches + len(self.missing_branches)


@dataclass
class RunResult:
    passed: bool
    output: str  # pytest text, used later as error feedback
    files: dict = field(default_factory=dict)
    timed_out: bool = False

    @property
    def line_percent(self):
        return _percent(
            sum(f.covered_lines for f in self.files.values()),
            sum(f.total_lines for f in self.files.values()),
        )

    @property
    def branch_percent(self):
        return _percent(
            sum(f.covered_branches for f in self.files.values()),
            sum(f.total_branches for f in self.files.values()),
        )


def _percent(covered, total):
    return round(100 * covered / total, 1) if total else 100.0


def run_tests(project, source="src", tests="tests", timeout=60):
    # Run the tests of a project, all paths are relative to `project`
    project = Path(project).resolve()
    env = os.environ.copy()
    env["PYTHONPATH"] = os.pathsep.join(
        p for p in (str(project / source), env.get("PYTHONPATH")) if p
    )

    with tempfile.TemporaryDirectory() as tmp:
        report = Path(tmp) / "coverage.json"
        command = [
            sys.executable,
            "-m",
            "slipcover",
            "--branch",
            "--source",
            source,
            "--json",
            "--out",
            str(report),
            "-m",
            "pytest",
            tests,
            "-q",
        ]
        try:
            done = subprocess.run(
                command,
                check=False,
                cwd=project,
                env=env,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            return RunResult(False, f"Timed out after {timeout} s", timed_out=True)

        output = done.stdout + done.stderr
        if not report.exists():
            return RunResult(False, output)
        data = json.loads(report.read_text())

    files = {
        name: FileCoverage(
            missing_lines=info["missing_lines"],
            missing_branches=info.get("missing_branches", []),
            covered_lines=len(info["executed_lines"]),
            covered_branches=len(info.get("executed_branches", [])),
        )
        for name, info in data["files"].items()
        if (project / name).read_text().strip()
    }
    return RunResult(done.returncode == 0, output, files)
