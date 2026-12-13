# #The .lower() method in Python is a built-in string method that converts all uppercase alphabetic
# # characters in a string into their lowercase equivalents.
# import random
#
# #Selecting a random element from a sequence: Use random.choice(sequence) to pick a single random
# # item from a list, tuple, or string.
#
# breakfast = ["dosa", "idly", "vada", "pongal", "puri", "bread", "milk"]
# lunch = ["biryani", "rice", "curd rice", "chapathi"]
# dinner = ["curd rice", "chapathi", "rasam"]
#
# print("meal generator")
# ch = input("enter your meal:\n").lower()
# if ch == "breakfast":
#     print("Breakfast:" ,random.choice(breakfast))
# elif ch == "lunch":
#     print("Lunch:", random.choice(lunch))
# elif ch == "dinner":
#     print("Dinner:", random.choice(dinner))
# else:
#     print("invalid choice")



# from openai import OpenAI
# import os
# client = OpenAI(api_key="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")
# print("AI Meal Generator")
# prompt = input("Describe your meal and the ingredients you have : \t")
# response = client.chat.completions.create(
#     model="gpt-4o-mini",
#     messages=[
#         {"role":"system", "content":"You are an creative master chef"},
#         {"role":"user", "content":prompt}
#     ]
# )
# meal = response.choices[0].message.content
# print("\nAI suggested meal\n")
# print(meal)



# ----------------------------------------- GUI APP -----------------------------------------

import tkinter as tk
from openai import OpenAI

client = OpenAI(api_key = "open_api_key")


def generate():
    user_text = input_box.get("1.0", tk.END).strip()
    if not user_text:
        output_label.config(
            text=f"Please describe a meal first!"
        )
        return
    output_label.config(
        text="Generating meal with AI...."
    )

    try:
        response=client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role":"system",
                 "content":"You are a creative chef who gives the recipe in short way possible"},
                {"role":"user",
                 "content":user_text}
            ]
        )

        meal = response.choices[0].message.content
        output_label.config(text=f"AI suggested meal:\n\n{meal}")

    except Exception as e:
        output_label.config(text=f"Error: {e}")

app = tk.Tk()
app.title("AI - Meal Generator")
app.geometry("550x550")
app.config(bg="#1e1e1e")

title = tk.Label(
    app,
    text="AI-Meal generator",
    font=("Arial",30,"bold"),
    bg="#1e1e1e",
    fg="#faf5f9"
)
title.pack(pady=20)

instruction = tk.Label(
    app,
    text="Describe the meal you want...",
    font=("Arial",20),
    bg="#1e1e1e",
    fg="#faf5f9"
)
instruction.pack(pady=5)

input_box = tk.Text(
    app,
    height = 3,
    width = 50,
    font = ("Arial",20)
)
input_box.pack(pady=10)

generate_btn = tk.Button(
    app,
    text="Generate",
    font=("Arial",12,"bold"),
    bg="#00ffcc",
    fg="black",
    command=generate
)
generate_btn.pack()

output_label = tk.Label(
    app,
    text = "AI suggestion will appear here...",
    font = ("Arial",12),
    bg="#1e1e1e",
    fg="#00ffcc",
    wraplength=480,
    justify="left"
)
output_label.pack(pady=20)

app.mainloop()