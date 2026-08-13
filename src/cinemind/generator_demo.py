def count_to_five():
    print("Starting generator")

    yield 1
    print("After 1")

    yield 2
    print("After 2")

    yield 3
    print("After 3")

    yield 4
    print("After 4")

    yield 5


print("Generator created")

generator = count_to_five()

print(generator)

for number in generator:
    print(f"Received: {number}")
