from os import listdir


def solve():
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    head = data[: data.find(b"\n")].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        if m > 10 * n:
            # Dense graph: most edges are never taken, so keep weights as
            # zero-padded byte tokens (lexicographic order is numeric
            # order at equal length) and convert only the taken ones.
            from itertools import repeat

            toks = data.split()
            us = list(map(int, toks[2::3]))
            vs = list(map(int, toks[3::3]))
            wt = toks[4::3]
            # Pad only to the widest weight present (weights run to
            # 2^62 - 1, but many tests use far smaller ones): shorter
            # tokens compare faster in the sort, same numeric order.
            width = max(map(len, wt))
            pad = list(map(bytes.rjust, wt, repeat(width), repeat(b"0")))
            idx = list(range(m))
            idx.sort(key=pad.__getitem__)
            ws = None
        else:
            nums = list(map(int, data.split()))
            us = nums[2::3]
            vs = nums[3::3]
            ws = nums[4::3]
            wt = None
            idx = list(range(m))
            idx.sort(key=ws.__getitem__)
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for i in idx:
            ru = parent[us[i]]
            rv = parent[vs[i]]
            if ru == rv:
                continue
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += int(wt[i]) if wt is not None else ws[i]
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write(str(answer) + "\n")


solve()
