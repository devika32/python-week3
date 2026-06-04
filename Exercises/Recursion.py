#Write a recursive function called power that calculates a^b (a to the power b)
#power(2, 3) → 8  (2×2×2)
#power(3, 4) → 81 (3×3×3×3)

def power(a,b):
    if(b==0):
        return 1
    return a*power(a,b-1)
print(power(3,4))
