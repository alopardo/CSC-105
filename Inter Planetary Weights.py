#Name: Anthony M. Lopardo
#Assignment: Planetary Weights
#Reflection: #I liked the assignment's active and compelling introduction to drawing Python programs in hypothetical real-world use. In the past, I've coded with JavaScript, C#, and HTML/CSS in a high school IT (Information Technology) program, it’s always a captivating experience exploring different coding languages, especially very ubiquitous languages like Python. As a cybersecurity major, I appreciated the assignment's STEM openness using inter planetary weight relationships. It is rewarding to see more instructors synthesize technical topics into a dynamic, welcoming, academic experience.
#Although I'm familiar with the assignment's objectives speaking to my high school coding experience, it was initially challenging organizing format parameters in the print statements--specifically moving 10 decimal places to the right and rounding precision to achieve output alignment). 
#One way I used Python formatting options was via f-strings. I've explored different f-string alignment specifiers (<, ^, >), defined a 10-position output length, and added/omitted space characters for each print statement to specifically align the output, thus making the output identical to the sample. F-string’s ability to establish possessive apostrophes and parameter format features helped facilitate output alignment and concision. Comparing my experience using format(), f-string’s ability to allow variable inclusion in strings made f-strings an effective choice for maintaining clean statements.
#1. I've learned how to employ Python format options in input statements (i.e. enforcing float value storage).
#2. I've learned how to apply format methods (f-strings and format()) in print statements (ex. rounding precision).
#3. I've learned how to appropriately apply named constant convention when declaring variables and for print/F-string statements.

MERCURY_SGF=0.38
VENUS_SGF=0.91
MOON_SGF=0.165
MARS_SGF=0.38
JUPITER_SGF=2.34
SATURN_SGF=0.93
URANUS_SGF=0.92
NEPTUNE_SGF=1.12
PLUTO_SGF=0.066

sNameAL=input("Enter your name: ")
fEarth_WeightAL=float(input("Enter your earth weight: "))

fMercury_WeightAL=fEarth_WeightAL*MERCURY_SGF
fVenus_WeightAL=fEarth_WeightAL*VENUS_SGF
fMoon_WeightAL=fEarth_WeightAL*MOON_SGF
fMars_WeightAL=fEarth_WeightAL*MARS_SGF
fJupiter_WeightAL=fEarth_WeightAL*JUPITER_SGF
fSaturn_WeightAL=fEarth_WeightAL*SATURN_SGF
fUranus_WeightAL=fEarth_WeightAL*URANUS_SGF
fNeptune_WeightAL=fEarth_WeightAL*NEPTUNE_SGF
fPluto_WeightAL=fEarth_WeightAL*PLUTO_SGF

print(f'{sNameAL}\'s weight on our Solar System\'s planets:')
print(f'{sNameAL}\'s weight on Mercury: {fMercury_WeightAL:10.2f}')
print(f'{sNameAL}\'s weight on Venus:   {fVenus_WeightAL:10.2f}')
print(f'{sNameAL}\'s weight on the Moon:   {fMoon_WeightAL:^10.2f}')
print(f'{sNameAL}\'s weight on Mars:    {fMars_WeightAL:>10.2f}')
print(f'{sNameAL}\'s weight on Jupiter: {fJupiter_WeightAL:10.2f}')
print(f'{sNameAL}\'s weight on Saturn:  {fSaturn_WeightAL:10.2f}')
print(f'{sNameAL}\'s weight on Uranus:  {fUranus_WeightAL:10.2f}')
print(f'{sNameAL}\'s weight on Neptune: {fNeptune_WeightAL:10.2f}')
print(f'{sNameAL}\'s weight on Pluto:   {fPluto_WeightAL:10.2f}')
