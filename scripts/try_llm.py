# one real round: measure, ask the model, save the test, measure again

from datetime import datetime
from pathlib import Path

from agent.llm import LLMClient
from agent.prompts import build_prompt, extract_code
from agent.runner import run_tests

PROJECT = Path("examples/discount")
SOURCE_FILE = "src/demo/discount.py"


def main():
    generated = PROJECT / "tests" / "test_generated.py"
    generated.unlink(missing_ok=True)

    before = run_tests(PROJECT)
    gaps = before.files[SOURCE_FILE]

    run_id = datetime.now().astimezone().strftime("%Y%m%d-%H%M%S")
    client = LLMClient(Path("runs") / f"{run_id}.jsonl")
    messages = build_prompt(
        "demo.discount",
        (PROJECT / SOURCE_FILE).read_text(),
        gaps.missing_lines,
        gaps.missing_branches,
    )
    reply = client.ask(messages)
    generated.write_text(extract_code(reply.text))

    after = run_tests(PROJECT)
    print(f"Tests passed: {after.passed}")
    print(f"Lines: {before.line_percent}% -> {after.line_percent}%")
    print(f"Branches: {before.branch_percent}% -> {after.branch_percent}%")
    print(f"Log: {client.log_file}")
    if not after.passed:
        print(after.output)


if __name__ == "__main__":
    main()
