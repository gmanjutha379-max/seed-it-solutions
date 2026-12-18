"""
Problem: Q0.35 - Check Divisibility by 3
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

n=int(input())
remainder=n%3
if remainder==0:
  print("The number is divisible by 3")
else:
  print(f"The number is not divisible by 3 and gives a remainder {remainder}")
