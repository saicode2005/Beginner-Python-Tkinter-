from tkinter import *
from openai import OpenAI

client = OpenAI(api_key = "open_api_key")
window = Tk()

window.title("Vacation Planner")
icon = PhotoImage(file='location.png')
window.iconphoto(True, icon)
window.config(bg="#FFCCBC")

photo = PhotoImage(file='vacation1.png')
label = Label(window,
              text="Welcome to Vacation Planner!",
              bg="#FFCCBC",
              fg="#EC407A",
              font=("Comic Sans MS",30),
              image=photo,
              compound='top'
              )

label.pack(pady=15)

label1 =  Label(window,
                text='Destination',
                bg="#db5c12",
                fg="#0f0f0f",
                font=("Arial",12)
                )
label1.pack()

destination = Entry(window,
                    font=("Sitka Text Semibold",10),
                    bg="#B3E5FC",
                    fg="#4A148C",
                    # padx=10,
                    # pady=10,
                    width=30,
                    )

destination.pack(pady=5)

label2 = Label(window,
                text='No.of days',
                bg="#db5c12",
                fg="#0f0f0f",
                font=("Arial",12)
               )
label2.pack()

days = Entry(window,
             font=("Sitka Text Semibold",10),
                    bg="#B3E5FC",
                    fg="#4A148C",
                    width=30
             )

days.pack(pady=5)

label3 = Label(window,
               text="Budget",
                bg="#db5c12",
                fg="#0f0f0f",
                font=("Arial",12)
               )
label3.pack()

budget = Entry(window,
                font=("Sitka Text Semibold",10),
                bg="#B3E5FC",
                fg="#4A148C",
                width=30
               )

budget.pack()

label4 = Label(window,
               text="Travel type",
                bg="#db5c12",
                fg="#0f0f0f",
                font=("Arial",12)
               )

label4.pack()

travel = Entry(window,
                font=("Sitka Text Semibold",10),
                bg="#B3E5FC",
                fg="#4A148C",
                width=30
               )

travel.pack()


def generate():
    output.delete("1.0", END)

    dest = destination.get()
    d = days.get()
    b = budget.get()
    t = travel.get()

    if dest == "" or d == "" or b == "" or t == "":
        output.insert(END, "⚠️ Please fill all the details!")
        return

    plan_prompt = f"""
    Create a vacation plan.

    Destination: {dest}
    Number of days: {d}
    Budget: {b}
    Travel type: {t}

    Give a day-wise plan.
    Include food, tourist places, worship places, parks, and attractions along with pictures of respective ones.
    End by wishing them a happy trip.
    """

    try:
        response = client.responses.create(
        model="gpt-4.1-mini",
        input= plan_prompt
        )

        plans = response.output_text
        output.insert(END, plans)

    except Exception as e:
        output.delete("1.0",END)
        output.insert(END,f"Error: {e}")

submit = Button(window,
                text="Generate Plan",
                bg = "#eb1a9e",
                fg = "#f5edee",
                font=("Arial",12,'bold'),
                command=generate
                ).pack()

output = Text(window,
              wrap = WORD,
              font = ("Arial",10),
              bg="#5eedf2",
              fg="#0f0f0f"
              )

output.pack(pady=15)

window.mainloop()