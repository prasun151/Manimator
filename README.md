# Manimator: Concept to Animation

## Overview

Manimator is a Streamlit-based application that leverages the power of Artificial Intelligence to automatically generate Manim animation scripts from a simple text query. It takes your concept, generates the Manim code, renders the animation, and displays it directly within your web browser. This tool aims to transform any query into a high-quality, ready-to-render Manim scene that clearly teaches the requested concept.

## Features

*   **AI-Powered Code Generation**: Uses Google's Gemini API to convert natural language queries into executable Manim Python scripts.
*   **Automatic Rendering**: Renders the generated Manim code into a video and displays it within the application.
*   **Self-Correction**: Includes a built-in mechanism to automatically fix Manim rendering errors by feeding the error logs back to the AI for code correction.
*   **Streamlined Workflow**: From query to animation with minimal manual intervention.
*   **Download Option**: Easily download the generated animation video.

## Prerequisites

Before running Manimator, you need to have the following installed on your system:

1.  **Python 3.9+**:
    Make sure you have a recent version of Python installed.

2.  **Manim System Dependencies**:
    Manim relies on several external tools, most notably `FFmpeg` for video processing and `LaTeX` for mathematical typesetting.

    **For Debian/Ubuntu-based Linux distributions, run:**
    ```bash
    sudo apt update
    sudo apt install ffmpeg libcairo2-dev libpango1.0-dev texlive texlive-latex-extra texlive-fonts-extra
    ```
    *(If you are on a different Linux distribution (e.g., Fedora, Arch), use your distribution's equivalent package manager commands.)*

    **For Windows users:**
    You'll need to install `FFmpeg` and a `LaTeX` distribution (like MiKTeX or TeX Live). Using a package manager like [Chocolatey](https://chocolatey.org/) can simplify this.

    1.  **Install Chocolatey (if you haven't already):** Follow the instructions on the [Chocolatey website](https://chocolatey.org/install).
    2.  **Install FFmpeg and MiKTeX via Chocolatey:**
        Open an **elevated (Admin) PowerShell** and run:
        ```powershell
        choco install ffmpeg --confirm
        choco install miktex --confirm
        ```
    3.  **Manually add FFmpeg to PATH (if not done by Chocolatey):** Ensure the `bin` directory of your FFmpeg installation is added to your system's PATH environment variable.
    4.  **Install any missing LaTeX packages on demand:** MiKTeX usually prompts to install missing packages.


3.  **API Keys**:
    *   **Google Gemini API Key**: Obtain this from [Google AI Studio](https://aistudio.google.com/). This is required for the AI code generation.

## Installation

Follow these steps to get Manimator up and running:

1.  **Navigate to the project directory:**
    Ensure you are in the `/home/prasun/mannu/` directory where `app.py` and `requirements.txt` are located.

2.  **Install Python Dependencies:**
    It's recommended to use a virtual environment.
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    ```

## Usage

1.  **Run the Streamlit Application:**
    Once all dependencies are installed, start the application from your project directory:
    ```bash
    streamlit run app.py
    ```
    This command will open the Manimator web application in your default web browser (usually at `http://localhost:8501`).

2.  **Configure API Keys:**
    *   In the application's sidebar, enter your **Google Gemini API Key** into the designated input field.

3.  **Generate Your Animation:**
    *   In the main content area, type the concept you want to visualize (e.g., "Explain the Pythagorean Theorem visual proof", "How do Convolutional Neural Networks work?").
    *   Click the "Generate Animation" button.

4.  **Watch and Download:**
    *   The application will display status updates as it generates code, attempts to render the animation, and automatically fixes any errors it encounters.
    *   Once rendering is complete, the video will appear in the application.
    *   You can then watch the animation or use the "Download Video" button to save it to your local machine.

## Troubleshooting

*   **"Manim Render Error"**: If you see this, check the expanded error log in the application. Ensure all Manim system dependencies (FFmpeg, LaTeX) are correctly installed. The application's self-correction mechanism will also attempt to fix code-related errors.
*   **"Please provide your Gemini API Key"**: Make sure you've entered your key in the sidebar.
*   **"Render finished but video file not found"**: This error should be mitigated by the dynamic file finding logic. If it persists, ensure Manim is correctly installed and functioning, and check the console output for any unusual Manim messages.

---

We hope you enjoy using Manimator to bring your concepts to life!
