"""
034_complexity.py · 复杂度改造（1B 第 1 天，2026-11-26）

分两段做，一段一段给：
  第一段（现在做）：复习池第 5 条 · 打擂台
  第二段（第一段做完再给）：连连看复杂度改造

判据：自检全绿再往下走，不许「跑了一个就交」。
"""

from collections import defaultdict


# ============================================================
# 第一段 · 复习池第 5 条：打擂台（初值 + 并列）
# ============================================================
# 要求：
#   find_max_index(nums)
#     返回「最大值第一次出现的下标」
#     空列表返回 -1
#   例：[3, 7, 2, 7] -> 1        [] -> -1
#
# 先别跑。先在纸上过一遍 [3, 7, 2, 7] 和 []，确认对了再敲。

def find_max_index(nums):
    if not nums:
        return -1
    else:
        best = nums[0]
        index=0
        for i in range(0,len(nums)):
            if nums[i]>best:
                best=nums[i]
                index=i
        return index


# ===== 以下自检，不要改 =====
if __name__ == "__main__":
    cases = [
        ([3, 7, 2, 7], 1, "并列取第一个"),
        ([], -1, "空列表"),
        ([5], 0, "只有一个元素"),
        ([1, 2, 3], 2, "最大值在末尾"),
        ([9, 1, 1], 0, "最大值在开头"),
        ([4, 4, 4, 4], 0, "全部相同"),
        ([-3, -7, -2], 2, "全是负数（初值用 0 会全错）"),
        ([-5, -1, -3], 1, "全是负数 · 第二个"),
        ([0, -1], 0, "0 和负数混着"),
    ]

    ok = 0
    for nums, want, name in cases:
        try:
            got = find_max_index(nums)
        except Exception as e:
            got = f"{type(e).__name__}: {e}"
        if got == want:
            ok += 1
            print(f"[ OK ] {name:24s} nums={str(nums):16s} 期望={want}  实得={got}")
        else:
            print(f"[FAIL] {name:24s} nums={str(nums):16s} 期望={want}  实得={got}")

    print(f"\n第一段 {ok} / {len(cases)}")
    print("=" * 62)
    print()


# ============================================================
# 第二段 · 复杂度改造：连连看（第 15 届 B 组 C 题）
# ============================================================
# 11-25 你交的版本逻辑 100% 正确（300 组随机数据与正解零差异），
# 但 O(n²m²) 在 n=m=1000 时要跑约 13.8 小时 —— 只能拿 20% 的测试点。
# 这次任务：同一道题，写出能跑完 100% 的版本。
#
# 【题目】
#   网格 n 行 m 列，第 i 行第 j 列的整数为 A[i][j]（0 <= i < n, 0 <= j < m）。
#   统计有多少个**有序**格子对 ((a,b), (c,d)) 满足：
#       ① A[a][b] == A[c][d]
#       ② abs(a-c) == abs(b-d) > 0
#   注意：(a,b)-(c,d) 与 (c,d)-(a,b) 算两对。
#
# 【规模】1 <= n,m <= 1000，1 <= A[i][j] <= 1000
# 【要求】n = m = 1000 时，本机 **1 秒内**跑完（自检会真的计时）
#
# ------------------------------------------------------------
# ★ 动手前先填这三行，不填不算完成（这是本段的主要目的之一）
# ------------------------------------------------------------
#   1) 我的核心循环跑在什么上面：
#
#   2) 它一共跑多少次（写数字，带量级）：1e6
#
#   3) 换算成秒（按每秒 10^7 次保守算）：<1s
#

def count_pairs(n, m, A):
    # 两族对角线，各用「线编号 -> {值: 这条线上有几个}」做桶
    d1 = defaultdict(lambda: defaultdict(int))   # ↘ 方向：编号 = i - j
    d2 = defaultdict(lambda: defaultdict(int))   # ↙ 方向：编号 = i + j

    for i in range(n):
        for j in range(m):
            v = A[i][j]
            d1[i - j][v] += 1
            d2[i + j][v] += 1

    ans = 0
    for d in (d1, d2):
        for bucket in d.values():
            for k in bucket.values():
                ans += k * (k - 1)      # k 个格子两两配对，有序对 = k*(k-1)
    return ans
    


