# professor .py
"""
In a file called professor.py, implement a program that:

Prompts the user for a level, 𝑛. If the user does not input 
1, 2, or 3, the program should prompt again.
Randomly generates ten (10) math problems formatted as 
X + Y = , wherein each of X and Y is a non-negative integer 
with 𝑛 digits. No need to support operations other than 
addition (+).
Note: The order in which you generate x and y matters. 
Your program should generate random numbers in x, y pairs 
to simulate generating one math question at a time 
(e.g., x0 with y0, x1 with y1, and so on).

Prompts the user to solve each of those problems. If an 
answer is not correct (or not even a number), the program 
should output EEE and prompt the user again, allowing the 
user up to three tries in total for that problem. If the user 
has still not answered correctly after three tries, the 
program should output the correct answer.
The program should ultimately output the user’s score: the 
number of correct answers out of 10.
"""
