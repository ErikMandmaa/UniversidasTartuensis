#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;

    vector<long long> a(N);
    for (auto &x : a) cin >> x;

    const long long INF = (1LL << 62);

    vector<long long> dp(N + 1, INF);
    dp[0] = 0;

    int ans = 0;

    for (int i = 0; i < N; i++) {
        for (int k = ans; k >= 0; k--) {
            if (dp[k] < a[i]) {
                dp[k + 1] = min(dp[k + 1], dp[k] + a[i]);
                ans = max(ans, k + 1);
            }
        }
    }

    cout << ans << '\n';

    return 0;
}