class Solution(object):
    def checkDivisibility(self, n):
        """
        :type n: int
        :rtype: bool
        """
        digit = 0
        temp = n
        dig_sum = 0
        dig_prod = 1
        total_sum=0
        while n >0:
            digit = n%10
            n=n//10
            dig_sum+=digit
            dig_prod*=digit
        total_sum = dig_sum+dig_prod
        if temp% total_sum == 0:
            return True
        else:
            return False
        