import re
import math

password = input("Enter  password")
score = 0
if len(password) >= 8:
    score += 1
if re.search(r'[A-Z]',password):
    score += 1
if re.search(r'[a-z]',password):
    score += 1
if re.search(r'\d',password):
    score += 1
if re.search(r'[!@#$%^&*]',password):
    score += 1


entropy = math.log2(95 ** len(password))
strength = ['Weak','Fair','Good','Strong','Very Strong']
print(f"strength : {strength[(score-1)]}")
print(f"entropy : {entropy:.1f}bits")
