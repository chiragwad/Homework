from collections import Counter

training_text = """\
low lower lowest low lower lowest
new newer newest new newer newest
playing played player playing played player
"""

test_text = "the player is playing newer games"


# splits the text on spaces adn counts each word
def get_word_counts(text):
    return Counter(text.split())


# turns each word into a tuple of character: e.g 'low' becomes ('l','o','w')
def make_vocab(word_counts):
    vocab = {}
    for word, count in word_counts.items():
        vocab[tuple(word)] = count
    return vocab


# counts frequency of each pair of adjacent tokens
def get_pair_counts(vocab):
    pairs = Counter()
    for tokens, count in vocab.items():
        for i in range(len(tokens) - 1):
            pair = (tokens[i], tokens[i + 1])
            pairs[pair] += count
    return pairs


# fuses the most frequent pair into one symbol, add it to the vocabulary and record its frequency
def merge_pair(vocab, pair):
    first, second = pair
    merged = first + second
    new_vocab = {}

    for tokens, count in vocab.items():
        new_tokens = []
        i = 0

        while i < len(tokens):
            if (
                i < len(tokens) - 1
                and tokens[i] == first
                and tokens[i + 1] == second
            ):
                new_tokens.append(merged)
                i += 2
            else:
                new_tokens.append(tokens[i])
                i += 1

        new_vocab[tuple(new_tokens)] = count

    return new_vocab


def show_vocab(vocab):
    for tokens, count in vocab.items():
        print(" ".join(tokens), f"(word count: {count})")


# main loop
def train_bpe(text, num_merges=15):
    word_counts = get_word_counts(text)
    vocab = make_vocab(word_counts)

    initial_vocab = set()
    for word in word_counts:
        initial_vocab.update(word)

    print("\nInitial vocabulary:")
    print(sorted(initial_vocab))

    merges = []

    for step in range(num_merges):
        pair_counts = get_pair_counts(vocab)
        if not pair_counts:
            break

        # max() picks the first pair in case of a tie
        best_pair, freq = max(
            pair_counts.items(),
            key=lambda x: x[1],
        )

        vocab = merge_pair(vocab, best_pair)
        merges.append((best_pair, freq))

        merged = best_pair[0] + best_pair[1]
        print(f"\n--- Merge {step + 1} ---")
        print(f"Pair: {best_pair[0]} + {best_pair[1]}")
        print(f"Frequency: {freq}")
        print(f"New token: {merged}")
        print("Words split into current tokens, after merge:")
        show_vocab(vocab)

    final_vocab = set(initial_vocab)
    for pair, _ in merges:
        final_vocab.add(pair[0] + pair[1])

    return merges, final_vocab


# splits a word into characters, then replays the learned rules in the order they were learned
def tokenize_word(word, merges, num_merges):
    tokens = list(word)

    for i in range(num_merges):
        pair = merges[i][0]
        first, second = pair
        merged = first + second
        new_tokens = []
        j = 0

        while j < len(tokens):
            if (
                j < len(tokens) - 1
                and tokens[j] == first
                and tokens[j + 1] == second
            ):
                new_tokens.append(merged)
                j += 2
            else:
                new_tokens.append(tokens[j])
                j += 1

        tokens = new_tokens

    return tokens


# repeat for each sentence
def tokenize_sentence(sentence, merges, num_merges):
    result = {}
    all_tokens = []

    for word in sentence.split():
        tokens = tokenize_word(word, merges, num_merges)
        result[word] = tokens
        all_tokens.extend(tokens)

    return result, all_tokens


merges, final_vocab = train_bpe(training_text, 15)

print("\n" + "=" * 50)
print("Learned merge rules")
print("=" * 50)

for i, (pair, freq) in enumerate(merges, 1):
    print(
        f"{i}. {pair[0]} + {pair[1]} "
        f"-> {pair[0] + pair[1]} "
        f"(frequency: {freq})"
    )

print("\n" + "=" * 50)
print("Final vocabulary")
print("=" * 50)
print(sorted(final_vocab))
print("Vocabulary size:", len(final_vocab))

print("\n" + "=" * 50)
print("Test sentence")
print("=" * 50)
print(test_text)

for num_merges in [5, 10, 15]:
    word_tokens, all_tokens = tokenize_sentence(
        test_text,
        merges,
        num_merges,
    )

    print(f"\nUsing {num_merges} merges:")
    for word, tokens in word_tokens.items():
        print(f"{word} -> {tokens}")

    print("Total tokens:", len(all_tokens))
