# Name: Anthony M. Lopardo
# Assignment: Final Project
# Reflection: I liked the comprehensive scope of this assignment that reflects CSC105 and Python runtime nature. I enjoyed experimenting chapter eight string methods in box construction. As opposed from previous coding exercises, Python's native string methods can be critical in ensuring code optimization and simplifying string modify operations.
#Despite being liked, I struggled with the box's creation in the transaction history display. Initially, I had flawed results by relying on repetition operators and the len() method when generating the box's outline. After roughly three hours of revision and textbook/Moodle review, the correct results emerged after tinkering f-string format options. The transaction history's output has been written and outputted with correctly aligned results after the resortment of one f-string, along with the several assigned symbols and variables inside.
#Speaking from my previous coding experience, that is, interacting with JavaScript and C++, this semester was an invaluable experience for the hands-on learning of Python, especially for cybersecurity/IT students like myself! Based on my experience, aside from function declaration and logic, I've learned different Python string/data methods and file operations-- this being significant as a former IT intern, Python was widely dependent on remote agent scripts and procedures. Personal experimentation in previous assignments, and this project, as performed in controlled conditions, helped in exploring Python's capabilities (ex. objects, string methods, output results, etc.). Moreover, assignment feedback was helpful to prevent coding misconceptions and error.

#N.B: The code's runtime yielded no exceptions/errors when executed via Pickcode and IDLE Python.

def main():
    fAccountBalanceAML=0.0
    fOriginalBalanceAML=0.0
    iAmountOfTransactionsAML=0
    fTransactionHistoryAML=["Deposited:"] + ["Withdrew:"] + ["Interest:"] + [0.0] * 5
    sLoopAML = "Y"
    #The following variables are initialized prior to entering the loop. A list will be essential in storing transactions and displaying output results.
    import math
    #The math module is imported to utilize its .ceil() method for proper rounding.
    while sLoopAML == "Y":
        #Starts an infinite loop by leaving "sLoopAL" unchanged.
        print("Welcome to Anthony Lopardo's Mini Banking System")
        print("1. Deposit Money\n2. Withdraw Money\n3. Check Balance\n4. View Transaction History\n5. Calculate and Apply Interest\n6. Exit")
        sMessageAML="Choose an option (1-6): "
        iDesiredOptionAML=int(input(sMessageAML))
        #Prints a selection of 6 options to be picked from the user.
        if iDesiredOptionAML==1:
            fOriginalBalanceAML=fAccountBalanceAML
            fTransactionHistoryAML[3]=fAccountBalanceAML=math.ceil(Deposit(fAccountBalanceAML))
        elif iDesiredOptionAML==2:
            fOriginalBalanceAML=fAccountBalanceAML
            fIntermediateCalculationAML=math.ceil(Withdraw(fAccountBalanceAML))
            fTransactionHistoryAML[4]+=fIntermediateCalculationAML
            fAccountBalanceAML-=fIntermediateCalculationAML
            #Since two seperate calculations are needed, the result of Withdraw(fAccountBalanceAML) is assigned as an intermediate calculation for substraction/addition operations. 
        elif iDesiredOptionAML==3:
            CheckBalance(fAccountBalanceAML)
        elif iDesiredOptionAML==4:
            TransactionHistory(fTransactionHistoryAML)
            sFileAML=open("alBankStatements.txt", 'r')
            sTransactionHistoryOutputAML= sFileAML.read()
            sFileAML.close()
            #Using the Python file mode 'read', alBankStatements will be read as of now for writing. alBankStatements will be opened again for satisfying ProduceStatement() requirements later.
            print(sTransactionHistoryOutputAML)
        elif iDesiredOptionAML==5:
            fOriginalBalanceAML=fAccountBalanceAML
            fAccountBalanceAML, fTransactionHistoryAML[5]=InterestApplication(fAccountBalanceAML)
        elif iDesiredOptionAML==6:
            print('Thank you for using the banking system, statement generated. Goodbye!')
            ProduceStatement(fTransactionHistoryAML)
        if iDesiredOptionAML != 4 and iDesiredOptionAML < 7 and fOriginalBalanceAML!= fAccountBalanceAML:
            iAmountOfTransactionsAML+=1
            fTransactionHistoryAML[6]=iAmountOfTransactionsAML
            fTransactionHistoryAML[7]=fAccountBalanceAML
        #Likewise, from the previous exercise, a list is be used as an effort of improving code cleaniness, the list will be used to produce output results.

def getString(sInputtedStringAML):
    sFileAML=open('alBankStatements.txt', 'a')
    sFileAML.write(str(sInputtedStringAML) + '\n')
    return sInputtedStringAML
    sFileAML.close()
    #This method allows the ability of printing and writing of variables, strings, or data, for sustaining code efficiency.

