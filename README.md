# Online Examination System

A simple command-line online examination application written in Python.

## Features

- Presents five multiple-choice questions
- Accepts answers `a`, `b`, `c`, or `d`
- Allows candidates to skip questions by pressing Enter
- Calculates score and percentage
- Shows correct, wrong, and skipped answer counts
- Determines whether the candidate passes or fails
- Uses no negative marking

## Requirements

- Python 3

No third-party packages or external dependencies are required.

## Run the Application

From this folder, run:

```bash
python online_exam.py
```

Press Enter when prompted to begin the examination.

## Exam Rules

| Item | Value |
|---|---:|
| Total questions | 5 |
| Marks per question | 2 |
| Maximum marks | 10 |
| Passing percentage | 40% |
| Negative marking | None |

For each question, enter `a`, `b`, `c`, or `d`. Press Enter without entering a value to skip the question.

## Example

```text
====================================
       ONLINE EXAMINATION SYSTEM
====================================

Total Questions : 5
Marks per Question : 2
Maximum Marks : 10
Passing Percentage : 40%
```

After all questions are answered or skipped, the program displays the final score, percentage, answer summary, and pass/fail result.

## Project Structure

```text
online_exam.py  - Main exam application
README.md       - Project documentation
```
