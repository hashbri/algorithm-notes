# -*- coding: utf-8 -*-
"""032 · 贪心：切出最多的 l/q/b 单词（2026-11-22）

题面：
    小蓝特别喜欢由 l、q、b 三个字符组成的单词，任意顺序都可以，一共 6 种：
        lqb  lbq  qlb  qbl  blq  bql
    现在他想从字符串 s 中，尽可能切割出多个这样的单词，
    请问最多能切割出多少个？单词指的是由若干个连续字符组成的子字符串。

    输入一行字符串 s（1 <= |s| <= 10^5，只含小写字母），输出一个整数。

要求：写 max_words(s)，返回最多能切出几个。

三个提醒（不给答案）：
    1. 每个单词长度都是 3 —— 那么每切一刀，吃掉几个字符？
    2. 切出的单词不能重叠 —— 所以命中之后，指针往前跳几步？
    3. 判断"是不是那 6 种之一"，别去列 6 个字符串。想想 set 能干什么。
"""


def max_words(s):
    # ===== 你写这里 =====
    x=len(s)
    i=0
    ans=0
    while i<=x-3:
        if set(s[i:i+3])=={'l','q','b'}:
            i=i+3
            ans+=1
        else:
            i+=1
    return ans

# ================= 自检（不要改动这一段） =================
if __name__ == "__main__":
    import time

    CASES = [
        ("lqbblqblqlxqb", 3),    # 官方样例
        ("lqb", 1),
        ("lq", 0),
        ("llqb", 1),
        ("lqblqb", 2),
        ("bql", 1),
        ("qqq", 0),
        ("lqbbql", 2),
        ("bbblllqqq", 0),
        ("xqbl", 1),
        ("lqblqblqb", 3),
    ]

    ok = 0
    print("小用例：")
    for s, exp in CASES:
        got = max_words(s)
        good = got == exp
        ok += good
        print(f"  {s:<16} 期望 {exp:<4} 实际 {got!r:<6} {'✓' if good else '✗'}")

    print()
    print("大数据（10^5 规模，顺带看跑得快不快）：")
    big = "lqb" * 33333            # 99999 个字符，答案应该是 33333
    t0 = time.perf_counter()
    got = max_words(big)
    used = time.perf_counter() - t0
    good = got == 33333
    ok += good
    print(f"  'lqb' * 33333   期望 33333  实际 {got!r}  {used*1000:.1f} ms  {'✓' if good else '✗'}")

    print()
    print(f"{ok} / {len(CASES) + 1}")
    if ok < len(CASES) + 1:
        print("没过就先拿 'lqbblqblqlxqb' 手推一遍指针怎么走，别改代码试。")
