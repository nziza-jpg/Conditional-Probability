def prob_a_and_b(a,b,total):
    #probability of event a
    prob_a = orange/total

    #probability of event b
    prob_bga = blue/(total-1)

    #probability of intersection of events a and b
    prob_AandB = prob_a * prob_bga

    #add retuen statement here
    return round(prob_AandB,3)

#taking input for total number of orange and blue balls
orange = int(input("Enter number of orange balls: "))
blue = int(input("Enter number of blue balls: "))
total=orange+blue

#call function for final result
print("Probability of getting 1st orange and 2nd a blue ball: ")
print(prob_a_and_b(orange,blue,total))
