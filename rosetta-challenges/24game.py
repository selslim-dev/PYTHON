from itertools import permutations, product

def solve24(digits):
    nums = [int(d) for d in digits]
    operators = ["+", "-", "*", "/"]


    for p in permutations(nums):
        for ops in product(operators, repeat = 3):
            a, b, c, d = p
            op1, op2, op3 = ops

            expressions = [
                f"(({a}{op1}{b}){op2}{c}){op3}{d}",
                f"({a}{op1}({b}{op2}{c})){op3}{d}",
                f"{a}{op1}(({b}{op2}{c}){op3}{d})",
                f"{a}{op1}({b}{op2}({c}{op3}{d}))",
                f"({a}{op1}{b}){op2}({c}{op3}{d})"
            ]

            for expression in expressions:
                try:
                    if abs(eval(expression) - 24) < 1e-9:
                        return expression
                except ZeroDivisionError:
                    continue

    return "no solution exists"

userInput = input("Please enter an integer (4numbers):")
str(userInput)
print(solve24(userInput))