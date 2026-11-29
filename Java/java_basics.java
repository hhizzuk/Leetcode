import java.util.*;

class Solution {
    //public int method returns an int
    public int example(int[] nums) {
        hashMap<Integer, Integer> map = new HashMap<>();

        for (int num : nums): {
            //eq to Pythons dict.get(ket, default)
            map.put(num, map.getOrDefault(num, 0) + 1);
        }

        return map.size();
    }
}


//HashMap
HashMap<Integer, Integer> map = new HashMap<>();

map.put(5, 1);
map.get(5);
map.containsKey(5);
map.getOrDefault(5, 0);

//HashSet
hashSet<Integer> seen = new HashSet<>();
seen.add(5);
seen.contains(5);
seen.remove(5);

//ArrayList -- grow & shrink
ArrayList<Integer> result = new ArrayList<>();
result.add(1);
//get element at idx 0
result.get(0);
result.size()

//Array -- fixed size
int[] nums;

//Queue/BFS
Queue<Integer> queue = new LinkedList<>();
//offer adds 1 to back of queue
queue.offer(1);
//rms first element & returns val -> eq to .pop
int current = queue.poll();
queue.isEmpty()

//Sorting
Arrays.sort(nums)
