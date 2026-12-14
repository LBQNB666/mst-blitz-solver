import json
import os

def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), 'rb') as fh:
        data = fh.read()
    # Input is plain decimal integers separated by single spaces and LFs,
    # so it parses as a JSON array once the separators become commas.
    a = json.loads(b'[' + data.rstrip().replace(b'\n', b',').replace(b' ', b',') + b']')
    n = a[0]
    rest = a[2:]
    # Pack each edge into one int: weight in the high bits (exact, up to
    # 2^62), then the two endpoints (each below 50000 < 2^16). Sorting
    # these ints sorts by weight, and the total stays an exact integer.
    edges = sorted((w << 32) | (u << 16) | v
                   for u, v, w in zip(rest[0::3], rest[1::3], rest[2::3]))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for k in edges:
        x = (k >> 16) & 65535
        y = k & 65535
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        while parent[y] != y:
            parent[y] = parent[parent[y]]
            y = parent[y]
        if x != y:
            if size[x] < size[y]:
                x, y = y, x
            parent[y] = x
            size[x] += size[y]
            total += k >> 32
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1
    out_name = name[:-2] + 'out' if name.endswith('.in') else name + '.out'
    with open(os.path.join(out_dir, out_name), 'w') as fh:
        fh.write(str(ans) + '\n')

main()
