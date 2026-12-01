"""hello.py 的自动化测试。

本地跑：python -m pytest -v
CI 里跑的是同一句命令 —— 本地能过，CI 就能过，这才有意义。

注意：命令行部分的测试用 subprocess 起真实进程，而不是直接调 main()，
因为 #1 那个 bug 恰恰出在「参数怎么从命令行进来」这一层，直接调函数会漏掉它。
"""

import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from hello import greet  # noqa: E402


class TestGreet:
    """纯函数层：不碰命令行，测的是拼接规则。"""

    def test_plain_name(self):
        assert greet("张三") == "你好，张三！"

    def test_empty_falls_back_to_world(self):
        assert greet("") == "你好，世界！"

    def test_blank_falls_back_to_world(self):
        assert greet("   ") == "你好，世界！"

    def test_name_is_stripped(self):
        assert greet("  张三  ") == "你好，张三！"


def run_cli(*args):
    """用真实子进程跑 hello.py，返回去掉首尾空白的 stdout。

    显式指定 PYTHONIOENCODING=utf-8：Windows 下子进程默认用 cp936 输出，
    父进程按 utf-8 解码就会炸。这个坑在 CI（Linux）里不存在，
    只有本地才踩 —— 所以必须两边都能过，不能靠环境兜底。
    """
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    result = subprocess.run(
        [sys.executable, str(ROOT / "hello.py"), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
        check=True,
    )
    return result.stdout.strip()


class TestCli:
    """命令行层：测的是 argv 怎么被解析。这里是对 #1 的回归防线。"""

    def test_no_args_greets_world(self):
        assert run_cli() == "你好，世界！"

    def test_single_name(self):
        assert run_cli("张三") == "你好，张三！"

    def test_two_names_joined_by_ideographic_comma(self):
        assert run_cli("张三", "李四") == "你好，张三、李四！"

    def test_many_names(self):
        assert run_cli("A", "B", "C", "D", "E") == "你好，A、B、C、D、E！"

    def test_blank_args_ignored(self):
        assert run_cli("   ", "  ") == "你好，世界！"

    def test_empty_string_ignored(self):
        assert run_cli("") == "你好，世界！"

    def test_no_dangling_separator(self):
        """#1 的另一种错法：拼出「你好，张三、！」这种结尾多一个顿号。"""
        assert not run_cli("张三", "").endswith("、！")
