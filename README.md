# 🔤 Anagram Checker

A simple **Anagram Checker** web application built with Python and [Streamlit](https://streamlit.io/) that checks whether two input strings are anagrams of each other.

## How It Works

1. Enter two strings in the **first** and **second** text input fields.
2. Click **`check for anagram`**.
3. Both strings are converted to lowercase and compared by sorted characters (`sorted(str1) == sorted(str2)`).
4. The result is displayed in **green** (`anagram`) or **red** (`not anagram`).

## Project Structure

```text
anagram/
├── main.py           # Main Streamlit application
├── requirements.txt  # Python dependencies
├── .gitignore        # Git ignore rules
└── README.md         # Project documentation
```

## Prerequisites

- Python 3.8+
- `streamlit`

## Installation & Running Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/manthandchauhan109-arch/anagram.git
   cd anagram
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit app**
   ```bash
   streamlit run main.py
   ```

4. Open the local URL shown in your terminal (usually `http://localhost:8501`) in a browser.

## Code Overview (`main.py`)

- `checkanagram(str1, str2)`: Checks if `sorted(str1) == sorted(str2)` and returns `"anagram"` or `"not anagram"`.
- `validateanagram()`: Lowercases `st.session_state.string1` and `st.session_state.string2`, evaluates `checkanagram`, and stores `result_text` and `result_color` in `st.session_state`.
- **UI**: Centered Streamlit layout with two `st.text_input` fields, a submit button, and styled HTML heading output.
