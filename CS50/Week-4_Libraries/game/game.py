import random

guess = False

while guess == False:
    try:
        level = int(input("Level: "))
        if level > 0:
            number = random.choice(list(range(1, level+1)))
            print(number)
        else:
            raise ValueError

        while True:
            try:
                guess = int(input("Guess: "))
                if guess <= 0:
                    raise ValueError
                elif guess < number:
                    print("Too small!")
                    raise ValueError
                elif guess > number:
                    print("Too large!")
                    raise ValueError
            except ValueError:
                continue
            except EOFError:
                print("\n")
                break
            else:
                guess = True
                print("Just right!")
                break
    except ValueError:
        continue
    except EOFError:
        print("\n")
        break



