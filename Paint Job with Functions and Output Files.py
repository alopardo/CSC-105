# Name: Anthony M. Lopardo
# Assignment: Paint Estimator
# Reflection: When using different coding languages, I felt that coding functions were abstract in terms of structure and declaration. I liked the connection created between the Chapter 5 quiz and this assignment, which both focused on global vs. local relationships and stressed the construction of Python functions--which improved my understanding of functions remarkably!
#Even using a similar approach from the last coding assignment, I struggled to ensure the data validation of input prompts in efficient coding terms, particularly getFloatInput(). Writing the input prompts, try/except, and error handling statements in function logic was challenging in terms of Python file features. For example, I attempted to append getFloatInput() and getString() data results through one progress.txt file--the file in which becomes renamed by the customer surname--before resorting to another .txt file, "progress2.txt" to explore file mode features ('a', 'r', and 'w') and resolve the inconsistent writing of output results.
#Functions are a block of code used to execute predefined statements. To code one, the keyword "def" must be written, along with a name and parameter. Ideally, functions must be written in mainstream code to prevent embedding. To use a function, it must be "called", or inputted, from a user by its header via the console. A function may be called with or without a parameter or arguments based on its definition.
#Functions are critical for streamlining code reuse. By signaling block execution with one statement, with or without an argument, functions can drastically reduce redundancy and aid cleaner program execution.
#Functions are very important when investigating and debugging code. Being defined once, functions can make errors/faults much easier to locate through tracebacks. This can make a program's code simpler to understand when analyzed by the author or another person.

def main():
    import os
    iInputIndexAL=1
    sfileAL=open("progress.txt", 'w')
    while iInputIndexAL < 8:
        if iInputIndexAL==1:
            fCurrentPromptAL=fGallonsOfPaintAL = getFloatInput("Input wall space in square feet: ")
        elif iInputIndexAL==2:        
            fCurrentPromptAL=fPaintPricePerGallonAL = getFloatInput("Input paint price per gallon: ")
        elif iInputIndexAL==3:
            fCurrentPromptAL=fFeetPerGallonAL = getFloatInput("Input feet per gallon: ")
        elif iInputIndexAL==4:
            fCurrentPromptAL=fLaborHoursPerGallonAL = getFloatInput("Input labor hours per gallon: ")
        elif iInputIndexAL==5:
            fCurrentPromptAL=fLaborChargePerHourAL = getFloatInput("Labor charge per hour: ")
        elif iInputIndexAL==6:
            sMessageAL="State of the job: "
            sfileAL.write(sMessageAL)
            fCurrentPromptAL=sStateOfJobAL=input(sMessageAL)
        else:
            sMessageAL="Customer Last Name: "
            sfileAL.write(sMessageAL)
            fCurrentPromptAL=sCustomerLastNameAL=input(sMessageAL)
        sfileAL2=open('progress2.txt','r')
        sfileAL.write(sfileAL2.read())
        sfileAL2=open('progress2.txt', 'w')
        sfileAL.write(str(fCurrentPromptAL) + "\n")
        iInputIndexAL+=1
    sfileAL.close()

    showCostEstimate(fLaborChargePerHourAL,sStateOfJobAL,fGallonsOfPaintAL, fLaborHoursPerGallonAL, fPaintPricePerGallonAL,sCustomerLastNameAL)

    os.remove('progress2.txt')
    os.rename('progress.txt', sCustomerLastNameAL+ "_PaintJobOutput.txt")

def getFloatInput(string):
    sLoopAL="y"
    with open("progress2.txt", 'w') as sfileAL:
        while sLoopAL=="y":
            try:
                sfileAL.write(string)
                sInputtedFloatAL=input(string)
                if float(sInputtedFloatAL)<=0.0:
                    sLineAL= "Please input a non-zero positive value."
                    sfileAL.write(sInputtedFloatAL + "\n" + sLineAL + "\n")
                    print(sLineAL)
                    continue
            except ValueError:
                sLineAL= "Please input a valid numeric value."
                sfileAL.write(sInputtedFloatAL + "\n" + sLineAL + "\n")
                print(sLineAL)
                continue
            break
    return float(sInputtedFloatAL)


def getString(string):
    sfileAL=open("progress.txt", 'a')
    sfileAL.write(str(string) + '\n')
    print(string)
    return string

def getGallonsOfPaint(gal):
    return int(round(gal/112,0))

def getLaborHours(LabHrPerGal, gal):
    return float(LabHrPerGal * getGallonsOfPaint(gal))

def getLaborCost(LabChrgPerHr, LabHrPerGal, gal):
    return float(getLaborHours(LabHrPerGal, gal) * LabChrgPerHr)

def getPaintCost(PaintPrPerGal, gal):
    return float((PaintPrPerGal*getGallonsOfPaint(gal)))

def getSalesTax(state):
    if state == "CT":
        fStateTaxAL=0.06
    elif state == "MA":
        fStateTaxAL=0.0625
    elif state == "ME":
        fStateTaxAL=0.085
    elif state == "RI":
        fStateTaxAL=0.07
    elif state == "VT":
        fStateTaxAL=0.06
    else:
        fStateTaxAL=0.0
    return fStateTaxAL

def showCostEstimate(LabChrgPerHr, state, gallons, LabHrPerGal, PaintPrPerGal, surname):
    getString("Gallons of paint: " + str(getGallonsOfPaint(gallons)))
    
    getString("Hours of labor: " + str(getLaborHours(LabHrPerGal, gallons)))

    getString("Paint charges: $" + str(format(getPaintCost(PaintPrPerGal, gallons), ',.2f')))

    getString("Labor charges: $" + str(format(getLaborCost(LabChrgPerHr, LabHrPerGal, gallons), ',.2f')))

    fSalesTaxComputationAL=float(getPaintCost(PaintPrPerGal, gallons)+((getLaborCost(LabChrgPerHr, LabHrPerGal, gallons))))

    getString("Tax: $" + str(format(getSalesTax(state)*fSalesTaxComputationAL,',.2f')))

    fComputeEstimate=getPaintCost(PaintPrPerGal, gallons) + getLaborCost(LabChrgPerHr, LabHrPerGal, gallons) + getSalesTax(state)*fSalesTaxComputationAL
    sfileAL=open("progress.txt", 'a')
    sLineAL="Grand total: $" + str(format(fComputeEstimate, ",.2f"))
    getString(sLineAL)
    getString("File: "+ surname + "_PaintJobOutput.txt was created.")

main()