def sum_even_odd(numbers):
    even_sum = 0
    odd_sum = 0
    for num in numbers:
        if num % 2 == 0:
            even_sum += num
        else:
            odd_sum += num
    return even_sum, odd_sum

# Example usage
my_list = [10, 21, 4, 45, 66, 93]
even, odd = sum_even_odd(my_list)
print("Sum of Even Numbers:", even)
print("Sum of Odd Numbers:", odd)
