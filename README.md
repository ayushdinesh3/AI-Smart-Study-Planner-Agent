# 📚 AI Smart Study Planner Agent

## Project Overview
The AI Smart Study Planner Agent is a Python-based intelligent study assistant designed to help students organize their academic workload, prioritize subjects, and generate daily study schedules.

The system analyzes subject difficulty, deadlines, and estimated study hours to recommend which subject should be studied first.

## Features
- Add and manage academic subjects.
- Set subject difficulty levels.
- Set examination and assignment deadlines.
- Estimate required study hours.
- Automatically rank subjects based on priority.
- Generate AI-based study recommendations.
- Create a daily study plan.
- Save subject information using JSON storage.
- Display study statistics.

## Technologies Used
- Python
- Streamlit
- Pandas
- JSON

## Project Structure

```text
aibot/
├── app.py
├── agent.py
├── planner.py
├── storage.py
├── tasks.json
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Execution

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder.

3. Install the required packages:

```bash
python -m pip install -r requirements.txt
```

4. Run the application:

```bash
python -m streamlit run app.py
```

## Working Principle

1. The user enters subjects and academic details.
2. The AI agent evaluates subject difficulty and deadlines.
3. Subjects are ranked according to their calculated priority scores.
4. The system recommends the next subject to study.
5. The planner generates a daily study schedule.
6. Subject information is stored in JSON format.

## Project Information

**Project Name:** AI Smart Study Planner Agent

**Course:** BTAM531 – Artificial Intelligence

**Assessment:** CIA-3 – Design and Development of an Intelligent AI Agent

**Programming Language:** Python

**Interface:** Streamlit

## Future Enhancements
- Integration with a large language model.
- Calendar integration.
- Study progress tracking.
- Personalized recommendations.
- Notifications for upcoming deadlines.