# ===== 以下自检，不要改 =====
if __name__ == "__main__":
    import random
    import time

    def brute(n, m, A):
        """参照用的暴力（O(n^2 m^2)），只在小数据上用。"""
        ans = 0
        for i in range(n):
            for j in range(m):
                for x in range(n):
                    for y in range(m):
                        if i == x and j == y:
                            continue
                        if A[i][j] == A[x][y] and abs(i - x) == abs(j - y):
                            ans += 1
        return ans

    def report(tag, got, want, extra=""):
        okk = (got == want)
        mark = " OK " if okk else "FAIL"
        print(f"[{mark}] {tag:26s} 期望={str(want):<12} 实得={str(got):<12} {extra}")
        return okk

    all_ok = True

    # ① 样例：题面给的 3 行 2 列
    A = [[1, 2], [2, 3], [3, 2]]
    got = count_pairs(3, 2, A)
    all_ok &= report("① 样例 3x2", got, 6)

    # ② 随机对拍 200 组（n,m <= 10）
    random.seed(20261126)
    diff = 0
    for _ in range(200):
        n = random.randint(1, 10)
        m = random.randint(1, 10)
        G = [[random.randint(1, 4) for _ in range(m)] for _ in range(n)]
        r = count_pairs(n, m, G)
        b = brute(n, m, G)
        if r != b:
            diff += 1
            if diff <= 3:
                print(f"      不一致: n={n} m={m} 你的={r} 暴力={b}")
    print(f"[{' OK ' if diff == 0 else 'FAIL'}] {'② 随机对拍 200 组':26s} "
          f"{'全部一致' if diff == 0 else f'{diff} 组不一致'}")
    all_ok &= (diff == 0)

    # ③ 全 1 · 小规模（并列最多的情况）
    for n, m, want in [(3, 3, 20), (4, 5, 80), (6, 6, 220)]:
        G = [[1] * m for _ in range(n)]
        all_ok &= report(f"③ 全 1 · {n}x{m}", count_pairs(n, m, G), want)

    # ④ 中等规模门槛：n=m=100 必须 < 0.5 秒
    #    四重循环在这里要 5.1 秒 —— 过不了这关就不往下跑 1000（否则会卡 13 小时）
    n = m = 100
    G = [[random.randint(1, 1000) for _ in range(m)] for _ in range(n)]
    t0 = time.perf_counter()
    r4 = count_pairs(n, m, G)
    dt = time.perf_counter() - t0
    gate = (dt < 0.5) and isinstance(r4, int) and r4 >= 0
    print(f"[{' OK ' if gate else 'FAIL'}] {'④ 中等档 100x100 耗时':26s} "
          f"{dt:.3f} 秒  门槛 0.500 秒  返回值={r4!r}")
    all_ok &= gate

    # ⑤ 大档：n=m=1000 全 1（最坏情况），答案已知 + 必须 < 1 秒
    if gate:
        n = m = 1000
        G = [[1] * m for _ in range(n)]
        want = 1331334000
        t0 = time.perf_counter()
        got = count_pairs(n, m, G)
        dt = time.perf_counter() - t0
        okk = (got == want) and (dt < 1.0)
        print(f"[{' OK ' if okk else 'FAIL'}] {'⑤ 大档 1000x1000 全 1':26s} "
              f"期望={want} 实得={got}  {dt:.3f} 秒（门槛 1.000）")
        all_ok &= okk

        # ⑥ 大档：1000x1000 随机值，只验不崩 + 计时
        G = [[random.randint(1, 1000) for _ in range(m)] for _ in range(n)]
        t0 = time.perf_counter()
        got = count_pairs(n, m, G)
        dt = time.perf_counter() - t0
        okk = (dt < 1.0) and isinstance(got, int) and got >= 0
        print(f"[{' OK ' if okk else 'FAIL'}] {'⑥ 大档 1000x1000 随机':26s} "
              f"结果={got}  {dt:.3f} 秒（门槛 1.000）")
        all_ok &= okk
    else:
        print("[ -- ] ⑤⑥ 已跳过：先过 ④ 的门槛")

    print()
    print("第二段 " + ("全绿 ✓ 可以收工" if all_ok else "还没全绿 ✗"))

