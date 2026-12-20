class Solution(object):
    def subtractProductAndSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        #n = int(input("Enter a number: "))
        digit = 0
        prod = 1
        sum = 0
        while n > 0:
            digit = n % 10
            prod*=digit
            sum+=digit
    
            n = n // 10
        diff = prod - sum
        return diff
