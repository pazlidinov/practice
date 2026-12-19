# TASK K:

# Shunday function yozing, u string qabul qilsin va string ichidagi unli harflar sonini qaytarsin.
# MASALAN: countVowels("string") return 1;

# masalani yechimi:

def countVowels(mainString: str):
    return len([s for s in mainString if s in "euioa"])


print(countVowels("string"))


# TASK F:

# Yagona string argumentga ega findDoublers nomli function tuzing.
# Agar stringda bittadan ortiq bir xil harflar ishtirok etgan bo'lsa true
# yokida false natija qaytarsin.

# Masalan: findDoublers("hello") return true


# masalani yechimi:

# def findDoublers(main_string):
#     return bool([s for s in main_string if main_string.count(s) > 1])


# print(findDoublers("hello"))
