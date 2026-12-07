
from datetime import date


class StudyAgent:

    def calculate_priority(self, task):
        """Calculate priority using difficulty, deadline and study hours."""

        today = date.today()
        deadline = date.fromisoformat(task["deadline"])

        days_left = (deadline - today).days
        difficulty = task["difficulty"]
        hours = task["hours"]

        # Higher urgency when deadlines are approaching
        urgency = max(0, 14 - days_left)

        # Calculate overall priority score
        score = (difficulty * 2) + urgency + (hours * 0.5)

        return score

    def analyze_tasks(self, tasks):
        """Analyze and rank subjects by priority."""

        analyzed_tasks = []

        for task in tasks:
            score = self.calculate_priority(task)

            analyzed_tasks.append({
                **task,
                "priority_score": round(score, 2)
            })

        # Highest priority comes first
        analyzed_tasks.sort(
            key=lambda x: x["priority_score"],
            reverse=True
        )

        return analyzed_tasks

    def recommend_next_task(self, tasks):
        """Recommend the most important subject to study next."""

        if not tasks:
            return "Please add subjects to generate recommendations."

        ranked_tasks = self.analyze_tasks(tasks)
        next_task = ranked_tasks[0]

        return (
            f"Study {next_task['subject']} next. "
            f"It has the highest priority score of "
            f"{next_task['priority_score']}."
        )
