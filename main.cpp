#include <cstdint>
#include <iostream>

namespace {
constexpr int kMaxN = 500;
constexpr std::int64_t kMod = 1000000007;
bool allowed[kMaxN][kMaxN];
std::int64_t tree[kMaxN][kMaxN];
std::int64_t boundary[kMaxN][kMaxN];
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n;
    if (!(std::cin >> n)) return 0;
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            int value;
            std::cin >> value;
            allowed[i][j] = (value != 0);
        }
        tree[i][i] = 1;
    }

    for (int length = 2; length <= n; ++length) {
        for (int left = 0; left + length <= n; ++left) {
            const int right = left + length - 1;
            // Removing the boundary edge leaves two contiguous trees.
            if (allowed[left][right]) {
                for (int split = left; split < right; ++split) {
                    boundary[left][right] =
                        (boundary[left][right] +
                         tree[left][split] * tree[split + 1][right]) % kMod;
                }
            }
            // The first edge on the left-to-right path ends at pivot.
            for (int pivot = left + 1; pivot <= right; ++pivot) {
                tree[left][right] =
                    (tree[left][right] +
                     boundary[left][pivot] * tree[pivot][right]) % kMod;
            }
        }
    }
    std::cout << tree[0][n - 1] << '\n';
}
