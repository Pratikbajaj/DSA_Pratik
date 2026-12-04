class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        if (nums.empty()) return 0;
        unordered_set<int> st(nums.begin(), nums.end());
        int longest = 1;
        for (int x : st) {
            if (st.find(x - 1) == st.end()) {   // x starts a sequence
                int cnt = 1;
                while (st.find(x + cnt) != st.end()) cnt++;
                longest = max(longest, cnt);
            }
        }
        return longest;
    }
};