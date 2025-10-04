from observer_pattern import Course, Student
from strategy_pattern import GradingContext, PercentageGrading, CGPAGrading, PassFailGrading
from command_pattern import LMSService, EnrollCommand, DropCommand, SubmitCommand, LMSButton

if __name__ == "__main__":
    # ---- Observer Pattern ----
    ai_course = Course("AI & ML")
    s1 = Student("Sathwika")
    s2 = Student("Soumika")

    ai_course.add_observer(s1)
    ai_course.add_observer(s2)
    ai_course.publish_assignment("Project 1: Neural Networks")

    # ---- Strategy Pattern ----
    grading = GradingContext()

    grading.set_strategy(PercentageGrading())
    print("\n🎯", grading.execute_strategy(86))

    grading.set_strategy(CGPAGrading())
    print("🎯", grading.execute_strategy(86))

    grading.set_strategy(PassFailGrading())
    print("🎯", grading.execute_strategy(35))

    # ---- Command Pattern ----
    print("\n⚙️ Command Pattern Demo:")
    service = LMSService()
    enroll = EnrollCommand(service, "Sathwika", "AI & ML")
    drop = DropCommand(service, "Soumika", "Data Science")
    submit = SubmitCommand(service, "Sathwika", "Project 1")

    button = LMSButton()
    button.set_command(enroll)
    button.click()

    button.set_command(submit)
    button.click()

    button.set_command(drop)
    button.click()
