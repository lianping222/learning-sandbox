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
    # 收下全部参数（argv[1:]），忽略只有空白的那些，再用顿号连成一个整体。
    # 全部为空时 join 得到 ""，greet() 会把它当成「世界」，无需在这里特判。
    names = [arg.strip() for arg in argv[1:] if arg.strip()]
    print(greet("、".join(names)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
