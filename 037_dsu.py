"""
037_dsu.py · 并查集模板（手写）

规则：
  1. 只填 init / find / union 三个函数，下面的自检不要改
  2. 通过标准是自检全绿 + 40 万次操作 2 秒内跑完
  3. 写完先自己跑一遍，错了先说清死在第几关，再改

--------------------------------------------------------------------------
要实现的三个函数
--------------------------------------------------------------------------
  init(n)      让 1..n 各自成一个组
  find(x)      返回 x 所在组的根（必须带路径压缩）
  union(a, b)  合并 a 和 b 两组
               返回 True  = 原来不在同一组，这次真的合并了
               返回 False = 本来就在同一组，什么都没做

提示（不算剧透，这三个坑前面都讲过）：
  - parent[i] == i 表示 i 是根
  - union 里少了判同根，树会接成环，find 会死循环
  - 递归版 find 链长了会 RecursionError，用迭代
--------------------------------------------------------------------------
"""

parent = []


def init(n):
    global parent
    parent=list(range(n+1))


def find(x):
    root=x
    while parent[root]!=root:
        root=parent[root]
    while parent[x]!=root:
        nxt=parent[x]
        parent[x]=root
        x=nxt
    return root


def union(a, b):
    ra,rb=find(a),find(b)
    if ra!=rb:
        parent[ra]=rb
        return True
    else:
        return False


# ===== 以下自检，不要改 =====
if __name__ == "__main__":
    import random
    import time

    all_ok = True

    # 前置：init 有没有真的建出 parent
    try:
        init(5)
        if not isinstance(parent, list) or len(parent) < 6:
            ln = len(parent) if isinstance(parent, list) else "不是列表"
            print(f"[FAIL] init(5) 之后 parent 长度是 {ln}，应该是 6（下标 0..5）")
            print("       提示：在函数里给全局变量赋值，函数开头必须先写 global parent")
            raise SystemExit
    except SystemExit:
        raise
    except Exception as e:
        print(f"[FAIL] init 出错：{type(e).__name__}: {e}")
        raise SystemExit

    # ① 手工：先不同组，合并后同组
    init(5)
    union(1, 2)
    union(3, 4)
    r1 = (find(1) == find(4))
    union(2, 3)
    r2 = (find(1) == find(4))
    ok1 = (r1 is False) and (r2 is True)
    print(f"[{' OK ' if ok1 else 'FAIL'}] ① 手工 n=5          合并前={r1}（要 False） 合并后={r2}（要 True）")
    all_ok &= ok1

    # ② union 的返回值
    init(4)
    a1 = union(1, 2)
    a2 = union(1, 2)
    a3 = union(3, 4)
    a4 = union(1, 4)
    ok2 = (a1 is True) and (a2 is False) and (a3 is True) and (a4 is True)
    print(f"[{' OK ' if ok2 else 'FAIL'}] ② union 返回值      {a1}(T) {a2}(F) {a3}(T) {a4}(T)")
    all_ok &= ok2

    # ③ 随机对拍 200 组
    print("      （下面如果卡住超过几秒不动，说明 union 少了判同根、树接成环了，find 在死循环）", flush=True)
    random.seed(20261128)
    bad = 0
    first_bad = None
    for _ in range(200):
        n = random.randint(1, 50)
        init(n)
        grp = list(range(n + 1))
        for _ in range(60):
            a = random.randint(1, n)
            b = random.randint(1, n)
            if random.random() < 0.6:
                union(a, b)
                ga, gb = grp[a], grp[b]
                if ga != gb:
                    for i in range(1, n + 1):
                        if grp[i] == gb:
                            grp[i] = ga
            else:
                mine = (find(a) == find(b))
                real = (grp[a] == grp[b])
                if mine != real:
                    bad += 1
                    if first_bad is None:
                        first_bad = f"n={n} 查 {a} 和 {b}：你的={mine} 正确={real}"
                    break
    ok3 = (bad == 0)
    print(f"[{' OK ' if ok3 else 'FAIL'}] ③ 随机对拍 200 组    {'全部一致' if ok3 else f'{bad} 组不一致'}")
    if first_bad:
        print(f"      首个问题: {first_bad}")
    all_ok &= ok3

    # ④ 链式合并 5000（考验路径压缩是否生效）
    #    没有压缩时，链长 5000，5000 次查询 ≈ 1.2e7 步，会明显变慢
    n = 5000
    init(n)
    t0 = time.perf_counter()
    for i in range(1, n):
        union(i, i + 1)
    s = 0
    for _ in range(n):
        s += find(random.randint(1, n))
    dt = time.perf_counter() - t0
    ok4 = (dt < 1.0)
    print(f"[{' OK ' if ok4 else 'FAIL'}] ④ 链式 5000         {dt:.3f} 秒  门槛 1.000")
    all_ok &= ok4

    # ⑤ 大档：链式合并 100000 + 10 万次查询
    if ok4:
        n = 100000
        init(n)
        t0 = time.perf_counter()
        for i in range(1, n):
            union(i, i + 1)
        s = 0
        for _ in range(100000):
            s += find(random.randint(1, n))
        dt = time.perf_counter() - t0
        ok5 = (dt < 2.0)
        print(f"[{' OK ' if ok5 else 'FAIL'}] ⑤ 链式 100000       {dt:.3f} 秒  门槛 2.000")
        all_ok &= ok5
    else:
        print("[ -- ] ⑤ 已跳过：先过 ④")

    print()
    print("并查集 " + ("过了 ✓" if all_ok else "没过 ✗"))
