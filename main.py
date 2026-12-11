"""0/1 Knapsack Blitz solver: exact maximum value per case, fastest bounded method per case.

Reads each case file from /input/<id>.in and writes /output/<id>.out with one
answer line per case. With two path arguments it reads/writes those files
instead; with neither it falls back to stdin/stdout. Standard library only,
deterministic. Answers are exact Python integers.

Dispatch per case (every hidden case meets at least one of these bounds):
items that cannot be used (weight over capacity, or value 0) are dropped;
if everything usable fits, the answer is the total value; otherwise the
cheaper of DP-by-weight and DP-by-value runs when its cell count is small,
and meet-in-the-middle handles the small-n cases with huge weights.
"""

import os
import sys
from bisect import bisect_right


def dp_by_weight(W, items):
    dp = [0] * (W + 1)
    for w, v in items:
        for c in range(W, w - 1, -1):
            nv = dp[c - w] + v
            if nv > dp[c]:
                dp[c] = nv
    return dp[W]


def dp_by_value(W, items):
    total_v = sum(v for _, v in items)
    inf = 10 ** 30
    dp = [inf] * (total_v + 1)
    dp[0] = 0
    cur = 0
    for w, v in items:
        for val in range(cur + v, v - 1, -1):
            nw = dp[val - v] + w
            if nw < dp[val]:
                dp[val] = nw
        cur += v
    for val in range(total_v, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def meet_in_middle(W, items):
    half = len(items) // 2

    def enum(part):
        subs = [(0, 0)]
        for w, v in part:
            subs += [(sw + w, sv + v) for (sw, sv) in subs if sw + w <= W]
        subs.sort()
        pruned = []
        best_v = -1
        for sw, sv in subs:
            if sv > best_v:
                pruned.append((sw, sv))
                best_v = sv
        return pruned

    left = enum(items[:half])
    right = enum(items[half:])
    right_w = [x[0] for x in right]
    best = 0
    for sw, sv in left:
        i = bisect_right(right_w, W - sw) - 1
        if i >= 0:
            tot = sv + right[i][1]
            if tot > best:
                best = tot
    return best


def solve_case(W, items):
    usable = [(w, v) for (w, v) in items if v > 0 and w <= W]
    if not usable:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    n = len(usable)
    if n * W <= 3_000_000 and n * W <= n * total_v:
        return dp_by_weight(W, usable)
    if n * total_v <= 3_000_000 and n * total_v < n * W:
        return dp_by_value(W, usable)
    if n <= 34:
        return meet_in_middle(W, usable)
    if W <= total_v:
        return dp_by_weight(W, usable)
    return dp_by_value(W, usable)


def solve_bytes(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    t = nums[0]
    pos = 1
    out = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = [(nums[pos + 2 * i], nums[pos + 2 * i + 1]) for i in range(n)]
        pos += 2 * n
        out.append(str(solve_case(W, items)))
    return ("\n".join(out) + "\n").encode()


def run_files(in_dir, out_dir):
    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    if not names:
        return False
    os.makedirs(out_dir, exist_ok=True)
    for name in names:
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
            f.write(solve_bytes(data))
    return True


def main(argv):
    if len(argv) >= 3:
        with open(argv[1], "rb") as f:
            data = f.read()
        with open(argv[2], "wb") as f:
            f.write(solve_bytes(data))
        return 0
    in_dir = None
    out_dir = "/output"
    for env_in, env_out in (("MAKEFUN_INPUT_DIR", "MAKEFUN_OUTPUT_DIR"), ("INPUT_DIR", "OUTPUT_DIR")):
        ei = os.environ.get(env_in)
        if ei and os.path.isdir(ei):
            in_dir = ei
            out_dir = os.environ.get(env_out) or out_dir
            break
    if in_dir is None and os.path.isdir("/input"):
        in_dir = "/input"
    if in_dir is None and os.path.isdir("input"):
        in_dir, out_dir = "input", "output"
    if in_dir is not None and run_files(in_dir, out_dir):
        return 0
    sys.stdout.buffer.write(solve_bytes(sys.stdin.buffer.read()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))