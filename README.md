# 🚀 AI Story Generator

An AI-powered Story Generator built using **Streamlit** and **Hugging Face Transformers (GPT-2)**.

This application generates creative stories and paragraphs based on user prompts using the GPT-2 text-generation model.

---

# 📌 Features

- Generate AI-powered stories instantly
- Uses Hugging Face `text-generation` pipeline
- Built with Streamlit web interface
- Supports:
  - Space Story 
  - Horror Story 
  - Motivational Paragraph 
  - Custom Prompt 
- Adjustable:
  - Maximum Length
  - Temperature (Creativity Level)

---

# 🛠️ Technologies Used

- Python
- Streamlit
- Hugging Face Transformers
- GPT-2
- PyTorch

---

# 📂 Project Structure

```text
AI-Story-Generator/
│
├── app.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation Setup

## 1️⃣ Clone the Repository

```bash
git clone <your-github-repository-link>
```

---

## 2️⃣ Move into the Project Folder

```bash
cd AI-Story-Generator
```

---

## 3️⃣ Install Required Libraries

```bash
pip install -r requirements.txt
```

---

# ▶️ How to Run the Project

Run the following command in terminal:

```bash
streamlit run app.py
```

---

# 🌐 Output

After running the command, Streamlit will generate a local server link like this:

```text
Local URL: http://localhost:8501
```

Open the URL in your browser to use the application.

---

# 📖 Example Prompt

```text
In the year 2050, robots started to colonize the asteroid belt, when suddenly they discovered
```

---

# 🎛️ Parameters Used

| Parameter | Description |
|----------|-------------|
| max_new_tokens | Controls story length |
| temperature | Controls creativity/randomness |
| num_return_sequences | Number of generated outputs |

---

# 🧠 Model Used

- GPT-2 (`gpt2`) from Hugging Face Transformers

---

# 📸 Application Features

The application provides:

- Story Type Selection
- Prompt Input Box
- Adjustable Sliders
- AI Generated Output
- Interactive Streamlit Interface

