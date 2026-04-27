import random

# deprecated awful string checker that doesn't account for frequency of characters in word
# def string_checker(wordle_word, user_guess):
#     correct_letters = ["", "", "", "", ""]
#     s1 = ""
#     s2 = ""
#     for i in range(5):
#         if wordle_word[i] == user_guess[i]:
#             s1 = s1 + "_"
#             s2 = s2 + "_"
#             correct_letters[i] = "G"
#             continue
#         s1 = s1 + wordle_word[i]
#         s2 = s2 + user_guess[i]
#     for i in range(5):
#         for j in range(5):
#             if s1[i] == s2[j] and s1[i] != "_":
#                 correct_letters[j] = "Y"
#     print(correct_letters)

# open file and generate a number between 0 and the amount of lines
# generated number serves as our index for our wordle word in the input list of words
with open("wordle_ord.txt") as f:
    words = f.readlines()
# print(len(words))
# print(words[2315])
# test = [1, 2, 3]
word_index = random.randrange(1, len(words))
# print(words[1])
# print(words[-1])
# print(word_index)

# Strip the newline character from the string to allow comparison with user input
word = words[word_index]
# print(word)
cleaned_word = word.replace("\n", "")

# Keep track of current attempt and maximum attempts when guessing the word
attempts = 1
max_attempts = 6
word_length = 5

color_list = ["gray"] * word_length
guessed_words = []

# Dictionary and list to help 
word_dict = {}
for c in cleaned_word:
    if c not in word_dict:
        word_dict[c] = 1
    else:
        word_dict[c] += 1

def decrement_item(word_dict, c):
    if c in word_dict:
        word_dict[c] -= 1
        if word_dict[c] == 0:
            word_dict.pop(c)
# print(cleaned_word)
# print(word_dict)
# print(color_list)
# logic loop wooo
while attempts <= max_attempts:
    colored_guess = [""] * word_length
    local_dict = word_dict.copy()
    local_colors = color_list.copy()
    print(f"Previous guesses: {guessed_words}")
    print(f"This is attempt: {attempts} of {max_attempts}")
    user_guess = input("Enter a guess: ").lower()
    if user_guess == "q":
        break
    if len(user_guess) != word_length:
        print(f"Guess must be of length {word_length}")
        continue
    if user_guess in guessed_words:
        print("Guess must be unique")
        continue
    if user_guess == cleaned_word:
        print(f"You got it in {attempts} attempt(s)!")
        break
    guessed_words.append(user_guess)
    for i in range(word_length):
        if cleaned_word[i] == user_guess[i]:
            decrement_item(local_dict, cleaned_word[i])
            local_colors[i] = "green"
            # colored_guess = colored_guess + f"\u001b[1m\u001b[42m\u001b[37m {user_guess[i].upper()} \u001b[0m "
            # colored_guess[i] = u"\u001b[1m\u001b[38;5;42m\u001b[48;5;37m " + user_guess[i].upper() #+ u" \u001b[0m"
            colored_guess[i] = f"\033[38;5;37m\033[48;5;10m {user_guess[i].upper()} \033[0;0m"
    
    for i in range(word_length):
        if local_colors[i] == "gray" and user_guess[i] in local_dict:
            decrement_item(local_dict, user_guess[i])
            local_colors[i] = "yellow"
            # colored_guess = colored_guess + f"\u001b[1m\u001b[43m \u001b[37m {user_guess[i].upper()} \u001b[0m "
            # colored_guess[i] = u"\u001b[1m\u001b[38;5;43m\u001b[48;5;37m " + user_guess[i].upper() #+ u" \u001b[0m"
            colored_guess[i] = f"\033[38;5;37m\033[48;5;11m {user_guess[i].upper()} \033[0;0m"
        if local_colors[i] == "gray" and user_guess[i] not in local_dict:
            # colored_guess = colored_guess + f"\u001b[1m\u001b[100m \u001b[37m {user_guess[i].upper()} \u001b[0m "
            # colored_guess[i] = u"\u001b[1m\u001b[38;5;100m\u001b[48;5;37m " + user_guess[i].upper() #+ u" \u001b[0m"
            colored_guess[i] = f"\033[38;5;37m\033[48;5;8m {user_guess[i].upper()} \033[0;0m"

    # print(colored_guess)
    for ele in colored_guess:
        print(ele, end=" ")
    print("")
    # print(local_dict)
    attempts = attempts + 1