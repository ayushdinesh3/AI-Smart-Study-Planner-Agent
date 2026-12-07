
class StudyPlanner:

    def generate_plan(self, ranked_tasks, daily_hours):
        """Generate a daily study plan based on task priority."""

        plan = []
        remaining_hours = daily_hours

        for task in ranked_tasks:

            if remaining_hours <= 0:
                break

            study_time = min(
                task["hours"],
                remaining_hours,
                2
            )

            if study_time > 0:
                plan.append({
                    "subject": task["subject"],
                    "study_hours": study_time,
                    "priority": task["priority_score"]
                })

                remaining_hours -= study_time

        return plan

    def display_plan(self, plan):

        if not plan:
            return "No study sessions available."

        result = []

        for index, session in enumerate(plan, start=1):
            result.append(
                f"{index}. {session['subject']} - "
                f"{session['study_hours']} hours"
            )

        return result
