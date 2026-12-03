from keymap import convert_text, needs_auto_fix

print("=== UA <-> EN Layout Fixer (Interactive CLI Demo) ===")
print("Type mistyped text (e.g. 'ghbdsn' or 'руддщ') and press Enter. Type 'exit' to quit.\n")

while True:
    user_input = input("Input: ")
    if user_input.lower() == "exit":
        break
    
    words = user_input.split(" ")
    fixed_words = [
        convert_text(w) if needs_auto_fix(w) else w 
        for w in words
    ]
    print("Fixed:", " ".join(fixed_words), "\n")