# build prompts and read code from replies

import re

CODE_BLOCK = re.compile(r"```(?:python)?[ \t]*\n(.*?)```", re.DOTALL)


def build_prompt(module, source, missing_lines, missing_branches):
    numbered = "\n".join(
        f"{number:>4}: {line}" for number, line in enumerate(source.splitlines(), 1)
    )
    text = (
        f"Write pytest tests for the module `{module}`.\n"
        f"Lines not executed yet: {missing_lines}\n"
        f"Branches not taken yet (from line, to line): {missing_branches}\n"
        "Every test must assert the expected result.\n"
        f"Import from `{module}`.\n"
        "Reply with one Python code block and nothing else.\n\n"
        f"{numbered}\n"
    )
    return [{"role": "user", "content": text}]


def extract_code(reply_text):
    match = CODE_BLOCK.search(reply_text)
    if not match:
        raise ValueError("The reply has no Python code block")
    return match.group(1)
