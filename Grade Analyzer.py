# Name: Anthony M. Lopardo
# Assignment: Grade Analyzer
# Reflection: I like how this exercise draws a connection from conditionals, a popular mathematical algorithm, specifically grade averages. In school environments, averages are a critical component to the creation of grade programs. Building the grade analyzer was an interesting experience to create a commonplace algorithm that can be familiar but unfathomable from a technical viewpoint.
#My main struggle involved ensuring a code efficient grade drop feature. After code investigation and emailed guidance, I decided to define a divisor variable with 3 or 4--the values depending on grade drop declaration-to enable one-time average computation. I also facilitated the nested decision structure of the grade drop algorithm by replacing several if statements with if/elif/else structure.
#Once a user inputs "Y", indicating they want to drop the lowest grade, I instructed the program through a nested decision structure to identify and exclude the lowest test score of all four scores. To maintain code efficiency, one elif checks if the lateral input does not equal to "N". Because only one average variable is in mainstream code and is computed off the divisor value, this allowed correct average calculations and removed the need of more conditionals. I used three if statements: one deciding if a grade drop is indicated, another having "and" logical operators, and one with succeeding elif/else statements.
#I learned more coding-efficient techniques for not only minimizing obfuscated/redundant code, but when maintaining proper sequence execution. Similar to the previous exercise, using several if conditionals triggered out-of-order statement execution. As a concise solution, I redefined if conditionals below user-input lines with if/elif/else structure, similarly with else statements from the previous exercise.
#I learned the importance of SystemExit/stop statements for stopping a program. Stop statements prevented execution missteps during runtime and unintended output by forcing the program into a complete stop.
#I improved my understanding of logical and mathematical operators in conditional statements. I originally stacked if statements using less than symbols (<) to discover the lowest score, before transforming to elif/else "and" operators to minimize if/elif statement redundancy, improving code efficiency and legibility.

iLowestGradeAL=0
fDivisorAL=4.0

sNameAL = str(input("Input the name of the person that we are calculating the grades for: "))

iTest1AL=int(input("Test 1: "))
iTest2AL=int(input("Test 2: "))
iTest3AL=int(input("Test 3: "))
iTest4AL=int(input("Test 4: "))

sDropAL=str(input("Do you wish to Drop the Lowest Grade Y or N? "))

if iTest1AL < 0 or iTest2AL < 0 or iTest3AL < 0 or iTest4AL < 0:
    print('Test scores must be greater than 0.')
    raise SystemExit

if sDropAL == "Y":
    fDivisorAL=3.0

    if iTest1AL < iTest2AL and iTest1AL < iTest3AL and iTest1AL < iTest4AL:
        iLowestGradeAL=iTest1AL
    elif iTest2AL < iTest3AL and iTest2AL < iTest4AL:
        iLowestGradeAL=iTest2AL
    elif iTest3AL < iTest4AL:
        iLowestGradeAL=iTest3AL
    else:
        iLowestGradeAL=iTest4AL
elif sDropAL != "N":
    print('Enter Y or N to Drop the Lowest Grade.')
    raise SystemExit

fTestScoreAverageAL=(iTest1AL+iTest2AL+iTest3AL+iTest4AL-iLowestGradeAL)/fDivisorAL

print(f"{sNameAL}'s test average is: {fTestScoreAverageAL: .1f}")

if fTestScoreAverageAL >= 97.0:
    sLetterGradeAL='A+'
elif fTestScoreAverageAL >= 94.0:
    sLetterGradeAL='A'
elif fTestScoreAverageAL >= 90.0:
    sLetterGradeAL='A-'
elif fTestScoreAverageAL >= 87.0:
    sLetterGradeAL='B+'
elif fTestScoreAverageAL >= 84.0:
    sLetterGradeAL='B'
elif fTestScoreAverageAL >= 80.0:
    sLetterGradeAL='B-'
elif fTestScoreAverageAL >= 77.0:
    sLetterGradeAL='C+'
elif fTestScoreAverageAL >= 74.0:
    sLetterGradeAL='C'
elif fTestScoreAverageAL >= 70.0:
    sLetterGradeAL='C-'
elif fTestScoreAverageAL >= 67.0:
    sLetterGradeAL='D'
elif fTestScoreAverageAL >= 64.0:
    sLetterGradeAL='D'
elif fTestScoreAverageAL >= 60.0:
    sLetterGradeAL='D-'
else:
    sLetterGradeAL='F'

print(f'The letter grade for the test average is: {sLetterGradeAL}')