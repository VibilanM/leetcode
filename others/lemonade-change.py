# At a lemonade stand, each lemonade costs $5. 
# Customers are standing in a queue to buy from you and order one at a time (in the order specified by bills). 
# Each customer will only buy one lemonade and pay with either a $5, $10, or $20 bill. 
# You must provide the correct change to each customer so that the net transaction is that the customer pays $5.

# Note that you do not have any change in hand at first.

# Given an integer array bills where bills[i] is the bill the ith customer pays, 
# return true if you can provide every customer with the correct change, or false otherwise.

class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        total = {5: 0, 10: 0, 20: 0}
        for i in bills:
            if i == 5:
                total[5] += 1
            if i == 10:
                if total[5] > 0:
                    total[10] += 1
                    total[5] -= 1
                else:
                    return False
            elif i == 20:
                if total[5] > 0 and total[10] > 0:
                    total[20] += 1
                    total[10] -= 1
                    total[5] -= 1
                elif total[5] >= 3:
                    total[20] += 1
                    total[5] -= 3
                else:
                    return False
        return True