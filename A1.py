word = input()
frequency_list = {}
max_frequency = 1
answer = []

for letter in word:
    if not letter in frequency_list:
        frequency_list.update({letter: 1})
    else:
        new_frequency = frequency_list[letter] + 1
        frequency_list.update({letter: new_frequency})
        max_frequency = max(max_frequency, new_frequency)

for letter, frequency in frequency_list.items():
    if frequency == max_frequency:
        answer.append(letter)

answer.sort()

print("".join(answer))