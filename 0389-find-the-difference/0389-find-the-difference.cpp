class Solution {
public:
    char findTheDifference(string s, string t) {
        unordered_map<char,int> a;
        for(char c:t){
            a[c]++;
        }
        for(char c:s){
            a[c]--;
        }
        for(auto &[ch,cnt]:a){
            if(cnt==1){
                return ch;
            }
        }
        return 0;
    }
};