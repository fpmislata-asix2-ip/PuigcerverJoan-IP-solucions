def parse_numbers(text):
    numbers = []
    for n in text.split():
        numbers.append(int(n))
    return numbers

def count_multiples(numbers, reference):
    count = 0
    for n in numbers:
        if n % reference == 0:
            count += 1
    return count

def find_multiples(numbers, reference):
    multiples = []
    for n in numbers:
        if n % reference == 0:
            multiples.append(n)
    return multiples

if __name__ == "__main__":
    text = input()
    reference = int(input())
    
    numbers = parse_numbers(text)

    multiples =  find_multiples(numbers, reference)
    print(multiples)
    print(f"Number of multiples: {len(multiples)}")