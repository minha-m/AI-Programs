def replace(word,index,l):
    s=""
    for i in range(0,len(word)):
        if i == index:
            s=s+l
        else:
            s=s+ word[i]
    return s

def hangman(word):
    g=set()
    n=len(word)+2
    a="_"*len(word)
    c=1
    while True:
        flag=0
        l = input("Enter the letter to guess: ")
        for i in range(0,len(word)):
            if l  == word[i]:
                a=replace(a,i,l)
                flag=1
        
        if flag == 0:
            print("Incorrect")
            print("Remainining chances:",(n-c))
            c=c+1
        print(a)
        if a.count('_')==0:
            print("Won")
            break
        if c==n:
            print("Lost")
            print("word:",word)
            break
hangman("greed")