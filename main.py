import turtle
import pandas as pd

# Setup screen
screen = turtle.Screen()
screen.title("U.S. States Game")

image = "blank_states_img.gif"
turtle.addshape(image)

map_turtle = turtle.Turtle()
map_turtle.shape(image)

# Load data
data = pd.read_csv("50_states.csv")
all_states = data.state.to_list()
guessed_states = []

# Game loop
while len(guessed_states) < 50:
    answer_state = screen.textinput(
        title=f"{len(guessed_states)}/50 States Correct",
        prompt="What's another state's name?"
    )

    # Handle cancel
    if answer_state is None:
        continue

    final_answer = answer_state.title()

    # Exit condition
    if final_answer == "Exit":
        missing_states = [s for s in all_states if s not in guessed_states]
        new_data = pd.DataFrame(missing_states, columns=["Missing States"])
        new_data.to_csv("states_to_learn.csv")
        break

    # Correct guess
    if final_answer in all_states and final_answer not in guessed_states:
        guessed_states.append(final_answer)

        t = turtle.Turtle()
        t.hideturtle()
        t.penup()

        state_data = data[data.state == final_answer]
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(final_answer)

# Exit on click
screen.exitonclick()