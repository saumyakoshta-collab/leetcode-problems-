class Solution(object):
    def countDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        
        temp = num
        digit = 0
        count = 0
        while num > 0:
            digit = num % 10
            num = num // 10
            if temp % digit == 0:
                count +=1
        return count
        

        