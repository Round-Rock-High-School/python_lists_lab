import random
import string

def get_random_int():
    """Generates a random integer between 1 and 100."""
    return random.randint(1, 100)

def get_random_float():
    """Generates a random float between 0.0 and 1.0."""
    return random.random()

def get_random_string():
    """Generates a random string of 5 lowercase letters."""
    return ''.join(random.choices(string.ascii_lowercase, k=5))

def get_random_bool():
    """Generates a random boolean value (True or False)."""
    return random.choice([True, False])

def generate_random_list(size):
    """
    Generates a list of a specified size containing random values 
    of different data types.
    """
    # A list of generator functions to choose from randomly
    type_generators = [get_random_int, get_random_float, get_random_string, get_random_bool]
    
    # Use list comprehension to create the random list
    random_list = [random.choice(type_generators)() for _ in range(size)]
    
    return random_list

# Example usage:
list_size = 10
my_random_list = generate_random_list(list_size)
print(f"Random list of size {list_size}:")
print(my_random_list)
