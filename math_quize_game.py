import random

score = 0
print("➕ Math Quiz Game")

for i in range(5):
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    print(f"{a} + {b} = ?")
    if int(input()) == a + b:
        print("✅ Correct")
        score += 1
    else:
        print("❌ Wrong")

print("🎯 Final Score:", score)
