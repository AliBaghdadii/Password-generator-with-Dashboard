import streamlit as st
from src.password_generators import (
    PinGenerator,
    RandomPasswordGenerator,
    MemorablePasswordGenerator
)



st.image("images/image.png", width=200)
st.title(":zap: Password Generators")

option = st.radio(
    "Select a password generator:",
    ("Random password", "Memorable password", "Pin password")
)

if option == 'Pin password':
    length = st.slider("Select the length of pin code: ", 4, 32)
    generator = PinGenerator(length)
elif option == 'Random password':
    length = st.slider("Select the length of the password: ", 4, 32)
    include_numbers = st.toggle("Include Numbers")
    include_symbols = st.toggle("Include Symbols")
    generator = RandomPasswordGenerator(length, include_numbers, include_symbols)
elif option == 'Memorable password':
    num_of_words = st.slider("Select number of words: ", 2, 10)
    separator = st.text_input("Separator", value='-')
    capitalization = st.toggle("Capitalize")

    generator = MemorablePasswordGenerator(num_of_words, separator, capitalization)



password = generator.generate()
st.write(fr"Your password is: ``` {password} ```")