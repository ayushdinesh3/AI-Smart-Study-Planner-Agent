
import streamlit as st
from datetime import date

from agent import StudyAgent
from planner import StudyPlanner
from storage import load_tasks, save_tasks


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Smart Study Planner",
    page_icon="📚",
    layout="wide"
)


# ==========================================
# INITIALIZE AI COMPONENTS
# ==========================================

agent = StudyAgent()
planner = StudyPlanner()


# ==========================================
# LOAD SAVED DATA
# ==========================================

if "tasks" not in st.session_state:
    st.session_state.tasks = load_tasks()

if "ranked_tasks" not in st.session_state:
    st.session_state.ranked_tasks = []

if "study_plan" not in st.session_state:
    st.session_state.study_plan = []


# ==========================================
# HEADER
# ==========================================

st.title("📚 AI Smart Study Planner")

st.subheader(
    "Your Personal Intelligent Study Assistant"
)

st.write(
    "Plan your studies, manage deadlines "
    "and organize your learning schedule."
)

st.markdown("---")


# ==========================================
# SIDEBAR SETTINGS
# ==========================================

st.sidebar.title("⚙️ Study Settings")

daily_hours = st.sidebar.number_input(
    "Available study hours per day",
    min_value=1.0,
    max_value=12.0,
    value=4.0,
    step=0.5
)

st.sidebar.info(
    "Add your subjects and let the AI agent "
    "organize your study priorities."
)


# ==========================================
# ADD SUBJECTS
# ==========================================

st.header("📝 Add Your Subjects")

with st.form("subject_form"):

    subject = st.text_input("Subject Name")

    col1, col2 = st.columns(2)

    with col1:

        difficulty = st.slider(
            "Subject Difficulty",
            min_value=1,
            max_value=5,
            value=3,
            help="1 = Easy, 5 = Very Difficult"
        )

        deadline = st.date_input(
            "Exam / Assignment Deadline",
            value=date.today()
        )

    with col2:

        hours = st.number_input(
            "Estimated Study Hours Needed",
            min_value=0.5,
            max_value=100.0,
            value=3.0,
            step=0.5
        )

    submitted = st.form_submit_button(
        "➕ Add Subject",
        use_container_width=True
    )

    if submitted:

        if not subject.strip():

            st.error("Please enter a subject name.")

        elif any(
            task["subject"].lower() == subject.strip().lower()
            for task in st.session_state.tasks
        ):

            st.warning("This subject already exists.")

        else:

            new_task = {
                "subject": subject.strip(),
                "difficulty": difficulty,
                "deadline": deadline.isoformat(),
                "hours": hours,
                "completed": False
            }

            st.session_state.tasks.append(new_task)

            save_tasks(st.session_state.tasks)

            st.session_state.ranked_tasks = []
            st.session_state.study_plan = []

            st.success("Subject added successfully!")

            st.rerun()


# ==========================================
# CALCULATE STUDY PROGRESS
# ==========================================

tasks = st.session_state.tasks

total_count = len(tasks)

completed_count = sum(
    1 for task in tasks
    if task.get("completed", False)
)

pending_count = total_count - completed_count

progress = (
    completed_count / total_count
    if total_count > 0 else 0
)


# ==========================================
# DASHBOARD OVERVIEW
# ==========================================

st.markdown("---")

st.header("📊 Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Subjects",
    total_count
)

col2.metric(
    "Completed Subjects",
    completed_count
)

col3.metric(
    "Pending Subjects",
    pending_count
)

col4.metric(
    "Completion",
    f"{progress * 100:.1f}%"
)

st.write("Overall Study Progress")

st.progress(progress)

st.markdown("---")


# ==========================================
# STUDY STATISTICS
# ==========================================

st.header("📈 Study Statistics")

if tasks:

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:

        st.subheader("Subject Completion")

        st.write(
            f"🟢 Completed: {completed_count}"
        )

        st.progress(progress)

        pending_progress = (
            pending_count / total_count
            if total_count > 0 else 0
        )

        st.write(
            f"🟠 Pending: {pending_count}"
        )

        st.progress(pending_progress)

    with chart_col2:

        st.subheader("Study Hours by Subject")

        max_hours = max(
            task["hours"] for task in tasks
        )

        for task in tasks:

            st.write(
                f"📚 {task['subject']} "
                f"— {task['hours']} hours"
            )

            st.progress(
                task["hours"] / max_hours
                if max_hours > 0 else 0
            )

    total_hours = sum(
        task["hours"] for task in tasks
    )

    st.metric(
        "Total Estimated Study Hours",
        f"{total_hours:.1f} hours"
    )

