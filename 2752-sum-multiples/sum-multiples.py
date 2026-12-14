class Solution(object):
    def sumOfMultiples(self, n):
        """
        :type n: int
        :rtype: int
        """
        
        sum = 0
        i=1

        while i in range (0,n+1):
            if i%3==0:
                sum+=i
            elif i%5 == 0:
                sum+=i
            elif i%7 == 0:
                sum+=i
            i+=1
        return sum
        