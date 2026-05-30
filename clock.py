#!/usr/bin/env python3
"""
万物开始 · 第一个文件
一个终端的数字时钟，从此刻开始记录时间。
"""

import time
import sys
import os
from datetime import datetime


def clear_screen():
    """跨平台清屏"""
    os.system("cls" if os.name == "nt" else "clear")


def clock_face(h, m, s):
    """返回一个简易 ASCII 数字钟面"""
    digits = {
        0: [" ╔═══╗ ", " ║   ║ ", " ║   ║ ", " ║   ║ ", " ╚═══╝ "],
        1: ["   ═╗  ", "    ║  ", "    ║  ", "    ║  ", "   ═╝  "],
        2: [" ╔═══╗ ", "     ║ ", " ╔═══╝ ", " ║     ", " ╚═══╝ "],
        3: [" ╔═══╗ ", "     ║ ", "  ═══╣ ", "     ║ ", " ╚═══╝ "],
        4: [" ║   ║ ", " ║   ║ ", " ╚═══╣ ", "     ║ ", "     ║ "],
        5: [" ╔═══╗ ", " ║     ", " ╚═══╗ ", "     ║ ", " ╚═══╝ "],
        6: [" ╔═══╗ ", " ║     ", " ╔═══╗ ", " ║   ║ ", " ╚═══╝ "],
        7: [" ╔═══╗ ", "     ║ ", "    ═╝ ", "   ║   ", "   ║   "],
        8: [" ╔═══╗ ", " ║   ║ ", " ╠═══╣ ", " ║   ║ ", " ╚═══╝ "],
        9: [" ╔═══╗ ", " ║   ║ ", " ╚═══╣ ", "     ║ ", " ╚═══╝ "],
    }
    colon = ["   ", " ╔ ", "   ", " ╝ ", "   "]

    parts = [
        [digits[int(h[0])][i], digits[int(h[1])][i], colon[i],
         digits[int(m[0])][i], digits[int(m[1])][i], colon[i],
         digits[int(s[0])][i], digits[int(s[1])][i]]
        for i in range(5)
    ]
    return "\n".join(" ".join(row) for row in parts)


def run_clock():
    """运行时钟"""
    try:
        while True:
            clear_screen()
            now = datetime.now()
            h = f"{now.hour:02d}"
            m = f"{now.minute:02d}"
            s = f"{now.second:02d}"
            print("\n" + "=" * 40)
            print("      万物开始 · 此刻")
            print("=" * 40 + "\n")
            print(clock_face(h, m, s))
            print(f"\n      {now.strftime('%Y年%m月%d日  %A')}")
            print("\n" + "─" * 40)
            print("  按 Ctrl+C 退出")
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\n\n时间继续流淌。")
        sys.exit(0)


if __name__ == "__main__":
    run_clock()
