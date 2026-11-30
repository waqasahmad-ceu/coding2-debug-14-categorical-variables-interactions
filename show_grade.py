"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "ca7b7e2325aac643ef80f6abc3eb40f4"
GRADE_HASH = "bffa431dab72655a39fb7901efda1f46a70eefd692d1473fd6392a9c769e40a5"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
