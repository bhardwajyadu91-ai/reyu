from shiny.express import input, render, ui


with ui.sidebar():
    ui.input_slider("n", "N", 0, 100, 20)
    ui.input_text("name", "Enter your name", "your name ?")


@render.text
def txt():
    return f"n*2 is {input.n() * 2}"

@render.text
def name_out():
    return input.name()

