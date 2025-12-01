with open("students.txt", "r") as f:
    data = f.readlines()

print("Eski datalar:")
for i in data:
    print(i.strip())


students = []

for i in data:
    name, ball = i.split(" - ")
    ball = int(ball)
    students.append([name, ball])

print("\n80 dan past olganlar:")
for name, ball in students:
    if ball < 80:
        print(name, ball)


for s in students:
    s[1] += 5


with open("students.txt", "w") as f:
    for name, ball in students:
        f.write(name + " - " + str(ball) + "\n")

print("\nYangi datalar yozildi!")
