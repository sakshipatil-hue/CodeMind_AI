TASKS = {
    "P001": {
        "title": "Calculate the sum",
        "concept": "LOOP_BOUNDARY",
        "function_name": "calculate_sum",
        "description": "Write a function that returns the sum of every number in a list.",
        "starter": "def calculate_sum(nums):\n    total = 0\n    for i in range(len(nums) - 1):\n        total += nums[i]\n    return total\n",
        "tests": [([10, 20, 30], 60), ([5], 5), ([], 0)],
    },
    "P002": {
        "title": "Get the last element",
        "concept": "INDEXING_ERROR",
        "function_name": "get_last_element",
        "description": "Return the final item in a non-empty list.",
        "starter": "def get_last_element(nums):\n    return nums[len(nums)]\n",
        "tests": [([10, 20, 30], 30), ([7], 7)],
    },
    "P003": {
        "title": "Check even numbers",
        "concept": "CONDITIONAL_LOGIC",
        "function_name": "check_even",
        "description": "Return 'Even' when n is even and 'Odd' otherwise.",
        "starter": "def check_even(n):\n    if n % 2 == 1:\n        return 'Even'\n    return 'Odd'\n",
        "tests": [(4, "Even"), (7, "Odd"), (0, "Even")],
    },
    "P004": {
        "title": "Factorial",
        "concept": "RECURSION_BASE_CASE",
        "function_name": "factorial",
        "description": "Return n! for a non-negative integer. Remember that 0! = 1.",
        "starter": "def factorial(n):\n    if n == 1:\n        return 1\n    return n * factorial(n - 1)\n",
        "tests": [(0, 1), (1, 1), (4, 24)],
    },
}
TRANSFER_TASKS = {
    "LOOP_BOUNDARY": {
        "id": "T001", "function_name": "count_even_numbers",
        "description": "Transfer challenge: count how many even numbers are present in a list. This tests loop coverage in a different problem.",
        "starter": "def count_even_numbers(nums):\n    count = 0\n    # Write your loop here\n    return count\n",
        "tests": [([2, 4, 5, 7], 2), ([1, 3, 5], 0), ([], 0), ([8], 1)],
    },
    "INDEXING_ERROR": {
        "id": "T002", "function_name": "get_first_element",
        "description": "Transfer challenge: return the first item in a non-empty list.",
        "starter": "def get_first_element(nums):\n    # Return the first item\n    pass\n",
        "tests": [([9, 2], 9), ([5], 5)],
    },
}
