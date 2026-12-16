# TASK F:

# Yagona string argumentga ega findDoublers nomli function tuzing. 
# Agar stringda bittadan ortiq bir xil harflar ishtirok etgan bo'lsa true 
# yokida false natija qaytarsin.

# Masalan: findDoublers("hello") return true


# masalani yechimi:

def findDoublers(main_string):
    return bool([s for s in main_string if main_string.count(s)>1])

print(findDoublers("hello"))