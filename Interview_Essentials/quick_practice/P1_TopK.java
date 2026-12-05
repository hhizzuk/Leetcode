import java.util.*;

// Return the k most frequent words. Ties: alphabetical order.
// Example: ["a","b","a","c","b","a"], k=2 -> ["a","b"]
public class P1_TopK {
    static List<String> topK(String[] words, int k) {
        Map<String, Integer> freq = new HashMap<>();

        for (int i = 0; i < words.length; i++) {
            freq.put(words[i], freq.getOrDefault(words[i], 0) + 1);
        }

        PriorityQueue<Map.Entry<String, Integer>> minHeap = new PriorityQueue<>(
          (a, b) -> a.getValue() - b.getValue()
        );

        for (Map.Entry<String, Integer> entry : freq.entrySet()) {
            minHeap.offer(entry);
            if (minHeap.size() > k) {
                minHeap.poll();
            }
        }

        List<String> res = new

    }

    public static void main(String[] args) {
        check(topK(new String[]{"a","b","a","c","b","a"}, 2), List.of("a","b"));
        check(topK(new String[]{"x","y"}, 5), List.of("x","y"));        // k > distinct
        check(topK(new String[]{"b","a"}, 1), List.of("a"));            // tie -> alphabetical
        check(topK(new String[]{}, 3), List.of());                      // empty
    }
    static void check(Object got, Object want) {
        System.out.println((got.equals(want) ? "PASS " : "FAIL ") + got + " expected " + want);
    }
}
