#Name: Anthony M. Lopardo
#Assignment: Temp Converter
#Reflection: Using temperature formulas, I liked how this exercise made conditional statement creation feel more natural due to its similarities to the previous assignment (Compound Interest). More importantly, I appreciate the exercise's emphasis on how syntax and format may affect runtime results (code ran without errors or exceptions in the program). Exploring different Python conditionals in this exercise cleared my confusion regarding how elif/else statements are placed in nested decision structures, specifically how conditional relationships are determined through indentation.
#Organizing conditional statements was my main struggle throughout this exercise. When I attempted to implement an if/else model in the main source code the language interpreter didn't have a nested decision structure because of unaligned if clauses, thereby arbitrarily triggering else statements. As a solution, I indented each block of statements to its respective if/else clause, ensuring consistent statement execution. I wrote two if clauses, which would confirm the inputted temperature type. Derived from the grade analyzer exercise, I used the "raise SystemExit" statement to end the program if an unspecified temperature type were to be used. 
#If/else and if/elif/else manage the flow of statement execution based on defined conditions. If/elif clauses compare two values using operators to process instructions. Unmet conditions would trigger an alternative path of execution. Using if/else in this exercise, the statement functions as a dual alternative decision structure and has two paths of execution conditionally (true/false). Although this behavior exists in if/elif/else, the decision control structure expands by using elif --a conditional directly associated with an if-statement determining conditions through Boolean expressions.
#With Fahrenheit-Celsius conversions, I became comfortable implementing conditionals in computations, learning how if/elif/else clauses interact relatively.
#I learned how Python single and dual alternative decision nature affect sequence structure. Both elif and if conditionals are similar and control flow structure with operators in Boolean expressions. While else share this behavior, it is a fallback when if/elif conditions aren't met.
#I learned how to apply input validation through conditional statements. Using logical operators not only allowed code concision and efficiency, but enforced rules on user input interaction--particularly 'or', 'and' operators in if/elif.
print("Anthony Lopardo's Temp Converter:")

fTempAL=float(input('Enter a temperature: '))
sTypeAL=str(input("Is the temp F for Fahrenheit or C for Celsius? "))

if not(sTypeAL == "F" or sTypeAL=="f" or sTypeAL=="C" or sTypeAL=="c"):
    print("Enter a F or C")
    raise SystemExit

if (sTypeAL == "F" or sTypeAL == "f"):
    fCelsiusAL=(5.0/9) * (fTempAL-32)
    if fTempAL > 212:
        print("Temp can not be 212")
    else:
        print(f"The Celsius equivalent is: {fCelsiusAL:.1f}")

if (sTypeAL == "C" or sTypeAL == "c"):
    fFahrenheitAL=(9.0/5.0) * fTempAL + 32
    if fTempAL > 100:
        print("Temp can not be 100")
    else:
        print(f"The Fahrenheit equivalent is: {fFahrenheitAL:.1f}")