import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        int n = Integer.parseInt(br.readLine().trim());

        StringTokenizer st = new StringTokenizer(br.readLine());
        long[] a = new long[n];

        for (int i = 0; i < n; i++) {
            a[i] = Long.parseLong(st.nextToken());
        }

        long INF = Long.MAX_VALUE / 4;

        long[] dp = new long[n + 1];
        Arrays.fill(dp, INF);
        dp[0] = 0;

        int ans = 0;

        for (int i = 0; i < n; i++) {
            for (int k = ans; k >= 0; k--) {
                if (dp[k] < a[i]) {
                    dp[k + 1] = Math.min(
                        dp[k + 1],
                        dp[k] + a[i]
                    );
                    ans = Math.max(ans, k + 1);
                }
            }
        }

        System.out.println(ans);
    }
}