// Exact incremental Gaussian elimination over a prime field, for primes < 256.
#include <vector>
#include <cstdint>
struct Rank {
    int n, p, r = 0;
    std::vector<std::vector<uint8_t>> piv;
    Rank(int columns, int prime): n(columns), p(prime), piv(columns) {}
    void add(const int64_t *a, int m) {
        std::vector<uint8_t> v(n);
        for (int k = 0; k < m; ++k) {
            for (int j = 0; j < n; ++j) v[j] = a[k*n+j] % p;
            for (int j = 0; j < n; ++j) {
                int c = v[j];
                if (!c) continue;
                if (piv[j].empty()) {
                    int inv = 1;
                    while (inv*c % p != 1) ++inv;
                    for (int h = j; h < n; ++h) v[h] = v[h]*inv % p;
                    piv[j] = v;
                    ++r;
                    break;
                }
                const auto &w = piv[j];
                for (int h = j; h < n; ++h)
                    v[h] = (v[h] + p*(p-1) - c*w[h]) % p;
            }
        }
    }
};
extern "C" {
void* make_rank(int n, int p) { return new Rank(n,p); }
void free_rank(void *p) { delete static_cast<Rank*>(p); }
int add_rows(void *p, const int64_t *a, int m) {
    auto *r = static_cast<Rank*>(p); r->add(a,m); return r->r;
}
int get_rank(void *p) { return static_cast<Rank*>(p)->r; }
}
