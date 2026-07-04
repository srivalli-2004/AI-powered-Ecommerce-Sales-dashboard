#!/usr/bin/env python3
import sys

def solve_case(N, S, K):
    return S * K

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    # if first number equals count of testcases and remaining size matches, use it
    if len(data) >= 4 and data[0] == (len(data)-1)//3:
        t = data[0]
        idx = 1
        out = []
        for _ in range(t):
            N, S, K = data[idx], data[idx+1], data[idx+2]
            idx += 3
            out.append(str(solve_case(N, S, K)))
        sys.stdout.write("\n".join(out))
    elif len(data) == 3:
        N, S, K = data
        print(solve_case(N, S, K))
    else:
        # fallback: try to parse as sequence of triples
        out = []
        idx = 0
        while idx + 2 < len(data):
            N, S, K = data[idx], data[idx+1], data[idx+2]
            out.append(str(solve_case(N, S, K)))
            idx += 3
        print("\n".join(out))

if __name__ == "__main__":
    main()
