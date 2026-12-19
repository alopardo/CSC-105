#Name: Anthony M. Lopardo
#Assignment: Compound Interest
#Reflection: I like how the compound interest formula in this exercise is used to foster Python syntax practice. This exercise made rewriting mathematical expressions feel more intuitive when creating advanced statements.
#I've struggled to establish correct arithmetic operations when translating the compound interest formula into Python. Specifically, I incorrectly combined the power variables [mt or m*t] by simply multiplying the two terms together, therefore producing arbitrary results and failing order of operations compliance. Parentheses placement is critical for intermediate calculations in order to correspond with algebraic orders of operations and avoiding calculated/syntax errors.
#I had to use parentheses on the compound interest formula to compute future value to enforce mathematical order of operations for the Python interpreter. Just like in ordinary math, terms enclosed by parentheses are calculated first before continuing operator precedence (PEMDAS). If the orders of precedence were excluded, it would be impossible to multiply 1+r/m and **mt together, thereby producing incorrect results.
#1. This exercise reinforced my understanding how mathematical expressions are implemented differently depending on a computer's logic. Although all computers arguably share the binary number system--a foundational machine language--, compilers are high-level language programs that distinctly convert statements into binary. For example, as someone who coded Arduino circuits using C++, division truncation is automatic while Python requires integer division operators: every language is logically different.
#2. I've become more familiar with Python mathematical operators, particularly exponents and parentheses. Compared to algebra, Python strictly processes expressions based on a syntax (for example, 3(3x+2) equates to 3*(3x+2) in Python). My error unconsciously rewriting the compound interest formula in algebraic syntax was a temporary struggle I immediately resolved.
#3. I've learned additional format options to establish multiple symbol isolators and string/integer concateration using format() instead of f-strings.

fPrincipalAL=float(input('Enter the starting principal: '))
fAnnualInterestRateAL=float(input('Enter the annual interest rate: '))
iInterestCompoundedInstancesAL=int(input('How many times each year is the interest compounded: '))
iInterestPeriodAL=int(input('How many years will the account gain interest: '))

fAnnualInterestRateAL=fAnnualInterestRateAL/100

fComputedInterestAL=fPrincipalAL*(1+fAnnualInterestRateAL/iInterestCompoundedInstancesAL)**(iInterestCompoundedInstancesAL*iInterestPeriodAL)

print('At the end of ' + str(iInterestPeriodAL) + ' years, the balance will be $', format(fComputedInterestAL, ',.2f'))