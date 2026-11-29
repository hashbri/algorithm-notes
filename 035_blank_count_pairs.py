"""
035_blank_count_pairs.py · 白纸重写（1B 第 2 天，2026-11-27）

规则（重要）：
  1. 不许打开 034_complexity.py
  2. 不许翻聊天记录
  3. 先填下面那三行，再动键盘

如果写不出来，不是丢人的事 —— 说明昨天只到「听懂」，那我们就把 dict 那一层再铺一遍。
写出来了，这个知识点才算真的归你。

--------------------------------------------------------------------------
【题目】连连看（第 15 届蓝桥杯 Python 大学 B 组 C 题）

  网格 n 行 m 列，第 i 行第 j 列的整数为 A[i][j]（0 <= i < n, 0 <= j < m）。
  统计有多少个**有序**格子对 ((a,b), (c,d)) 满足：
       ① A[a][b] == A[c][d]
       ② abs(a-c) == abs(b-d) > 0
  注意：(a,b)-(c,d) 与 (c,d)-(a,b) 算两对。

【规模】1 <= n,m <= 1000，1 <= A[i][j] <= 1000
【要求】n = m = 1000 时，本机 1 秒内跑完

--------------------------------------------------------------------------
★ 动手前先填这三行
--------------------------------------------------------------------------
  1) 我的核心循环跑在什么上面：

  2) 它一共跑多少次（写数字，带量级）：

  3) 换算成秒（按每秒 10^7 次保守算）：

"""

from collections import defaultdict
def count_pairs(n, m, A):
    d1 = defaultdict(lambda: defaultdict(int))
    d2 = defaultdict(lambda: defaultdict(int))
    for i in range(n):
        for j in range(m):
            v = A[i][j]
            d1[i - j][v] += 1
            d2[i + j][v] += 1
    ans=0
    for d in (d1,d2):
        for a in d.values():
            for b in a.values():
                ans+=b*(b-1)
    return ans

# ===== 以下自检，不要改 =====
if __name__ == "__main__":
    import random
    import time

    def brute(n, m, A):
        """参照用的暴力，只在小数据上用。"""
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

    def report(tag, got, want):
        okk = (got == want)
        mark = " OK " if okk else "FAIL"
        print(f"[{mark}] {tag:26s} 期望={str(want):<12} 实得={str(got):<12}")
        return okk

    all_ok = True

    # ① 样例
    A = [[1, 2], [2, 3], [3, 2]]
    all_ok &= report("① 样例 3x2", count_pairs(3, 2, A), 6)

    # ② 随机对拍 200 组
    random.seed(20261127)          # 换了个种子，跟昨天不是同一批数据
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

    # ③ 全 1 小规模
    for n, m, want in [(3, 3, 20), (4, 5, 80), (6, 6, 220), (1, 4, 0)]:
        G = [[1] * m for _ in range(n)]
        all_ok &= report(f"③ 全 1 · {n}x{m}", count_pairs(n, m, G), want)

    # ④ 门槛：100x100 < 0.5 秒
    n = m = 100
    G = [[random.randint(1, 1000) for _ in range(m)] for _ in range(n)]
    t0 = time.perf_counter()
    r4 = count_pairs(n, m, G)
    dt = time.perf_counter() - t0
    gate = (dt < 0.5) and isinstance(r4, int) and r4 >= 0
    print(f"[{' OK ' if gate else 'FAIL'}] {'④ 中等档 100x100':26s} "
          f"{dt:.3f} 秒  门槛 0.500  返回值={r4!r}")
    all_ok &= gate

    # ⑤⑥ 大档
    if gate:
        n = m = 1000
        G = [[1] * m for _ in range(n)]
        want = 1331334000
        t0 = time.perf_counter()
        got = count_pairs(n, m, G)
        dt = time.perf_counter() - t0
        okk = (got == want) and (dt < 1.0)
        print(f"[{' OK ' if okk else 'FAIL'}] {'⑤ 大档 1000x1000 全 1':26s} "
              f"期望={want} 实得={got}  {dt:.3f} 秒")
        all_ok &= okk

        G = [[random.randint(1, 1000) for _ in range(m)] for _ in range(n)]
        t0 = time.perf_counter()
        got = count_pairs(n, m, G)
        dt = time.perf_counter() - t0
        okk = (dt < 1.0) and isinstance(got, int) and got >= 0
        print(f"[{' OK ' if okk else 'FAIL'}] {'⑥ 大档 1000x1000 随机':26s} "
              f"结果={got}  {dt:.3f} 秒")
        all_ok &= okk
    else:
        print("[ -- ] ⑤⑥ 已跳过：先过 ④ 的门槛")

    print()
    print("白纸重写 " + ("过了 ✓ 这个知识点归你了" if all_ok else "没过 ✗ 我们回去铺 dict"))
