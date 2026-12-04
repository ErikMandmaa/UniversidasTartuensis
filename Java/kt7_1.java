import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.StreamTokenizer;

public class kt7_1 {
    static int n;
    static long[] c;
    static long[] pref; // pref[i] = max T_k for k < i (0-indexed), pref[0] = 0

    // largest index j with c[j] <= u, or -1
    static int find(long u) {
        int lo = 0, hi = n - 1, res = -1;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1;
            if (c[mid] <= u) { res = mid; lo = mid + 1; }
            else hi = mid - 1;
        }
        return res;
    }

    static long best(long u) {
        long best = 0, cnt = 0;
        while (u >= 1) {
            int j = find(u);
            if (j < 0) break;
            best = Math.max(best, cnt + pref[j]);
            cnt++;
            long d = (j == n - 1) ? c[j] - 1 : Math.min(c[j] - 1, c[j + 1] - c[j] - 1);
            u = Math.min(d, u - c[j]);
        }
        return Math.max(best, cnt);
    }

    public static void main(String[] args) throws IOException {
        StreamTokenizer st = new StreamTokenizer(new BufferedReader(new InputStreamReader(System.in)));
        st.nextToken();
        n = (int) st.nval;
        c = new long[n];
        for (int i = 0; i < n; i++) {
            st.nextToken();
            c[i] = (long) st.nval;
        }
        pref = new long[n + 1];
        for (int k = 0; k < n; k++) {
            long d = (k == n - 1) ? c[k] - 1 : Math.min(c[k] - 1, c[k + 1] - c[k] - 1);
            long t = 1 + best(d);
            pref[k + 1] = Math.max(pref[k], t);
        }
        // suurim summa: lõpmatult suur
        System.out.println(best(Long.MAX_VALUE / 4));
    }
}
