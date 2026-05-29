import json

def extract_product(text):
    """
    Simulates prompt engineering extraction logic
    (later can be replaced with LLM API)
    """

    text = text.lower()

    product = ""
    size = None
    price = None

    words = text.split()

    # Simple heuristic extraction
    for i, word in enumerate(words):

        # price extraction
        if "$" in word:
            price = word.replace("$", "")

        # size extraction
        if word.isdigit():
            size = int(word)

    # product = everything except numbers and $
    product_words = [w for w in words if not w.replace("$", "").isdigit()]
    product = " ".join(product_words)

    result = {
        "product": product.strip(),
        "size": size,
        "price": price
    }

    return result


def main():
    print("\n🧠 JSON PRODUCT EXTRACTOR TOOL")
    print("-" * 40)

    while True:
        text = input("\nEnter product text (or 'exit'): ")

        if text.lower() == "exit":
            break

        result = extract_product(text)

        print("\n📦 Extracted JSON:")
        print(json.dumps(result, indent=4))


if __name__ == "__main__":
    main()