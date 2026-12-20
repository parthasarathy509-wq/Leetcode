class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        long long res = 0;
        int n = nums.size();
        for (int i=0; i<n; i++) {
            int big = -1000000000, small = 1000000000;
            for (int j=i; j<n; j++) {
                big = max(big, nums[j]);
                small = min(small, nums[j]);
                res += big-small;
            }
        }
        return res;
    }
};