#Name: Anthony M. Lopardo
#Assignment: Compound Loops
#Reflection: I liked the assignment's expansion of Python conditionals through for/while loop repetition. More importantly, I appreciate the exercise's emphasis on exception keywords to present the criticality of error handling.  
#I struggled with interpreting the relationship of while loop and if loop for improving code efficiency of input values. One time, using an "index" to define input prompt order, I attempted to transform three separate "while" conditionals into one via walrus operators with "or" logical operators for prompting user input, which was unsuccessful. I considered this approach for reducing execution redundancy through one "while" conditional, before coding an if/elif/else decision structure.
#While conditionals can be used when statements are cycled through indefinitely, typically with infinite loops and code execution in unknown intervals. On the other hand, for loops contain a fixed interval, iterating through a block of code before reaching an eventual halt.
#I used both while/for loops for data validation, compounding the monthly interest rate and estimating the goal amount. With one "while" loop (line 14), the program can efficiently control input prompt order based on an index (iMessageIndexAL) in an iteration, therefore removing the need of multiple loop statements. I leveraged except() and try() statements as an error handling technique to detect invalid input. I've decided in using a "for" loop, iterating up to a user-defined number of months, to compute the monthly interest rate. I defined  iEstimatedMonthsAL to estimating the number of months needed to reach the user goal balance.
#In total, I coded two while loop statements, one I chose to manage user input prompt sequence, a second one as mandatory for computing the number of months to attain goal balance, and one for loop to estimate monthly compounded interest up to the number of user-defined months. I've used three loop statements altogether.
#I learned data validation features of the while loop conditional, specifically try() and except(). These blocks are imperative when handling runtime exceptions--accounting invalid input types on non-numerial input and undefined variables-- to prevent program interruptions and  minimize excess initialization.
#This exercise helped me learn continue/break statements under its active use. The inclusion of "continue" statements is vital for if/elif conditionals within the sMessageIndexAL loop in controlling the variable's value--ensuring proper prompting of inputs and error handling. In contrast, the "break" statement completely withdraws from a current decision structure to the main code, the "continue" statement only restarts a current iteration.
#I learned the relationship of loop statements--while and for loop--through experimentation as an attempt to enhance code efficiency and functionality. Although for loops are helpful if a number of iterations is known, I personally prefer while loops as a dynamic option if the latter is unknown.

iMessageIndexAL=1
sZeroMessageAL=""
iEstimatedMonthsAL=0
fGoalInterestAL=0.0

while iMessageIndexAL < 5:
    try:
        if iMessageIndexAL==1:
            fCurrentPromptAL=fDepositAL=float(input("What is the original deposit (positive): "))        
        elif iMessageIndexAL==2: 
            fCurrentPromptAL=fInterestRateAL=float(input("What is the interest rate (positive): "))
        elif iMessageIndexAL==3:
            fCurrentPromptAL=iMonthsAL=int(input("What is the number of months (positive): "))
        elif iMessageIndexAL==4:
            fCurrentPromptAL=fGoalAL=float(input("What is the goal amount (can be 0 but not negative): "))

        if fCurrentPromptAL < 0.0 and iMessageIndexAL == 4 or (iMessageIndexAL == 4 and fCurrentPromptAL != float(fCurrentPromptAL)):
            sZeroMessageAL=" or a zero" 

        if (fCurrentPromptAL < 1 and iMessageIndexAL <= 3) or (fCurrentPromptAL < 0 and iMessageIndexAL == 4):
            print("Please enter a positive numeric value" + sZeroMessageAL)
            continue
        iMessageIndexAL+=1
    except ValueError:
        print("Please enter a positive numeric value" + sZeroMessageAL)
  
fInterestRateAL/=100.0
fMonthlyInterestRateAL=fInterestRateAL/12.0

for m in range(1,iMonthsAL+1):      
    fComputedInterestAL=fDepositAL*(1+fMonthlyInterestRateAL)**((iMonthsAL*m)/12)
    print(f'Month: {m} Account balance is: $ {fComputedInterestAL:,.2f}')

while fGoalInterestAL < fGoalAL and fDepositAL < fGoalAL:
        iEstimatedMonthsAL+=1
        fGoalInterestAL=fDepositAL*(1+fMonthlyInterestRateAL)**((iEstimatedMonthsAL*iMonthsAL)/12)

print(f'It will take: {iEstimatedMonthsAL} month(s) to reach the goal of $ {fGoalAL:,.2f}')