else:

    st.info(
        "Add subjects to view your study statistics."
    )


# ==========================================
# STUDY PROGRESS TRACKER
# ==========================================

st.markdown("---")

st.header("🎯 Study Progress Tracker")

if tasks:

    for index, task in enumerate(tasks):

        with st.expander(task["subject"]):

            completed = st.checkbox(
                "Mark as completed",
                value=task.get("completed", False),
                key=f"completed_{index}"
            )

            if completed != task.get("completed", False):

                task["completed"] = completed

                save_tasks(st.session_state.tasks)

                st.session_state.ranked_tasks = []
                st.session_state.study_plan = []

                st.rerun()

            st.write(
                f"Difficulty: {task['difficulty']}/5"
            )

            st.write(
                f"Deadline: {task['deadline']}"
            )

            st.write(
                f"Estimated hours: {task['hours']}"
            )

            if completed:
                st.success("Subject completed!")

            else:
                st.warning("Subject pending.")


# ==========================================
# DISPLAY SUBJECTS
# ==========================================

st.markdown("---")

st.header("📖 Your Subjects")

if tasks:

    for index, task in enumerate(tasks):

        with st.expander(
            f"{task['subject']} "
            f"({'Completed' if task.get('completed', False) else 'Pending'})"
        ):

            st.write(
                f"Difficulty: {task['difficulty']}/5"
            )

            st.write(
                f"Deadline: {task['deadline']}"
            )

            st.write(
                f"Estimated hours: {task['hours']}"
            )

            if st.button(
                "Remove Subject",
                key=f"remove_{index}"
            ):

                st.session_state.tasks.pop(index)

                save_tasks(st.session_state.tasks)

                st.session_state.ranked_tasks = []
                st.session_state.study_plan = []

                st.rerun()

    st.write(f"Total subjects: {len(tasks)}")


    # ======================================
    # AI AGENT ANALYSIS
    # ======================================

    st.markdown("---")

    st.header("🤖 AI Agent Analysis")

    if st.button(
        "🧠 Analyze & Generate Study Plan",
        type="primary",
        use_container_width=True
    ):

        pending_tasks = [
            task for task in tasks
            if not task.get("completed", False)
        ]

        if pending_tasks:

            with st.spinner(
                "AI Agent is analyzing your subjects..."
            ):

                ranked_tasks = agent.analyze_tasks(
                    pending_tasks
                )

                st.session_state.ranked_tasks = ranked_tasks

                study_plan = planner.generate_plan(
                    ranked_tasks,
                    daily_hours
                )

                st.session_state.study_plan = study_plan

        else:

            st.session_state.ranked_tasks = []
            st.session_state.study_plan = []

            st.success("All your subjects are completed!")


    # ======================================
    # DISPLAY PRIORITY RANKING
    # ======================================

    if st.session_state.ranked_tasks:

        st.subheader("🎯 Subject Priority Ranking")

        for index, task in enumerate(
            st.session_state.ranked_tasks,
            start=1
        ):

            st.markdown(
                f"### {index}. {task['subject']}"
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Difficulty",
                f"{task['difficulty']}/5"
            )

            col2.metric(
                "Deadline",
                task["deadline"]
            )

            col3.metric(
                "Priority Score",
                task["priority_score"]
            )

            st.divider()


        # ==================================
        # AI RECOMMENDATION
        # ==================================

        st.subheader("💡 AI Recommendation")

        recommendation = agent.recommend_next_task(
            [
                task for task in tasks
                if not task.get("completed", False)
            ]
        )

        st.success(recommendation)


        # ==================================
        # DAILY STUDY PLAN
        # ==================================

        st.markdown("---")

        st.subheader("📅 Your Daily Study Plan")

        if st.session_state.study_plan:

            for session in st.session_state.study_plan:

                st.info(
                    f"📚 {session['subject']} — "
                    f"{session['study_hours']} hours"
                )

            allocated = sum(
                session["study_hours"]
                for session in st.session_state.study_plan
            )

            st.metric(
                "Total Allocated Study Hours",
                f"{allocated:.1f} / {daily_hours}"
            )

        else:

            st.warning(
                "No study sessions could be generated."
            )


    # ======================================
    # CLEAR ALL SUBJECTS
    # ======================================

    st.markdown("---")

    if st.button("🗑️ Clear All Subjects"):

        st.session_state.tasks = []
        st.session_state.ranked_tasks = []
        st.session_state.study_plan = []

        save_tasks([])

        st.rerun()


else:

    st.info(
        "You haven't added any subjects yet. "
        "Add your first subject above!"
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.caption(
    "AI Smart Study Planner | "
    "Python | Streamlit | CIA-3 Project"
)
