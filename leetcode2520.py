class Solution(object):
    def countDigits(self, num):
        i=num
        a=0
        while num>0:
            digit=num%10
            if digit!=0 and i%digit==0:
                a+=1
            num = num//10
        return a    
         

num = int(input("Enter your number: "))

sol = Solution()
output = sol.countDigits(num)

print(output)

 
