class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num<=1:
            return False

        perfect = 1
        for i in range(2,int(num**0.5)+1):
            if num%i==0:
                perfect += i
                if i!= num//i:
                    perfect += num//i
        
        if perfect == num:
            return True
        else:
            return False 