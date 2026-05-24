from tkinter import *
from tkinter import ttk, messagebox
from googletrans import Translator, LANGUAGES

# Create translator object
translator = Translator()

# Main window
root = Tk()
root.title("Language Translation Tool")
root.geometry("700x500")
root.config(bg="#f0f0f0")

# Title
title = Label(
    root,
    text="AI Language Translator",
    font=("Arial", 22, "bold"),
    bg="#f0f0f0",
    fg="darkblue"
)
title.pack(pady=10)

# Input Label
input_label = Label(
    root,
    text="Enter Text",
    font=("Arial", 14),
    bg="#f0f0f0"
)
input_label.pack()

# Input Text Box
input_text = Text(
    root,
    height=8,
    width=70,
    font=("Arial", 12)
)
input_text.pack(pady=10)

# Language List
language_list = list(LANGUAGES.values())

# Source Language
source_label = Label(
    root,
    text="Source Language",
    font=("Arial", 12),
    bg="#f0f0f0"
)
source_label.pack()

source_lang = ttk.Combobox(
    root,
    values=language_list,
    width=30
)
source_lang.pack()
source_lang.set("english")

# Target Language
target_label = Label(
    root,
    text="Target Language",
    font=("Arial", 12),
    bg="#f0f0f0"
)
target_label.pack(pady=5)

target_lang = ttk.Combobox(
    root,
    values=language_list,
    width=30
)
target_lang.pack()
target_lang.set("telugu")

# Output Label
output_label = Label(
    root,
    text="Translated Text",
    font=("Arial", 14),
    bg="#f0f0f0"
)
output_label.pack(pady=10)

# Output Text Box
output_text = Text(
    root,
    height=8,
    width=70,
    font=("Arial", 12),
    bg="#e8f5e9"
)
output_text.pack()

# Translation Function
def translate_text():
    try:
        text = input_text.get(1.0, END).strip()

        if text == "":
            messagebox.showerror("Error", "Please enter text")
            return

        src = source_lang.get()
        dest = target_lang.get()

        # Convert language names to language codes
        src_code = ""
        dest_code = ""

        for code, language in LANGUAGES.items():
            if language == src.lower():
                src_code = code

            if language == dest.lower():
                dest_code = code

        # Translate
        translated = translator.translate(
            text,
            src=src_code,
            dest=dest_code
        )

        # Clear previous output
        output_text.delete(1.0, END)

        # Insert translated text
        output_text.insert(END, translated.text)

    except Exception as e:
        messagebox.showerror("Error", str(e))

# Translate Button
translate_button = Button(
    root,
    text="Translate",
    command=translate_text,
    font=("Arial", 14, "bold"),
    bg="darkblue",
    fg="white",
    padx=20,
    pady=5
)
translate_button.pack(pady=15)

# Run app
root.mainloop()