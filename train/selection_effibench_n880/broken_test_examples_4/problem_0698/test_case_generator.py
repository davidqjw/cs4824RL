
import random

class Solution:
    def canPartitionKSubsets(self, nums, k):
        def dfs(i):
            if i == len(nums):
                return True
            for j in range(k):
                if j and cur[j] == cur[j - 1]:
                    continue
                cur[j] += nums[i]
                if cur[j] <= s and dfs(i + 1):
                    return True
                cur[j] -= nums[i]
            return False

        s, mod = divmod(sum(nums), k)
        if mod:
            return False
        cur = [0] * k
        nums.sort(reverse=True)
        return dfs(0)
    
def generate_test_case():
    solution = Solution()
    
    # Generate random numbers list
    nums = random.sample(range(1, 10001), random.randint(1, 16))
    
    # Generate a random k value
    k = random.randint(1, len(nums))

    # Calculate the expected result using the provided Solution class
    expected_result = solution.canPartitionKSubsets(nums, k)

    return nums, k, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        nums, k, expected_result = generate_test_case()
        solution = Solution()
        assert solution.canPartitionKSubsets(nums, k) == expected_result
        print(f"assert solution.canPartitionKSubsets({nums, k}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.canPartitionKSubsets({nums, k}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)
