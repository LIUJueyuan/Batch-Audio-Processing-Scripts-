# Batch-Audio-Processing-Scripts-
Python scripts for batch merging and renaming audio files.
## Features

-   **Audio Merging (`merge_audio.py`):**
    -   Automatically finds all audio files (`.mp3`, `.wav`, `.m4a`) in a specified folder.
    -   Sorts the files in natural order (e.g., `1.mp3`, `2.mp3`, `10.mp3`, not `1.mp3`, `10.mp3`, `2.mp3`).
    -   Merges them into a single audio file named `merged_audio.mp3`.
    -   Adds a 1-second silent interval between each merged file.

-   **File Renaming (`rename_files.py`):**
    -   Batch renames all audio files in a folder to a sequential format (e.g., `01.mp3`, `02.wav`, `03.m4a`, etc.), preserving their original file extensions.

## ⚠️ Important Requirement: Python Version

This project relies on the `pydub` library, which has a dependency (`audioop`) that was **removed in Python 3.13**.

Therefore, this project **is not compatible with Python 3.13 or newer**. You must use **Python 3.12 or an earlier version** (e.g., 3.11, 3.10) for the scripts to work.

## Setup & Installation (with Conda)

Using a Conda virtual environment is strongly recommended to ensure all dependencies are handled correctly.

### 1. Prerequisites

-   You must have [Anaconda](https://www.anaconda.com/download) or [Miniconda](https://docs.conda.io/en/latest/miniconda.html) installed.

### 2. Step-by-Step Guide

1.  **Clone or Download the Project**
    Download the files from this repository to your local machine.

2.  **Create the Conda Virtual Environment**
    Open your Anaconda Prompt (or terminal) and navigate to the project's root directory. Run the following command to create a new environment named `audio_tools` with Python 3.12.
    ```bash
    conda create -n audio_tools python=3.12
    ```
    *(You can also use `python=3.11` or another compatible version.)*

3.  **Activate the Environment**
    After the environment is created, activate it with this command. You will need to do this every time you want to run the scripts.
    ```bash
    conda activate audio_tools
    ```
    Your terminal prompt should now start with `(audio_tools)`.

4.  **Install Dependencies**
    In the activated environment, run the following commands to install all necessary libraries. We use `conda` to install `ffmpeg` and `pyaudio` as it reliably handles these complex packages.
    ```bash
    # Install ffmpeg and pyaudio from the conda-forge channel (most reliable)
    conda install -c conda-forge ffmpeg pyaudio

    # Install the remaining Python libraries using pip
    pip install pydub natsort
    ```

## Usage

1.  **Activate the Environment**
    If it's not already active, open your terminal and run:
    ```bash
    conda activate audio_tools
    ```

2.  **Modify the Script**
    -   Open either `merge_audio.py` or `rename_files.py` in a text editor.
    -   Find the variable named `input_folder` (or `folder`).
    -   Change the path to the absolute path of the folder containing your audio files.
        ```python
        # Example modification
        input_folder = Path(r"C:\path\to\your\audio\files")
        ```

3.  **Run the Script**
    In your terminal (with the environment activated and in the project directory), run the desired script:
    ```bash
    # To merge files
    python merge_audio.py

    # To rename files
    python rename_files.py
    ```
    The script will print its progress in the terminal.

## License

This project is licensed under the MIT License.
