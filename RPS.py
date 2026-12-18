
import random

def player(prev_play, opponent_history=[]):
    if prev_play == "":
        opponent_history.clear()
    else:
        opponent_history.append(prev_play)

    choices = ["R", "P", "S"]
    counter = {"R": "P", "P": "S", "S": "R"}

    guess = random.choice(choices)

    # Look for repeated patterns in opponent's moves
    for length in range(min(5, len(opponent_history)), 0, -1):
        pattern = opponent_history[-length:]
        counts = {"R": 0, "P": 0, "S": 0}

        for i in range(len(opponent_history) - length):
            if opponent_history[i:i + length] == pattern:
                next_index = i + length
                if next_index < len(opponent_history):
                    counts[opponent_history[next_index]] += 1

        prediction = max(counts, key=counts.get)

        if counts[prediction] > 0:
            guess = counter[prediction]
            break

    return guess
