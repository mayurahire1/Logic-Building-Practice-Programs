s1 = "cat"
s2 = "act"

if len(s1) != len(s2):
    print("not armstrong")
else:
    s1 = s1.lower()
    s2 = s2.lower()

    if sorted(s1) == sorted(s2):
        print("anagram")
    else:
        print("Not a anagram")