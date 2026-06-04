#Write a function called profile that takes **kwargs and prints:
#"Name: Devuty"
#"City: Alappuzha"
#"Hobby: coding"
#Call it with your own details!

def profile(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}:{value}")
profile(name="Devika",City="Pathanamthitta",Hobby="Coding")
