'''
Name: Daniel Nguyen
Date: August 25, 2025
Description: This program multiplies a number by 24 using only addition operations.

'''

def multiply_by_24(n):
    # Create temp1 = 8n using three doublings  
    temp1 = n
    temp1 = temp1 + temp1 # 2n
    temp1 = temp1 + temp1 # 4n
    temp1 = temp1 + temp1 # 8n

    # Create temp2 = 16n using four doublings
    temp2 = n
    temp2 = temp2 + temp2 # temp2 = 2n
    temp2 = temp2 + temp2 # temp2 = 4n
    temp2 = temp2 + temp2 # temp2 = 8n
    temp2 = temp2 + temp2 # temp2 = 16n

    # Add temp1 + temp2 to get 24n
    result = temp1 + temp2 # temp3 = 24n
    return result

