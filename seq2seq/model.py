import torch
import torch.nn as nn


# Encoder
class Encoder(nn.Module):

    def __init__(self, input_size, embedding_size, hidden_size):

        super().__init__()

        self.embedding = nn.Embedding(input_size, embedding_size)

        self.lstm = nn.LSTM(
            embedding_size,
            hidden_size,
            batch_first=True
        )

    def forward(self, input_sequence):

        embedded = self.embedding(input_sequence)

        output, (hidden, cell) = self.lstm(embedded)

        return hidden, cell


# Decoder
class Decoder(nn.Module):

    def __init__(self, output_size, embedding_size, hidden_size):

        super().__init__()

        self.embedding = nn.Embedding(output_size, embedding_size)

        self.lstm = nn.LSTM(
            embedding_size,
            hidden_size,
            batch_first=True
        )

        self.fc = nn.Linear(hidden_size, output_size)

    def forward(self, input_token, hidden, cell):

        input_token = input_token.unsqueeze(1)

        embedded = self.embedding(input_token)

        output, (hidden, cell) = self.lstm(
            embedded,
            (hidden, cell)
        )

        prediction = self.fc(output.squeeze(1))

        return prediction, hidden, cell


# Complete Seq2Seq Model
class Seq2Seq(nn.Module):

    def __init__(self, encoder, decoder):

        super().__init__()

        self.encoder = encoder
        self.decoder = decoder

    def forward(self, source, target):

        hidden, cell = self.encoder(source)

        outputs = []

        input_token = target[:, 0]

        for step in range(1, target.shape[1]):

            prediction, hidden, cell = self.decoder(
                input_token,
                hidden,
                cell
            )

            outputs.append(prediction)

            input_token = target[:, step]

        return torch.stack(outputs, dim=1)