# Student Performance Analysis System

**Course:** Computational Thinking and Programming (`2026CSAE100`)  
**Institution:** Bennett University

## Overview
A menu-driven Python application that stores student marks across multiple subjects, calculates student-wise and subject-wise averages, assigns grades, identifies top/bottom performers, detects weak subjects, and generates performance summaries backed by CSV storage.

## Features
- Add and update student records with numeric and range validation (`0-100`)
- Automatic student-wise and subject-wise average calculations
- Rule-based letter grading (`A: >=90`, `B: 75-89`, `C: 60-74`, `D: 40-59`, `F: <40`)
- Highest and lowest performer identification
- Weak subject detection (`class average < 60`)
- Persistent storage via `students.csv`

## How to Run
Run the following command in Terminal inside the project directory:

    python3 main.py
