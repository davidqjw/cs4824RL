
import random

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counter = [0] * 26
        i = j = maxCnt = 0
        while i < len(s):
            counter[ord(s[i]) - ord('A')] += 1
            maxCnt = max(maxCnt, counter[ord(s[i]) - ord('A')])
            if i - j + 1 > maxCnt + k:
                counter[ord(s[j]) - ord('A')] -= 1
                j += 1
            i += 1
        return i - j

def generate_test_case():
    solution = Solution()
    
    # Generate a random string
    s = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=random.randint(1, 11)))
    
    # Generate a random value for k
    k = random.randint(0, len(s))
    
    # Calculate the expected result using the provided Solution class
    expected_result = solution.characterReplacement(s, k)

    return s, k, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        s, k, expected_result = generate_test_case()
        solution = Solution()
        assert solution.characterReplacement(s, k) == expected_result
        print(f"assert solution.characterReplacement({s}, {k}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.characterReplacement({s}, {k}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)
