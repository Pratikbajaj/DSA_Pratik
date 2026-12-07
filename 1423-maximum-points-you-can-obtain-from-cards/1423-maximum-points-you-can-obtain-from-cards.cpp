class Solution {
public:
    int maxScore(vector<int>& nums, int k) {
        int n = nums.size();
        int leftSum =0,rightSum=0,MaxSum=0;
        for(int i=0;i<k;i++){
            leftSum+=nums[i];
        }
        MaxSum = leftSum;
        int rindex = n-1;
        for(int i=k-1;i>=0;i--){
            leftSum = leftSum - nums[i];
            rightSum = rightSum + nums[rindex];
            rindex = rindex -1;
            MaxSum = max(MaxSum,leftSum+rightSum);
        }
        return MaxSum;
    }
};