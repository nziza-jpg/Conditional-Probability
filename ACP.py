RB = int(input("Enter number of red balls: "))
BB = int(input("Enter number of blue balls: "))
WB = int(input("Enter number of white balls: "))

total = RB+BB+WB

prob_w = WB/total

print("Probability that the second ball is white given that the first one is white")
print(round((prob_w),3))