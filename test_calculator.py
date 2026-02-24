from calculator import Calculator

def run_tests():
    calc = Calculator()
    
    test_cases = [
        ("3 + 4 * 2", 11),
        ("(3 + 4) * 2", 14),
        ("10 / 2 + 5", 10.0),
        ("[1, 2, 3] + [4, 5, 6]", [5, 7, 9]),
        ("[1, 2, 3] * 2", [2, 4, 6]),
        ("2 * [10, 20]", [20, 40]),
        ("[10, 20] - [5, 5]", [5, 15]),
        ("[1, 2] + [3, 4] * 2", [7, 10]), # Testing precedence ([3,4]*2 = [6,8], then [1,2]+[6,8]=[7,10])
    ]

    print("Running tests...")
    passed = 0
    for i, (expr, expected) in enumerate(test_cases):
        try:
            result = calc.evaluate(expr)
            if result == expected:
                print(f"Test {i+1} PASSED: {expr} = {result}")
                passed += 1
            else:
                print(f"Test {i+1} FAILED: {expr}. Expected {expected}, got {result}")
        except Exception as e:
            print(f"Test {i+1} ERROR: {expr}. {e}")

    print(f"\nSummary: {passed}/{len(test_cases)} tests passed.")

if __name__ == "__main__":
    run_tests()
