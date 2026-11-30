"""learning-sandbox 的示例脚本。

这个文件是专门留着被改的：第 4 步练分支和 PR、第 5 步练 CI，都从它下手。
"""

import sys


def greet(name: str) -> str:
    """返回一句问候语。

    Args:
        name: 要问候的人，空字符串会被当成「世界」。

    Returns:
        形如 "你好，世界！" 的字符串。
    """
    target = name.strip() or "世界"
    return f"你好，{target}！"


def main(argv: list[str]) -> int:
    name = argv[1] if len(argv) > 1 else ""
    print(greet(name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
