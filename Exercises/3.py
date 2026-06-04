#Write a function called introduce
#that takes any number of hobbies
#and prints them like:
#"My hobbies are: reading, coding, singing"


def introduce(*args):
    hobbies = ", ".join(args)
    print(f"My hobbies are: {hobbies}")
introduce("reading", "coding", "singing")

