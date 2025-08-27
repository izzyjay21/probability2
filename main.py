# 30# of students are freshmen 75% eats in the dinning hull 
# 70% not feshmen , 60% chance eats in the dinning hull

def  a_b(a,b):
    if a == 1:
        prob_student = 0.3
        if b == 1:
          prob_dining = 0.75
        else:      
          prob_dining = 0.25
    elif a ==2:  
        prob_student = 0.70
        if b == 1:
           prob_dining = 0.60
        else:
           prob_dining = 0.40

    prob_a_b = prob_student * prob_dining   
    return(prob_a_b)  

print("is the student a freshman?\n 1.yes \n 2.no")  
a = int(input("enter your chose"))
print("is the student eating in the dinning hull \n 1.yes \n 2.no")
b = int(input("enter your chose"))
print("probability of both events happening is", a_b(a,b))