class Solution {
    public int[] twoSum(int[] nums, int target) {
        HashMap<Integer, Integer> dict = new HashMap<>();

        for (int i = 0; i < nums.length; i++) {
            int val = target - nums[i];
            if (dict.containsKey(val)) {
                return new int[]{dict.get(val), i};
            }
            else {
                dict.put(nums[i], i);
            }
        }
        return new int[]{-1, -1};
    }
}