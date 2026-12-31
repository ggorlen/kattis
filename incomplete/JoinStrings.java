// https://stackoverflow.com/questions/62020672/run-time-error-on-kattis-problem-java-problem-join-strings?rq=1
// TLE initially (see history), then wrong answer here
// could take the naive/slow string concat version, then fuzz test against this version
import java.util.*;

public class JoinStrings {
    public static void main(String args[]) {
        var sc = new Scanner(System.in);
        int n = sc.nextInt();
        var nodes = new ArrayList<Node>(n);

        for (int i = 0; i < n; i++) {
            nodes.add(new Node(sc.next()));
        }

        int a = -1;
        for (int i = 1; i < n; i++) {
            a = sc.nextInt() - 1;
            int b = sc.nextInt() - 1;
            var aa = nodes.get(a);
            var bb = nodes.get(b);

            if (aa.tail != null) {
                aa.tail.next = bb;
            }

            aa.tail = bb;

            if (aa.next == null) {
                aa.next = bb;
            }
        }

        var sb = new StringBuilder();

        for (var node = nodes.get(a); node != null; node = node.next) {
            sb.append(node.data);
        }

        System.out.println(sb);
        sc.close();
    }

    static class Node {
        public String data;
        public Node next;
        public Node tail; // for root nodes, avoids having to traverse to end of linked list

        public Node(String data) {
            this.data = data;
            this.next = null;
            this.tail = null;
        }
    }

}
