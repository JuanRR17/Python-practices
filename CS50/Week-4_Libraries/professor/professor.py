import random
import sys

def main():
    score = 0
    while True:
        try:
            level = get_level()
            for _ in range(10):
                x = generate_integer(level)
                y = generate_integer(level)
                tries = 3
                solution = x + y
                while tries > 0:
                    try:
                        user_answer = int(input(f"{x} + {y} = "))
                        if solution != user_answer:
                            raise ValueError
                        else:
                            score += 1
                            break
                    except ValueError:
                        print("EEE")
                        continue
                    finally:
                        tries -= 1
                        if tries == 0:
                            print(f"{x} + {y} = {solution}")
        except ValueError:
            continue
        else:
            print(f"Score: {score}")
            break

def get_level():
    while True:
        try:
            user_input = int(input("Level: "))
        except ValueError:
            continue
        except EOFError:
            print("\n")
            sys.exit()
        else:
            return user_input


def generate_integer(level):
    if level not in range(1,4):
        raise ValueError
    else:
        match level:
            case 1:
                return random.randrange(10)
            case 2:
                return random.randrange(10,100)
            case 3:
                return random.randrange(100,1000)

if __name__ == "__main__":
    main()
