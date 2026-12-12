**Task**  
Write a function that takes an integer and  returns its equivalent value in Roman numerals.  

Roman numerals are listed below

Symbol 	Value  
I 	    1  
V 	    5  
X 	    10  
L 	    50  
C 	    100  
D 	    500  
M 	    1000  


Roman numerals are written from largest to smallest, from left to right.
Rules for Writing Roman Numerals:
1. Addition
    Addition is used when a symbol is followed by one of equal or smaller value. For example, 27 is written as XXVII (10 + 10 + 5 + 1 + 1 = 27).
2. Substruction
    Subtraction is used when a smaller symbol appears before a larger one, to represent 4 or 9 in any place value. For example, 19 is written as XIX (10 + (10 - 1)).
3. No more than 3 symbols
    No symbol may be repeated more than three times in a row. Subtraction is used when you would otherwise need to write a symbol more than three times in a row. So the largest number you can write is 3999.

Example: 
    Given 1464
    Return "MCDLXIV" 
    (1000 + (500 - 100) + 50 + 10 + (5 - 1)).
       M         CD        L    X      IV
