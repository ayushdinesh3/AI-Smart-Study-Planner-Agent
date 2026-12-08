
from datetime import date, datetime


class StudyAgent:

    def __init__(self):
        self.name = "AI Smart Study Agent"

    # ======================================
    # CALCULATE DEADLINE URGENCY
    # ======================================

    def calculate_urgency(self, deadline):

        try:
            if isinstance(deadline, date):
                deadline_date = deadline
            else:
                deadline_date = datetime.strptime(
                    str(deadline),
                    "%Y-%m-%d"
                ).date()

            days_left = (deadline_date - date.today()).days

            if days_left < 0:
                return 20, "Overdue"

            elif days_left == 0:
                return 20, "Due Today"

            elif days_left <= 2:
                return 18, "Very Urgent"

            elif days_left <= 5:
                return 15, "Urgent"

            elif days_left <= 10:
                return 10, "Upcoming"

            elif days_left <= 20:
                return 5, "Moderate"

            else:
                return 2, "Low Urgency"

        except (ValueError, TypeError):
            return 2, "Unknown"


    # ======================================
    # ANALYZE SUBJECTS
    # ======================================

    def analyze_tasks(self, tasks):

        analyzed_tasks = []

        for task in tasks:

            subject = task["subject"]

            difficulty = int(task["difficulty"])

            deadline = task["deadline"]

            hours = float(task["hours"])

            urgency_score, urgency_level = (
                self.calculate_urgency(deadline)
            )

            # Difficulty score
            difficulty_score = difficulty * 3

            # Study workload score
            workload_score = min(hours, 10)

            # Final priority score
            priority_score = round(
                difficulty_score
                + urgency_score
                + workload_score,
                2
            )

            analyzed_task = task.copy()

            analyzed_task["difficulty_score"] = (
                difficulty_score
            )

            analyzed_task["urgency_score"] = (
                urgency_score
            )

            analyzed_task["workload_score"] = (
                workload_score
            )

            analyzed_task["urgency_level"] = (
                urgency_level
            )

            analyzed_task["priority_score"] = (
                priority_score
            )

            analyzed_tasks.append(analyzed_task)

        # Sort subjects by highest priority
        analyzed_tasks.sort(
            key=lambda x: x["priority_score"],
            reverse=True
        )

        return analyzed_tasks


    # ======================================
    # RECOMMEND NEXT SUBJECT
    # ======================================

    def recommend_next_task(self, tasks):

        if not tasks:

            return (
                "All subjects are completed! "
                "Great work!"
            )

        ranked_tasks = self.analyze_tasks(tasks)

        next_task = ranked_tasks[0]

        return (
            f"Study {next_task['subject']} next. "
            f"It has a priority score of "
            f"{next_task['priority_score']}. "
            f"Deadline status: "
            f"{next_task['urgency_level']}."
        )


    # ======================================
    # GENERATE STUDY INSIGHTS
    # ======================================

    def generate_insights(self, tasks):

        if not tasks:

            return "Add subjects to generate study insights."

        ranked_tasks = self.analyze_tasks(tasks)

        highest = ranked_tasks[0]

        total_hours = sum(
            float(task["hours"])
            for task in tasks
        )

        insights = []

        insights.append(
            f"Highest priority subject: {highest['subject']}"
        )

        insights.append(
            f"Priority score: {highest['priority_score']}"
        )

        insights.append(
            f"Total study hours required: {total_hours:.1f}"
        )

        urgent_subjects = [
            task["subject"]
            for task in ranked_tasks
            if task["urgency_level"] in [
                "Overdue",
                "Due Today",
                "Very Urgent"
            ]
        ]

        if urgent_subjects:

            insights.append(
                "Urgent subjects: "
                + ", ".join(urgent_subjects)
            )

        else:

            insights.append(
                "No immediately urgent deadlines."
            )

        return insights
