import torch
import torch.nn as nn
from model import Encoder, Decoder, Seq2Seq

# Training data: Customer questions and product answers
data = [
    ("fitness tracking", "smart watch"),
    ("listen to music", "headphones"),
    ("need a laptop", "laptop"),
    ("mobile phone", "smartphone"),
    ("gaming keyboard", "keyboard"),
    ("track my activities", "smart watch"),
    ("wireless audio", "headphones"),
    ("computer for work", "laptop")
]

# Create vocabulary
special_tokens = ["<PAD>", "<SOS>", "<EOS>", "<UNK>"]

words = set()

for question, answer in data:
    words.update(question.split())
    words.update(answer.split())

vocab = {word: index for index, word in enumerate(special_tokens)}

for word in sorted(words):
    vocab[word] = len(vocab)

# Convert text into numbers
def encode(text):
    tokens = [vocab.get(word, vocab["<UNK>"]) for word in text.split()]
    return tokens

# Prepare training sequences
source_sequences = []
target_sequences = []

for question, answer in data:
    source_sequences.append(encode(question) + [vocab["<EOS>"]])

    target_sequences.append(
        [vocab["<SOS>"]] + encode(answer) + [vocab["<EOS>"]]
    )

# Padding
def pad_sequences(sequences):
    max_length = max(len(sequence) for sequence in sequences)

    padded = []

    for sequence in sequences:
        sequence = sequence + [vocab["<PAD>"]] * (
            max_length - len(sequence)
        )
        padded.append(sequence)

    return torch.tensor(padded, dtype=torch.long)

source = pad_sequences(source_sequences)
target = pad_sequences(target_sequences)

# Create Seq2Seq model
vocab_size = len(vocab)

encoder = Encoder(vocab_size, 64, 128)
decoder = Decoder(vocab_size, 64, 128)

model = Seq2Seq(encoder, decoder)

# Training setup
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

criterion = nn.CrossEntropyLoss(
    ignore_index=vocab["<PAD>"]
)

# Train the model
epochs = 500

for epoch in range(epochs):

    model.train()

    optimizer.zero_grad()

    output = model(source, target)

    loss = criterion(
        output.reshape(-1, vocab_size),
        target[:, 1:].reshape(-1)
    )

    loss.backward()

    optimizer.step()

    if (epoch + 1) % 100 == 0:
        print(f"Epoch {epoch + 1}, Loss: {loss.item():.4f}")

# Save trained model
torch.save({
    "model_state": model.state_dict(),
    "vocab": vocab
}, "seq2seq_model.pth")

print("\nSeq2Seq model training completed!")