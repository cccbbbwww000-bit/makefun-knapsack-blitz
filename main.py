import sys
import os
from bisect import bisect_right


def solve_one(items, W):
    # items: list of (weight, value), value>0, weight<=W
    n = len(items)
    if n == 0 or W <= 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    # NOTE: do NOT prune "dominated" items here. Two items with the
    # same weight can both be taken, so dropping the lower-value one
    # loses value (e.g. (4,93) + (4,48) together beat (4,93) alone).
    # Only value-0 / overweight items were already filtered out.
    n = len(items)

    # estimate costs, pick cheapest exact method
    cost_cap = n * W if W <= 2000000 else 10**18
    cost_val = n * total_v if total_v <= 2000000 else 10**18
    # meet in the middle cost ~ 2**(n//2)
    cost_mitm = (1 << (n // 2)) * max(1, n // 2) if n <= 34 else 10**18

    if cost_mitm <= cost_cap and cost_mitm <= cost_val:
        return _mitm(items, W)
    if cost_cap <= cost_val:
        return _dp_capacity(items, W)
    return _dp_value(items, W)


def _dp_capacity(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        # list-comp slice update: dp[w:] = max(dp[w:], dp[:-w]+v)
        # use local refs for speed
        old = dp[:W + 1 - w]
        # zip stops at shortest
        dp[w:] = [a if a >= b else b for a, b in zip(dp[w:], (x + v for x in old))]
    return dp[W]


def _dp_value(items, W):
    total_v = sum(v for _, v in items)
    INF = 10**30
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        # descending value
        for val in range(total_v - v, -1, -1):
            nw = dp[val] + w
            if nw < dp[val + v]:
                dp[val + v] = nw
    ans = 0
    for val, wt in enumerate(dp):
        if wt <= W and val > ans:
            ans = val
    return ans


def _mitm(items, W):
    half = len(items) // 2
    left = items[:half]
    right = items[half:]

    def gen(part):
        sums = [(0, 0)]
        for w, v in part:
            sums += [(sw + w, sv + v) for sw, sv in sums]
        # prune: sort by weight, keep max value so far
        sums.sort(key=lambda x: (x[0], -x[1]))
        pruned = []
        best = -1
        for sw, sv in sums:
            if sw > W:
                continue
            if sv > best:
                pruned.append((sw, sv))
                best = sv
        return pruned

    L = gen(left)
    R = gen(right)
    r_weights = [w for w, _ in R]
    r_values = [v for _, v in R]
    best = 0
    for w, v in L:
        rem = W - w
        i = bisect_right(r_weights, rem) - 1
        if i >= 0:
            tot = v + r_values[i]
            if tot > best:
                best = tot
    return best


def parse_ints(data):
    return list(map(int, data.split()))


def solve_data(nums):
    if not nums:
        return []
    it = iter(nums)
    t = next(it)
    out = []
    # we need index-based parsing, use iterator over list with position
    # redo with position pointer for speed / correctness
    return out


def main():
    # file mode (grading): /input/<id>.in -> /output/<id>.out
    # The local process driver uses MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
    # env vars instead of the /input and /output mounts, so honour those.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    data = None
    out_path = None
    if os.path.isdir(in_dir):
        try:
            names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
        except OSError:
            names = []
        if names:
            in_path = os.path.join(in_dir, names[0])
            with open(in_path, "rb") as f:
                data = f.read()
            stem = names[0][:-3]
            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, stem + ".out")
    if data is None:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split())) if data else []
    if not nums:
        if out_path:
            with open(out_path, "w") as f:
                pass
        return
    pos = 0
    t = nums[pos]
    pos += 1
    answers = []
    for _ in range(t):
        if pos >= len(nums):
            break
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _i in range(n):
            w = nums[pos]
            v = nums[pos + 1]
            pos += 2
            if w <= W and v > 0:
                items.append((w, v))
        answers.append(str(solve_one(items, W)))
    text = "\n".join(answers)
    if text:
        text += "\n"
    if out_path:
        with open(out_path, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
