# Name: Anthony M. Lopardo
# Assignment: Real Estate with Lists
# Reflection: I liked the assignment's inclusion of Python mathethematical operations from chapter seven. Ensuring correct value computations by temporarily comparing output results using Python statistics module and by hand, this exercise was beneficial in preparation for an Elementary Statistics final to understand value relationships.
#My struggle involved the coding of a getMedian() function. Achieving the correct structure of the function's conditionals, along with variable assignments became challenging before meeting successful results from experimenting Python mathethematical operators. 
#A list is a Python storage object that can contain items of various data types from strings, numbers, and more. As opposed to tuples, a fixed and ordered model, lists are of mutable capacity--allowing dynamic entry or exit of data.
#I believe lists as a suitable supplement in the Paint Job assignment in file writing automation. While serving the same purpose, specifically intaking data input/output in string terms, lists can store content centrally and possibly prevent file exceptions or runtime crashes. For example, one can declare a list as a variable and gather the content of other functions; the variable's data can then become replicated onto a new file through for loops.

def getFloatInput(x):
    sLoopAL="y"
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


def getMedian(x):
    if (len(x) % 2)/2 == 0:
        x=(x[(len(x)//2)] + x[((len(x)-1)//2)])//2
    else:
        x=x[(len(x)//2)]
    return x

def main():
    sLoopAL="Y"
    sInputtedSalesAL=[]
    while sLoopAL == "Y":
        fSalesPriceAL=getFloatInput("Enter property sales value: ")
        sInputtedSalesAL.append(fSalesPriceAL)
        sAdditionalValueAL=input("Enter another value Y or N: ")
        if sAdditionalValueAL == "Y":
            continue
        else:
            sAdditionalValueAL=input("Enter another value Y or N: ")
    sInputtedSalesAL.sort()
    iIndexAL=1
    for item in sInputtedSalesAL:
        print("Property " + str(iIndexAL) + " $   " + format(item, ",.2f"))
        iIndexAL+=1
    
    print("Minimum:    $   " + str(format(min(sInputtedSalesAL), ",.2f")))
    print("Maximum:    $   " + str(format(max(sInputtedSalesAL), ",.2f")))
    print("Total:      $   " + str(format(sum(sInputtedSalesAL), ",.2f")))
    print("Average:    $   " + str(format(sum(sInputtedSalesAL)/len(sInputtedSalesAL), ",.2f")))
    print("Median:     $   " + str(format(getMedian(sInputtedSalesAL), ",.2f")))
    print("Commission: $   " + str(format(sum(sInputtedSalesAL)*0.03, ",.2f")))

main()