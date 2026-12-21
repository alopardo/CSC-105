# Name: Anthony M. Lopardo
# Assignment: Real Estate with Lists
# Reflection: I liked the assignment's inclusion of Python statistical operations from chapter seven. By ensuring correct value computations with temporarily comparing output results using a graphing calculator and by hand (i.e. average[mean], and median results), this was an interesting exercise that also served as  preparation for my Elementary Statistics final regarding value relationships! 
#My struggle involved the coding of a getMedian() function. Achieving the correct structure of the function's conditionals, along with variable assignments became challenging before meeting successful results from experimenting Python mathethematical operators, specifically when deciding to use modulus. Despite this correction, the modulus operator was confusing for conditional statements. After roughly an hour of experimentation with a graphing calculator, I have met and replicated correct calculations into this program (ex. even numbers, or even medians are computed by taking the median length by the modulus and the division two).
#A list is a Python storage object that can contain items of various data types from strings, numbers, and more. As opposed to tuples, a fixed and ordered model, lists are of mutable capacity--allowing dynamic entry or exit of data. With a header name and indexes as storage, which is surrounded with [], lists allow different data modifying methods (for example, .append()).
#I believe lists are a suitable supplement in the Inter Plantentary assignment for maintaining text alignment. While serving a same purpose, specifically intaking data input/output in string terms, list indexes can be used as f-string variables, which can allow easier output formatting. For example, one can apply lists in f-strings to keep printed variables to the left, middle, or right end of the screen.

#N.B: The code's runtime yielded no exceptions/errors when executed via Pickcode.

def getFloatInput(x):
    sLoopAL="y"
    #Starts an infinite loop by leaving "sLoopAL" unchanged.
    while sLoopAL=="y":
        try:
            t=input(x)
            if float(t)<=0.0:
                continue
        except ValueError:
            print("Please input a number that is greater than zero.")
            continue
        break
    return float(t)


def getMedian(fReturnedMedianAL):
    #Using Python's modulus operator, we may determine the odd/even state of a median.
    fMedianLengthAL=len(fReturnedMedianAL)
    if (fMedianLengthAL % 2)/2 == 0:
        fReturnedMedianAL=(fReturnedMedianAL[fMedianLengthAL//2] + fReturnedMedianAL[(fMedianLengthAL-1)//2])//2
    else:
        fReturnedMedianAL=fReturnedMedianAL[(fMedianLengthAL//2)]
    return fReturnedMedianAL


def main():
    sAdditionalValueAL="Y"
    sDollarSignAL="$"
    fInputtedSalesAL=[]
    #Initized variables, the sDollarSignAL variable serves in aligning output results.
    while sAdditionalValueAL == "Y":
        fSalesPriceAL=getFloatInput("Enter property sales value: ")
        fInputtedSalesAL.append(fSalesPriceAL)
        sAdditionalValueAL=input("Enter another value Y or N: ")
        if sAdditionalValueAL == "Y" or sAdditionalValueAL == "N":
            continue
        else:
            sAdditionalValueAL=input("Enter another value Y or N: ")
    fInputtedSalesAL.sort()
    #Sorts user inputted values from the ascending order.
    iIndexAL=1
    for fSaleAL in fInputtedSalesAL:
        print(f'Property {iIndexAL:<}  {sDollarSignAL:^}    {fSaleAL:4,.2f}')
        iIndexAL+=1

    sMixedCategoryAL=['Minimum:', 'Maximum:', 'Total:', 'Average:', 'Median:', 'Commission:'] + [''] * 6
    #To improve code cleaniness, we will construct and display output results using a list.

    fMinimumAL=sMixedCategoryAL[6]=min(fInputtedSalesAL)
    
    fMaximumAL=sMixedCategoryAL[7]=max(fInputtedSalesAL)
    
    fTotalAL=sMixedCategoryAL[8]=sum(fInputtedSalesAL)
    
    fAverageAL=sMixedCategoryAL[9]=sum(fInputtedSalesAL)/len(fInputtedSalesAL)
    
    fMedianAL=sMixedCategoryAL[10]=getMedian(fInputtedSalesAL)
    
    fCommissionAL=sMixedCategoryAL[11]=sum(fInputtedSalesAL)*0.03
    #Clearly determined and defined/calculated values, all respectively assigned as a variable.
    
    #Now, we will output our results via for loop.
    for sIndexAL in range(0, len(sMixedCategoryAL)):
        try:
            print(f'{sMixedCategoryAL[sIndexAL]:<12}{sDollarSignAL:^6} {sMixedCategoryAL[sIndexAL+6]:10,.2f}')
        except IndexError:
            pass
        #This exception handler addresses an IndexError exception that stems from attempted outside index access.

if __name__ == "__main__":
    main()