from collections import Counter
import heapq

# Step 1: Build Huffman Tree
def build_huffman_tree(text):
    freq = Counter(text)  # Count frequency of each character
    heap = [[freq, [char, ""]] for char, freq in freq.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        low1 = heapq.heappop(heap)
        low2 = heapq.heappop(heap)
        for pair in low1[1:]:
            pair[1] = "0" + pair[1]
        for pair in low2[1:]:
            pair[1] = "1" + pair[1]
        heapq.heappush(heap, [low1[0] + low2[0]] + low1[1:] + low2[1:])
    
    return sorted(heapq.heappop(heap)[1:], key=lambda p: (len(p[1]), p))

# Step 2: Main Program
text = input("Enter string to encode: ")
huffman_codes = build_huffman_tree(text)

print("\nCharacter | Huffman Code")
for char, code in huffman_codes:
    print(f"   {char!r}     |   {code}")

# Step 3: Encode the text
encoded = "".join(dict(huffman_codes)[ch] for ch in text)
print("\nEncoded Message:", encoded)
print("Total bits required:", len(encoded))
print("Number of '1' bits:", encoded.count('1'))
