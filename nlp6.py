# NLP Lab Assignment 6
# Minimum Edit Distance using Dynamic Programming
# Insertion cost = 1
# Deletion cost = 1
# Substitution cost = 2

def find_edit_distance(word1, word2):
    rows = len(word1)
    cols = len(word2)

    # Creating the DP table
    dp = [[0 for _ in range(cols + 1)] for _ in range(rows + 1)]

    # If the first word is empty, we need insertions
    for j in range(cols + 1):
        dp[0][j] = j

    # If the second word is empty, we need deletions
    for i in range(rows + 1):
        dp[i][0] = i

    # Fill the rest of the table
    for i in range(1, rows + 1):
        for j in range(1, cols + 1):

            # No cost if the characters are the same
            if word1[i - 1] == word2[j - 1]:
                sub_cost = 0
            else:
                sub_cost = 2

            # Calculate the cost for all three possible operations
            delete = dp[i - 1][j] + 1
            insert = dp[i][j - 1] + 1
            substitute = dp[i - 1][j - 1] + sub_cost

            # Choose the operation with the minimum cost
            dp[i][j] = min(delete, insert, substitute)

    return dp


def print_dp_table(word1, word2, dp):
    print("\nDP Table:\n")

    # Print the column heading
    print("     ", end="")
    print("  ε", end="")

    for ch in word2:
        print(f"{ch:4}", end="")
    print()

    print("     " + "-" * (4 * (len(word2) + 1)))

    # Print each row of the table
    for i in range(len(word1) + 1):

        if i == 0:
            ch = "ε"
        else:
            ch = word1[i - 1]

        print(f"{ch:>3} |", end="")

        for j in range(len(word2) + 1):
            print(f"{dp[i][j]:4}", end="")

        print()


# Taking input from the user
word1 = input("Enter first word: ")
word2 = input("Enter second word: ")

# Find the minimum edit distance
dp = find_edit_distance(word1, word2)

# The last cell contains the final MED
med = dp[len(word1)][len(word2)]

print("\nMinimum Edit Distance (MED):", med)

# Display the complete DP table
print_dp_table(word1, word2, dp)