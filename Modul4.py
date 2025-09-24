# up 1
while True:
    text = input("Skriv någoting annars skriv q för att avsluta ")
    if text == "q":
        print("programet avslutas")
        break
    else:
        print("Du skrev",text)

# up 2
text=input("skriv någoting ")
for i in range(10):
    print(text)

# up 3
print("Nu skriver jag heltal mellan 1 och 10 ")
for i in range(1,10):
    print(i)

# up 4
y = int(input("skriv ett tal: "))
print("här är får du heltal mellan 1 och", y)
for i in range(1, y + 1):
    print(i)

# up 5
input("skriv någoting och så kommer jag ge dig lite multiplikation ")
for i in range(1,12):
    for x in range(1,12):
        print(i,"x",x,"=",i*x)
