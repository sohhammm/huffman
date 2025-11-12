import heapq
# tc=o(n) sc=o(k)

# Node class for Huffman Tree
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # Comparison function for priority queue
    def __lt__(self, other):
        return self.freq < other.freq


# Function to build Huffman Tree
def build_huffman_tree(char_freq):
    heap = [Node(ch, freq) for ch, freq in char_freq.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        # Pick two smallest nodes (greedy choice)
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        # Merge them into a new node
        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    return heap[0]


# Function to generate Huffman codes
def generate_codes(root, current_code="", codes={}):
    if root is None:
        return

    if root.char is not None:
        codes[root.char] = current_code

    generate_codes(root.left, current_code + "0", codes)
    generate_codes(root.right, current_code + "1", codes)
    return codes


# Main program
text = input("Enter text to encode: ")

# Step 1: Calculate frequency of each character
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1

# Step 2: Build Huffman Tree using greedy approach
root = build_huffman_tree(freq)

# Step 3: Generate Huffman Codes
codes = generate_codes(root)

# Step 4: Encode the text
encoded_text = "".join(codes[ch] for ch in text)

# Step 5: Display results
print("\nCharacter | Frequency | Huffman Code")
print("------------------------------------")
for ch in freq:
    print(f"    {ch!r}     |     {freq[ch]}      |    {codes[ch]}")

print("\nEncoded Text:", encoded_text)


# Perfect 👍 — this is a **Huffman Encoding** program, one of the most important algorithms for **data compression** (used in ZIP files, JPEGs, MP3s, etc.).

# Let’s break it down **step by step**, in a **simple and deep** way 👇

# ---

# ## 🧠 What is Huffman Encoding?

# It’s a **lossless compression algorithm** —
# it reduces the number of bits used to represent characters based on their **frequency** (how often each character appears).

# 👉 **Idea:**

# * Frequent characters → **shorter binary codes**
# * Rare characters → **longer binary codes**

# Example:
# If your text is `aaabbc`,

# * `a` appears 3 times → short code (like `0`)
# * `b` appears 2 times → medium code (like `10`)
# * `c` appears 1 time → long code (like `11`)

# ---

# ## ⚙️ Step-by-Step Code Explanation

# ---

# ### 1️⃣ Import Library

# ```python
# import heapq
# ```

# * `heapq` is a **priority queue** (min-heap) library in Python.
# * It always gives you the **smallest** element first — perfect for Huffman’s greedy approach.

# ---

# ### 2️⃣ Define the `Node` class

# ```python
# class Node:
#     def __init__(self, char, freq):
#         self.char = char
#         self.freq = freq
#         self.left = None
#         self.right = None
# ```

# * This represents a **node** in the Huffman Tree.
# * `char` → stores the character (like 'a')
# * `freq` → how often that character appears
# * `left` and `right` → children nodes (used to form the binary tree)

# ---

# ### 3️⃣ Comparison for Heap

# ```python
# def __lt__(self, other):
#     return self.freq < other.freq
# ```

# * This allows Python to compare two nodes by their frequency.
# * So the heap knows which node is “smaller” (less frequent).

# ---

# ### 4️⃣ Build Huffman Tree

# ```python
# def build_huffman_tree(char_freq):
#     heap = [Node(ch, freq) for ch, freq in char_freq.items()]
#     heapq.heapify(heap)
# ```

# * Converts frequency dictionary into a **list of Node objects**,
#   then converts it into a **min-heap**.
# * So the character with the smallest frequency always stays on top.

# ---

# #### Main Loop — Combine Two Smallest Nodes

# ```python
# while len(heap) > 1:
#     left = heapq.heappop(heap)     # smallest frequency
#     right = heapq.heappop(heap)    # second smallest

#     merged = Node(None, left.freq + right.freq)
#     merged.left = left
#     merged.right = right

#     heapq.heappush(heap, merged)
# ```

# 👉 Here’s what happens:

# * Pick **two smallest nodes** → greedy choice
# * Create a **new parent node** with frequency = sum of both
# * Assign those two as **children**
# * Push the new parent node back into the heap
# * Continue until only **one root node** remains

# That final node = **Huffman Tree root**

# ---

# ### 5️⃣ Generate Huffman Codes

# ```python
# def generate_codes(root, current_code="", codes={}):
#     if root is None:
#         return

#     if root.char is not None:
#         codes[root.char] = current_code
# ```

# * This function recursively walks through the Huffman Tree.
# * If the node has a **character**, assign the `current_code` to it.

# ---

# #### Go Left and Right

# ```python
# generate_codes(root.left, current_code + "0", codes)
# generate_codes(root.right, current_code + "1", codes)
# ```

# * Going **left** → add `"0"`
# * Going **right** → add `"1"`
# * Builds unique binary code for each character.

# ---

# ### 6️⃣ Get User Input

# ```python
# text = input("Enter text to encode: ")
# ```

# You enter a text, e.g. `"banana"`.

# ---

# ### 7️⃣ Count Frequency

# ```python
# freq = {}
# for ch in text:
#     freq[ch] = freq.get(ch, 0) + 1
# ```

# Creates dictionary:

# ```
# {'b':1, 'a':3, 'n':2}
# ```

# ---

# ### 8️⃣ Build Huffman Tree

# ```python
# root = build_huffman_tree(freq)
# ```

# Creates the binary tree based on frequencies.

# ---

# ### 9️⃣ Generate Huffman Codes

# ```python
# codes = generate_codes(root)
# ```

# Example result:

# ```
# {'b': '10', 'a': '0', 'n': '11'}
# ```

# ---

# ### 🔟 Encode the Text

# ```python
# encoded_text = "".join(codes[ch] for ch in text)
# ```

# Converts `"banana"` → `0 11 0 11 0 10` → `"011011010"`.

# ---

# ### 11️⃣ Display Results

# ```python
# for ch in freq:
#     print(f"    {ch!r}     |     {freq[ch]}      |    {codes[ch]}")
# print("\nEncoded Text:", encoded_text)
# ```

# Example output:

# ```
# Character | Frequency | Huffman Code
# ------------------------------------
#  'b'       |     1      |    10
#  'a'       |     3      |    0
#  'n'       |     2      |    11

# Encoded Text: 011011010
# ```

# ---

# ## 🧩 Summary of How It Works

# | Step | Process         | Purpose                                                       |
# | ---- | --------------- | ------------------------------------------------------------- |
# | 1    | Count frequency | Know which chars appear often                                 |
# | 2    | Use min-heap    | Always combine smallest frequencies first                     |
# | 3    | Build tree      | Create binary structure where common chars are closer to root |
# | 4    | Traverse tree   | Assign binary codes (0 = left, 1 = right)                     |
# | 5    | Encode text     | Replace each char with its binary code                        |

# ---

# ## ⚡ Example Visualization

# ```
# Characters: a(3), b(1), n(2)

#         (*,6)
#        /     \
#    a(3)      (*,3)
#             /     \
#          b(1)     n(2)
# ```

# Codes:

# ```
# a = 0
# b = 10
# n = 11
# ```

# Encoded text for `"banana"`:

# ```
# a b a n a n a
# 0 10 0 11 0 11 0 → 0100110110
# ```

# ---

# ## 💡 Why Huffman is Efficient

# * Frequent characters get **shorter codes** → less total bits
# * Variable-length encoding, but **uniquely decodable** (prefix-free)

# ---

# Would you like me to show **how decoding (reverse process)** works for this same program next?
