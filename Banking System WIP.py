# Name: Anthony M. Lopardo
# Assignment: Final Project
# Reflection: 
#
#

def main():
    fAccountBalanceAML=0.0
    fTransactionHistoryAML=["Deposited:"] + ["Withdrew:"] + ["Interest:"] + [0.0] * 5
    iNumOfTransactionsAML=0
    sLoopAML = "Y"
    import math
    
    while sLoopAML == "Y":
        print("Welcome to Anthony Lopardo's Mini Banking System")
        print("1. Deposit Money\n2. Withdraw Money\n3. Check Balance\n4. View Transaction History\n5. Calculate and Apply Interest\n6. Exit")
        sMessageAML="Choose an option (1-6): "
        iDesiredOptionAML=int(input(sMessageAML))
        if iDesiredOptionAML==1:
            fIntermediateCalculationAML=round(Deposit(fAccountBalanceAML), 2)
            fAccountBalanceAML=fIntermediateCalculationAML
            fTransactionHistoryAML[3]=fIntermediateCalculationAML
        elif iDesiredOptionAML==2:
            fIntermediateCalculationAML=round(Withdraw(fAccountBalanceAML), 2)
            fTransactionHistoryAML[4]+=fIntermediateCalculationAML
            fAccountBalanceAML-=fIntermediateCalculationAML
        elif iDesiredOptionAML==3:
            CheckBalance(fAccountBalanceAML)
        elif iDesiredOptionAML==4:
            TransactionHistory(fTransactionHistoryAML)
            sFileAML=open("amlProgress.txt", 'r')
            sTransactionHistoryOutputAML= sFileAML.read()
            sFileAML.close()
            print(sTransactionHistoryOutputAML)
        elif iDesiredOptionAML==5:
            fAccountBalanceAML, fTransactionHistoryAML[5]=InterestApplication(fAccountBalanceAML)
        elif iDesiredOptionAML==6:
            print('Thank you for using the banking system, statement generated. Goodbye!')
            ProduceStatement(fTransactionHistoryAML)
            raise SystemExit
        if iDesiredOptionAML != 4:
            iNumOfTransactionsAML+=1
            fTransactionHistoryAML[6]=iNumOfTransactionsAML
            fTransactionHistoryAML[7]=fAccountBalanceAML

def getString(sInputtedStringAML):
    sFileAML=open('amlProgress.txt', 'a')
    sFileAML.write(str(sInputtedStringAML) + '\n')
    return sInputtedStringAML
    sFileAML.close()

def PromptForInput(fTransactionTypeAML): 
    while fTransactionTypeAML == str(fTransactionTypeAML):
        try:
            sMessageAML="Enter a " + fTransactionTypeAML + ": "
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
    print("Deposit successful! New balance: $   " + str(fAccountBalanceAML))
    return fAccountBalanceAML

def Withdraw(fAccountBalanceAML):
    fWithdrawalAmountAML=PromptForInput("Withdraw amount")
    fAccountBalanceAML-=fWithdrawalAmountAML
    if fWithdrawalAmountAML>fAccountBalanceAML:
        print("Insufficient funds.")
        return 0.0
    print(f'Withdrawal successful! New balance is: $   {fAccountBalanceAML: ,.2f} ')
    return fWithdrawalAmountAML
    
def CheckBalance(fAmountedBalanceAML):
    print(f'Your current balance is: $ {fAmountedBalanceAML: ,.2f}')

def TransactionHistory(lAllTransactionsAML):
    sFileAML=open('amlProgress.txt', 'w')
    sBoxOutlineAML="+"
    sBoxOutlineAML2="-"
    sBoxOutlineAML3=sBoxOutlineAML2.replace(" ", "-")
    if lAllTransactionsAML[6] > 0:
        getString("\nTransaction History: \n")
        symbol="|"
        symbol2="$"
        header=(f'{sBoxOutlineAML:<15}{sBoxOutlineAML3:^15}{sBoxOutlineAML:>15}')
        sBoxOutlineAML3=header.replace(" ", "-")
        getString(sBoxOutlineAML3)
        for sTransactionHistoryIndex in range(0, len(lAllTransactionsAML)-5):
            getString(f'|   {lAllTransactionsAML[sTransactionHistoryIndex]:<15}{symbol2:<}{lAllTransactionsAML[sTransactionHistoryIndex+3]:15,.2f}{symbol:>10}')
        getString(sBoxOutlineAML3)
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

def ProduceStatement(fTransactionHistoryAML):
    TransactionHistory(fTransactionHistoryAML)
    sFileAML=open("amlProgress.txt", 'r')
    sTransactionHistoryOutputAML= sFileAML.read()
    sFileAML.close()
    sFileAML=open('amlProgress.txt', 'w')
    sFileAML.write("Anthony Lopardo's Python Mini Banking System")
    sFileAML.write(sTransactionHistoryOutputAML)
    fTransactionHistoryAML[6]=str(fTransactionHistoryAML[6])
    fTransactionHistoryAML[6]=fTransactionHistoryAML[6].replace('.0','.')
    sFileAML.write(f'\nNumber of transactions: {fTransactionHistoryAML[6]}\nEnding Balance: {fTransactionHistoryAML[7]:,.2f}')
    sFileAML.close()

main()