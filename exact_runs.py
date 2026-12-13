import sys

def shingles(s, n):
    return {s[i:i + n] for i in range(len(s) - n + 1)}

def main(clean_path, marked_path, orders):
    a = open(clean_path, encoding="utf-8").read()
    b = open(marked_path, encoding="utf-8").read()
    if len(a) != len(b):
        sys.exit("normalized texts differ in length: %d vs %d" % (len(a), len(b)))
    N = len(a)
    pos = [i for i in range(N) if a[i] != b[i]]
    k = len(pos)
    runs = [pos[0]] + [pos[i + 1] - pos[i] - 1 for i in range(k - 1)] + [N - 1 - pos[-1]]
    g = N / k
    print("N", N, "k", k, "epsilon %.6f" % (k / N), "mean spacing %.2f" % g)
    print("n  exact_J  meanspacing_J  actual_J  geometry_err  residual_err")
    for n in orders:
        W = N - n + 1
        U = sum(max(0, r - n + 1) for r in runs)
        exact = U / (2 * W - U)
        u = max(0.0, 1 - n / g)
        mean = u / (2 - u)
        sa, sb = shingles(a, n), shingles(b, n)
        actual = len(sa & sb) / len(sa | sb)
        print("%d  %.4f  %.4f  %.4f  %+.4f  %+.4f" % (n, exact, mean, actual, exact - mean, actual - exact))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3:]] or [3, 5, 10, 20, 40])
