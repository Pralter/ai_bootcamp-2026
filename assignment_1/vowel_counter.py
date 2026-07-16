word =input ("please enter a word").strip().lower()
count = 0
for letter in word:
  
  if letter in "aeiou":
    count = count +1

print (f"there are {count} vowles in the word {word}")
