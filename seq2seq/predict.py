import torch
from model import Encoder, Decoder, Seq2Seq

# Load trained model and vocabulary
checkpoint = torch.load("seq2seq_model.pth", weights_only=False)
vocab = checkpoint["vocab"]

# Create reverse vocabulary
reverse_vocab = {index: word for word, index in vocab.items()}

# Create model architecture
vocab_size = len(vocab)

encoder = Encoder(vocab_size, 64, 128)
decoder = Decoder(vocab_size, 64, 128)

model = Seq2Seq(encoder, decoder)
model.load_state_dict(checkpoint["model_state"])
model.eval()


# Convert question into numbers
def encode_question(question):
    tokens = [
        vocab.get(word, vocab["<UNK>"])
        for word in question.lower().split()
    ]

    tokens.append(vocab["<EOS>"])

    return torch.tensor([tokens], dtype=torch.long)


# Generate answer
def predict(question):

    input_sequence = encode_question(question)

    with torch.no_grad():

        hidden, cell = model.encoder(input_sequence)

        input_token = torch.tensor(
            [vocab["<SOS>"]],
            dtype=torch.long
        )

        answer = []

        for _ in range(10):

            output, hidden, cell = model.decoder(
                input_token,
                hidden,
                cell
            )

            predicted_token = output.argmax(1)

            word_id = predicted_token.item()

            if word_id == vocab["<EOS>"]:
                break

            if word_id not in [
                vocab["<PAD>"],
                vocab["<SOS>"]
            ]:
                answer.append(reverse_vocab[word_id])

            input_token = predicted_token

    return " ".join(answer)


# Test the model
while True:

    question = input("\nCustomer: ")

    if question.lower() == "exit":
        break

    response = predict(question)

    print("Seq2Seq Chatbot:", response)