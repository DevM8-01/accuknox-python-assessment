import requests
import matplotlib.pyplot as plt


try:
    getdata= requests.get("https://raw.githubusercontent.com/DevM8-01/accuknox-python-assessment/refs/heads/main/scores.json", timeout=15)
    getdata.raise_for_status()
    students = getdata.json()
except requests.RequestException as e:
    print(e)
    raise SystemExit(1)

if not students: raise SystemExit("No scores found")

names=[s["student"] for s in students]
scores = [s["score"] for s in students]
avg = sum(scores)/ len(scores)


plt.bar(names, scores)
plt.axhline(avg, linestyle="--", label=f"Average ({avg:.1f})")
print(f"Average Score: {avg:.2f}")
plt.title("Students' Test Scores")
plt.xlabel("Student")
plt.ylabel("Score")
plt.legend()
plt.tight_layout()
plt.savefig("student_scores.png")
plt.show()