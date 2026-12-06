
import random

# Test case generator
def generate_test_case():
    solution = Solution()

    # Generate binary tree nodes
    def generate_tree(nums):
        if not nums:
            return None
        nodes = [TreeNode(val) if val is not None else None for val in nums]
        for i, node in enumerate(nodes):
            left_idx = 2 * i + 1
            right_idx = 2 * i + 2
            if left_idx < len(nodes):
                node.left = nodes[left_idx]
            if right_idx < len(nodes):
                node.right = nodes[right_idx]
        return nodes[0]

    # Generate random values for p and q
    p_values = random.choices(range(-10, 11), k=random.randint(0, 5))
    q_values = random.choices(range(-10, 11), k=random.randint(0, 5))

    # Generate binary trees p and q
    p = generate_tree(p_values)
    q = generate_tree(q_values)

    # Calculate the expected result using the provided Solution class
    expected_result = solution.isSameTree(p, q)

    return p, q, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        p, q, expected_result = generate_test_case()
        solution = Solution()
        assert solution.isSameTree(p, q) == expected_result
        print(f"assert solution.isSameTree(p, q) == {expected_result}")
        test_case_generator_results.append(f"assert solution.isSameTree(p, q) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)