def PromptForInput(fTransactionTypeAML): 
    while fTransactionTypeAML == str(fTransactionTypeAML):
        try:
            sMessageAML="Enter a " + fTransactionTypeAML + ": "
            #This function contains a transaction type argument to easily account prompt type.
            fDepositAmountAML=float(input(sMessageAML))
            if fDepositAmountAML <= 0.0:
                print("Enter a number that is > 0")
                continue
            return fDepositAmountAML 
        except ValueError:
            print("Enter a number that is > 0")
            continue
    
def Deposit(fAccountBalanceAML):
    fAccountBalanceAML+=PromptForInput("Deposit amount")
    print(f'Deposit successful! New balance: $   {fAccountBalanceAML: ,.2f}')
    return fAccountBalanceAML
    #By calling PromptForInput, this function adds a deposit amount to the user balance.

def Withdraw(fAccountBalanceAML):
    fWithdrawalAmountAML=PromptForInput("Withdraw amount")
    fAccountBalanceAML-=fWithdrawalAmountAML
    if fWithdrawalAmountAML>fAccountBalanceAML:
        print("Insufficient funds.")
        return 0.0
    print(f'Withdrawal successful! New balance is: $   {fAccountBalanceAML: ,.2f} ')
    return fWithdrawalAmountAML
    #This function is similar to the structure of Deposit(), except substracts and returns the user's account balance.

def CheckBalance(fAmountedBalanceAML):
    print(f'Your current balance is: $ {fAmountedBalanceAML: ,.2f}')
    #This function simply outputs the user balance when ran.

def TransactionHistory(lAllTransactionsAML):
    sFileAML=open('alBankStatements.txt', 'w')
    sBoxOutlinePart1AML="+"
    sBoxOutlinePart2AML="-"
    sBoxOutlinePart3AML=sBoxOutlinePart2AML.replace(" ", "-")
    #The assembly of the box outline is composed of three parts. Residue whitespace is replaced as "-".
    if lAllTransactionsAML[6] > 0:
        getString("\nTransaction History: \n")
        symbol="|"
        symbol2="$"
        header=(f'{sBoxOutlinePart1AML:<15}{sBoxOutlinePart3AML:^15}{sBoxOutlinePart1AML:>15}')
        #Like the previous exercise, the keyboard symbols | and $ are assigned as a variable to ensure aligned output results.
        sBoxOutlinePart3AML=header.replace(" ", "-")
        getString(sBoxOutlinePart3AML)
        for sTransactionHistoryIndex in range(0, len(lAllTransactionsAML)-5):
            getString(f'|   {lAllTransactionsAML[sTransactionHistoryIndex]:<15}{symbol2:<}{lAllTransactionsAML[sTransactionHistoryIndex+3]:15,.2f}{symbol:>10}')
        #The indexes of categories and their respective values, are repeatedly printed and written using the getString() method.
        getString(sBoxOutlinePart3AML)
    sFileAML.close()

def InterestApplication(fAccountBalanceAML):
    if fAccountBalanceAML == 0.0:
        print("Interest cannot be calculated with a zero-amounted balance.")
        return 0.0
    fInterestRateAML=((PromptForInput("Interest rate")/100)/12)
    fComputedInterestAML=fAccountBalanceAML*fInterestRateAML
    fCombinedInterestAML=fAccountBalanceAML+fComputedInterestAML
    print(f"Interest applied: {fComputedInterestAML: ,.2f}! New balance is: $    {fCombinedInterestAML: ,.2f}")
    return round(fCombinedInterestAML,2), round(fComputedInterestAML, 2)
    #By using a simple interest estimation formula, this function amounts the interest amount and new account balance.

def ProduceStatement(fTransactionHistoryAML):
    TransactionHistory(fTransactionHistoryAML)
    sFileAML=open("alBankStatements.txt", 'r')
    sTransactionHistoryOutputAML= sFileAML.read()
    sFileAML.close()
    sFileAML=open('alBankStatements.txt', 'w')
    sFileAML.write("Anthony Lopardo's Python Mini Banking System")
    sFileAML.write(sTransactionHistoryOutputAML)
    #The first open method is intended to read the immediate state of the transaction history. Then, the second open() to clear alBankStatements for finalized results.
    fTransactionHistoryAML[6]=str(fTransactionHistoryAML[6])
    fTransactionHistoryAML[6]=fTransactionHistoryAML[6].replace('.0','.')
    sFileAML.write(f'\nNumber of transactions: {fTransactionHistoryAML[6]}\nEnding Balance: {fTransactionHistoryAML[7]:,.2f}')
    sFileAML.close()
    raise SystemExit

#According to the Capstone Assignment sample, I've noticed the # of transactions as one, instead of three as demonstrated in this program (one deposit, withdraw, and interest application) when replicating sample output results. I decided to note this as I'm unsure if this may stem from a potential miscalculation.

if __name__ == "__main__":
    main()