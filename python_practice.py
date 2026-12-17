"""Week 1 Python practice — for a complete beginner.

How to use:
1. Run it:  python3 python_practice.py
2. It will fail on Exercise 1. That's expected.
3. Fix one exercise at a time until all 10 pass.
4. Stuck >20 minutes on one exercise? Message Buddy with your code + the error.

No imports needed. Everything here is core Python you'll use daily in ML work:
variables, functions, conditionals, lists, loops, dicts, strings.
"""


# Exercise 1: return the sum of two numbers.
def add(a, b):
    return a + b


# Exercise 2: return True if n is even, otherwise False.
def is_even(n):
    return n % 2 == 0


# Exercise 3: return the largest number in a list (don't use max()).
def largest(numbers):
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num  


# Exercise 4: count how many times `target` appears in `items`.
def count_occurrences(items, target):
    titems = [n for n in items if n == target]    
    return len(titems)


# Exercise 5: return a new list with each number doubled.
def double_all(numbers):
    return [n * 2 for n in numbers]

# Exercise 6: return the average of a list of numbers.
def average(numbers):
    return sum(numbers)/len(numbers)

# Exercise 7: given a dict of name -> score, return the name with the highest score.
def top_scorer(scores):
    topscore = max(scores.values())
    for name, score in scores.items():
        if score == topscore:
            return name

# Exercise 8: count words in a sentence. "the cat sat" -> 3
def word_count(sentence):
    return len(sentence.split(" "))

# Exercise 9: return only the numbers greater than `threshold`.
def filter_above(numbers, threshold):
    return [n for n in numbers if n > threshold]

# Exercise 10: FizzBuzz for one number:
# divisible by 3 and 5 -> "FizzBuzz"; by 3 -> "Fizz"; by 5 -> "Buzz"; else the number as a string.
def fizzbuzz(n):
    strfzbz = ""    
    if n % 3 == 0:
        strfzbz += "Fizz"
    if n % 5 == 0:
        strfzbz += "Buzz"
    if strfzbz == "":
        return str(n)
    return strfzbz

# ---- Tests: do not edit below this line ----
def check(name, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}: {name} -> got {got!r}, expected {expected!r}")
    return got == expected


if __name__ == "__main__":
    results = [
        check("add", add(2, 3), 5),
        check("is_even", is_even(4), True),
        check("is_even odd", is_even(7), False),
        check("largest", largest([3, 9, 1, 7]), 9),
        check("count_occurrences", count_occurrences(["a", "b", "a"], "a"), 2),
        check("double_all", double_all([1, 2, 3]), [2, 4, 6]),
        check("average", average([10, 20, 30]), 20),
        check("top_scorer", top_scorer({"Anil": 88, "Priya": 95, "Sam": 70}), "Priya"),
        check("word_count", word_count("the cat sat"), 3),
        check("filter_above", filter_above([1, 5, 9, 3], 4), [5, 9]),
        check("fizzbuzz 15", fizzbuzz(15), "FizzBuzz"),
        check("fizzbuzz 9", fizzbuzz(9), "Fizz"),
        check("fizzbuzz 10", fizzbuzz(10), "Buzz"),
        check("fizzbuzz 7", fizzbuzz(7), "7"),
    ]
    print(f"\n{sum(results)}/{len(results)} checks passed.")
    if all(results):
        print("All done. Send Buddy a screenshot — that's Week 1 evidence #1.")
