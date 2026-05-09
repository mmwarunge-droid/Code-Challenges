def count_positives_sum_negatives(arr):
    # Check if the array is empty or None
    if not arr:
        return []

    # Variable to count positive numbers
    positive_count = 0

    # Variable to store the sum of negative numbers
    negative_sum = 0

    # Loop through each number in the array
    for num in arr:

        # If the number is positive, increase the counter
        if num > 0:
            positive_count += 1

        # If the number is negative, add it to the sum
        elif num < 0:
            negative_sum += num

    # Return the results as a list
    return [positive_count, negative_sum]