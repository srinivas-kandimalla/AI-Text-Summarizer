# Text Summarization Using Transformers

A simple NLP project that generates short summaries from long text using Transformer models from Hugging Face. The application is built with Streamlit and provides an easy-to-use web interface.

## Application Preview

![Application Preview](assets/app_preview.png)

## Features

* Summarizes long text into short content
* Uses Transformer-based models
* Interactive Streamlit web application
* Displays text statistics
* Shows word count and compression percentage
* Save generated summaries
* Simple and user-friendly interface

## Technologies Used

* Python
* Streamlit
* Hugging Face Transformers
* PyTorch

## How It Works

```text
Input Text
    ↓
Transformer Model
    ↓
Generate Summary
    ↓
Display Results
```

## Project Structure

```text
Text_Summarization_Using_Transformers/
│
├── assets/
│   └── app_preview.png
├── data/
├── models/
├── outputs/
├── src/
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
streamlit run src/app.py
```

Open in browser:

```text
http://localhost:8501
```

## Example

### Input

A long article, blog, or document.

### Output

A concise summary containing the most important information.

## Future Improvements

* Support PDF documents
* Multiple summarization models
* Export summaries as PDF
* Improved UI design


