"""Exact 0/1 knapsack batch solver.

Reads /input/<id>.in, writes /output/<id>.out (one optimal value per case).
Per case an adaptive dispatcher picks the cheapest exact method:
all-fit sum, Pareto-frontier merge (with a work budget), capacity DP,
value DP, or meet-in-the-middle. Standard library only.
"""
import os
import sys
from bisect import bisect_right


def frontier(items, W, budget):
    """Pareto frontier of nondominated (weight, value) pairs.

    Returns the optimum, or None if the merge work exceeds budget
    (frontier blew up; caller falls back to DP / meet-in-the-middle).
    """
    ws = [0]
    vs = [0]
    work = 0
    for w, v in items:
        work += len(ws)
        if work > budget:
            return None
        sw = [x + w for x in ws]
        sv = [y + v for y in vs]
        nws = []
        nvs = []
        apw = nws.append
        apv = nvs.append
        i = j = 0
        la = len(ws)
        lb = la
        best = -1
        while i < la or j < lb:
            if j >= lb or (i < la and ws[i] <= sw[j]):
                x = ws[i]
                y = vs[i]
                i += 1
            else:
                x = sw[j]
                y = sv[j]
                j += 1
                if x > W:
                    # shifted tail is sorted: nothing later fits either,
                    # but unshifted pairs may remain.
                    j = lb
                    continue
            if y > best:
                best = y
                if nws and nws[-1] == x:
                    nvs[-1] = y
                else:
                    apw(x)
                    apv(y)
        ws = nws
        vs = nvs
    return vs[-1]


def dp_capacity(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        dp = dp[:w] + [a if a >= b + v else b + v
                        for a, b in zip(dp[w:], dp)]
    return dp[W]


def dp_value(items, W, total_v):
    INF = 1 << 62
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        dp = dp[:v] + [a if a <= b + w else b + w
                        for a, b in zip(dp[v:], dp)]
    for val in range(total_v, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def meet_in_middle(items, W):
    half = len(items) // 2

    def enum(part):
        pairs = [(0, 0)]
        for w, v in part:
            pairs += [(x + w, y + v) for x, y in pairs if x + w <= W]
        return pairs

    right = enum(items[half:])
    right.sort()
    ws = []
    vs = []
    best = -1
    for x, y in right:
        if y > best:
            best = y
            ws.append(x)
            vs.append(y)
    ans = 0
    for x, y in enum(items[:half]):
        t = y + vs[bisect_right(ws, W - x) - 1]
        if t > ans:
            ans = t
    return ans


def solve_case(items_raw, W):
    base = 0
    items = []
    total_w = 0
    total_v = 0
    for w, v in items_raw:
        if v <= 0:
            continue
        if w <= 0:
            base += v
        elif w <= W:
            items.append((w, v))
            total_w += w
            total_v += v
    if not items:
        return base
    if total_w <= W:
        return base + total_v
    n = len(items)
    if n == 1:
        return base + items[0][1]
    # Cheapest fallback cost estimate; frontier gets a quarter of it.
    costs = []
    if W <= 3000000:
        costs.append(n * W)
    if total_v <= 3000000:
        costs.append(n * total_v)
    if n <= 34:
        costs.append(1 << (n // 2 + 4))
    budget = min(costs) // 12 if costs else 500000
    if budget < 25000:
        budget = 25000
    elif budget > 150000:
        budget = 150000
    ans = frontier(items, W, budget)
    if ans is not None:
        return base + ans
    # Frontier blew up: run the cheapest bounded exact method.
    options = []
    if W <= 3000000:
        options.append((n * W, 0))
    if total_v <= 3000000:
        options.append((n * total_v, 1))
    if n <= 34:
        options.append((1 << (n // 2 + 4), 2))
    kind = min(options)[1]
    if kind == 0:
        return base + dp_capacity(items, W)
    if kind == 1:
        return base + dp_value(items, W, total_v)
    return base + meet_in_middle(items, W)


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out = []
    for _ in range(nums[0]):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = [(nums[pos + 2 * i], nums[pos + 2 * i + 1])
                 for i in range(n)]
        pos += 2 * n
        out.append(str(solve_case(items, W)))
    return "\n".join(out) + "\n"


def main():
    if os.path.isdir("/input"):
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
        os.makedirs("/output", exist_ok=True)
        for name in names:
            with open(os.path.join("/input", name), "rb") as fh:
                result = solve(fh.read())
            with open(os.path.join("/output", name[:-3] + ".out"),
                      "w") as fh:
                fh.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
