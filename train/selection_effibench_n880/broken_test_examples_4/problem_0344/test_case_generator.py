
import random

class Solution:
    def reverseString(self, s):
        i, j = 0, len(s) - 1
        while i < j:
            s[i], s[j] = s[j], s[i]
            i, j = i + 1, j - 1

def generate_test_case():
    solution = Solution()
    
    # Generate random string
    s_length = random.randint(1, 10)
    s = [random.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(s_length)]
    
    # Calculate the expected result using the provided Solution class
    expected_result = list(s)
    solution.reverseString(expected_result)

    return s, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        s, expected_result = generate_test_case()
        solution = Solution()
        solution.reverseString(s)
        assert s == expected_result
        print(f'assert solution.reverseString({s}) == {expected_result}')
        test_case_generator_results.append(f'assert solution.reverseString({s}) == {expected_result}')
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)
