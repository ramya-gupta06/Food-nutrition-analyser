import tkinter as tk
from tkinter import messagebox
from food_dataset import food_data   # <-- importing dataset

# Ideal daily values
ideal = {
    "calories": 2000,
    "protein": 50,
    "carbs": 300,
    "fat": 70
}

def analyze_diet():
    try:
        user_input = entry_food.get().lower()
        foods = [f.strip() for f in user_input.split(",")]

        total = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0}
        unknown = []

        for food in foods:
            food = food.rstrip("s")  # handle plurals 

            if food in food_data:
                for key in total:
                    total[key] += food_data[food][key]
            else:
                unknown.append(food)

        # ---------------- SCORE ---------------- #
        score = 0
        feedback = []

        for key in ideal:
            ratio = total[key] / ideal[key]

            if 0.8 <= ratio <= 1.2:
                score += 25
            elif 0.5 <= ratio < 0.8 or 1.2 < ratio <= 1.5:
                score += 15
            else:
                score += 5

            if ratio < 0.8:
                feedback.append(f"Low {key}")
            elif ratio > 1.2:
                feedback.append(f"High {key}")

        # ---------------- STATUS + COLORS ---------------- #
        if score >= 80:
            status = "Balanced Diet ✅"
            bg_color = "#d4edda"
            fg_color = "green"

        elif score >= 50:
            status = "Needs Improvement ⚠️"
            bg_color = "#fff3cd"
            fg_color = "orange"

        else:
            status = "Unhealthy Diet ❌"
            bg_color = "#f8d7da"
            fg_color = "red"

        # ---------------- SUGGESTIONS ---------------- #
        suggestions = []

        if "Low protein" in feedback:
            suggestions.append("Increase protein (eggs, chicken, paneer, milk)")
        if "Low carbs" in feedback:
            suggestions.append("Add carbs (rice, roti, bread)")
        if "Low fat" in feedback:
            suggestions.append("Include healthy fats (oil, nuts)")
        if "High calories" in feedback:
            suggestions.append("Reduce high-calorie foods")

        # ---------------- OUTPUT ---------------- #
        result_text = f"""
🍽️ Total Intake:
Calories: {total['calories']}
Protein: {total['protein']}g
Carbs: {total['carbs']}g
Fat: {total['fat']}g

📊 Score: {score}/100
📌 Status: {status}

⚠️ Issues: {", ".join(feedback) if feedback else "None"}

💡 Suggestions:
{chr(10).join(suggestions) if suggestions else "Good diet!"}
"""

        if unknown:
            result_text += f"\n\n❓ Unknown items ignored: {', '.join(unknown)}"

        result_label.config(text=result_text, fg=fg_color, bg=bg_color)

    except:
        messagebox.showerror("Error", "Enter valid input!")


# ---------------- GUI ---------------- #
root = tk.Tk()
root.title("AI Diet Efficiency Analyzer")
root.geometry("520x620")
root.config(bg="#eef7f1")

title = tk.Label(root, text="🍽️ AI Diet Efficiency Analyzer",
                 font=("Arial", 16, "bold"),
                 bg="#eef7f1", fg="#333")
title.pack(pady=10)

tk.Label(root, text="Enter foods (comma separated):",
         bg="#eef7f1").pack()

entry_food = tk.Entry(root, width=45)
entry_food.pack(pady=5)

tk.Button(root, text="Analyze Diet", command=analyze_diet,
          bg="#28a745", fg="white").pack(pady=10)

# Result box
result_label = tk.Label(root, text="", justify="left",
                        font=("Arial", 11, "bold"),
                        bg="white", width=55, height=18, anchor="nw")
result_label.pack(pady=10)

root.mainloop()