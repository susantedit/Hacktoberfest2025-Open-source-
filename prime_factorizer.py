def get_prime_factors(number):
    """
    Finds and returns a list of the prime factors of a positive integer.

    The factorization stops when the number is reduced to 1.

    Args:
        number (int): The positive integer to factorize.

    Returns:
        list: A list of the prime factors. Returns an error string for invalid input.
    """
    if not isinstance(number, int) or number <= 0:
        return "Error: Input must be a positive integer."
    
    if number == 1:
        return []

    factors = []
    
    # 1. Handle factor 2
    # Continuously divide by 2 until it's no longer divisible
    while number % 2 == 0:
        factors.append(2)
        number //= 2  # Use integer division

    # 2. Handle odd factors (starting from 3)
    # Since we removed all factors of 2, we only need to check odd numbers (i = i + 2)
    # We only need to check up to the square root of the remaining number
    i = 3
    while i * i <= number:
        while number % i == 0:
            factors.append(i)
            number //= i
        i += 2

    # 3. Handle the remaining factor
    # If the remaining number is greater than 2, it must be a prime factor itself
    if number > 2:
        factors.append(number)
        
    return factors

# --- Example Usage ---

if __name__ == "__main__":
    
    # Example 1: Simple prime (17)
    print(f"Factors of 17: {get_prime_factors(17)}")
    
    # Example 2: Number with multiple factors (100)
    # Expected: [2, 2, 5, 5]
    print(f"Factors of 100: {get_prime_factors(100)}")

    # Example 3: Large number (999)
    # Expected: [3, 3, 3, 37]
    print(f"Factors of 999: {get_prime_factors(999)}")
    
    # Example 4: Invalid input
    print(f"Factors of -5: {get_prime_factors(-5)}")
    print(f"Factors of 1: {get_prime_factors(1)}")
