from main import extract_product

test_cases = [
    "Nike Air Max size 42 for $120",
    "Adidas hoodie XL for $60",
    "iPhone 15 Pro Max 256GB $1200",
    "Puma shoes size 9 $80"
]

for i, test in enumerate(test_cases):
    print(f"\nTest {i+1}")
    print("Input:", test)
    print("Output:", extract_product(test))