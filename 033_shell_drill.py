# -*- coding: utf-8 -*-
"""033 · 函数壳体检（2026-11-23）

目的不是练算法 —— 这两个函数算法你都会。目的是练"壳"。

写完，逐条对这三行：
    ① 函数里有 input() 吗？        → 有就删（输入在 main 里做）
    ② 末尾有 return 吗？           → 没有就加
    ③ 参数名被重新赋值过吗？        → 有就删

只填两个函数体，自检段不许动。限时 15 分钟。
"""


def count_char(s, ch):
    """返回字符 ch 在字符串 s 里出现了几次。

    count_char("banana", "a") -> 3
    count_char("banana", "z") -> 0
    count_char("", "a")       -> 0
    """
    # ===== 你写这里 =====
    count=0
    for i in s:
        if(i==ch):
            count+=1
    return count


def second_max(nums):
    """返回 nums 里「第二大的不同数值」。

    约定：
      - nums 里的数都是正整数（1 <= ai <= 1000）
      - 不同数值少于 2 个时，返回 -1

    second_max([1, 2, 3]) -> 2
    second_max([3, 3, 1]) -> 1        （3 重复不算两个不同值）
    second_max([5])       -> -1
    second_max([7, 7])    -> -1
    """
    # ===== 你写这里 =====
    a=list(set(nums))
    if len(a)<2:
        return -1
    a.sort()
    return a[-2]


# ================= 自检（不要改动这一段） =================
if __name__ == "__main__":
    total = 0
    ok = 0

    print("count_char(s, ch)：")
    for s, ch, exp in [
        ("banana", "a", 3),
        ("banana", "n", 2),
        ("banana", "z", 0),
        ("", "a", 0),
        ("aaaa", "a", 4),
        ("LQB lqb", "q", 1),        # 大写 Q 不算 —— 字符串比较区分大小写
    ]:
        got = count_char(s, ch)
        total += 1
        good = got == exp
        ok += good
        print(f"  {('count_char(%r, %r)' % (s, ch)):<30} 期望 {exp!r:<4} 实际 {got!r:<6} {'✓' if good else '✗'}")

    print()
    print("second_max(nums)：")
    for nums, exp in [
        ([1, 2, 3], 2),
        ([3, 3, 1], 1),
        ([10, 1, 9, 3], 9),
        ([1, 2], 1),
        ([5], -1),
        ([7, 7], -1),
        ([2, 2, 1, 9, 9], 2),
    ]:
        got = second_max(nums)
        total += 1
        good = got == exp
        ok += good
        print(f"  {str(nums):<18} 期望 {exp!r:<4} 实际 {got!r:<6} {'✓' if good else '✗'}")

    print()
    print(f"{ok} / {total}")
    if ok < total:
        print("先看是 None（漏 return / 参数被盖）还是数值不对（算法问题）。两种病因不一样。")
