from datetime import datetime

class session_study:
    def to_dict(self):
        return {
            "subject": self.subject,
            "hours": self.hours,
            "date": self.date
        }
    def __init__(self, subject, hours, date=None):
        self.subject = subject
        self.hours = float(hours)
        self.date = date if date else datetime.now().strftime("%Y-%m-%d")


class analysier_study:
    def study_streak(self):
        if not self.sessions:
            return 0

        dates = sorted(set(session["date"] for session in self.sessions))
        streak = 1
        max_streak = 1

        for i in range(1, len(dates)):
            prev = datetime.strptime(dates[i-1], "%Y-%m-%d")
            curr = datetime.strptime(dates[i], "%Y-%m-%d")
            if (curr - prev).days == 1:
                streak += 1
                max_streak = max(max_streak, streak)
            else:
                streak = 1

        return max_streak

    def total_hours(self):
        return sum(session["hours"] for session in self.sessions)

    def subject_wise_hours(self):
        result = {}
        for session in self.sessions:
            result[session["subject"]] = result.get(session["subject"], 0) + session["hours"]
        return result

    def strongest_subject(self):
        subjects = self.subject_wise_hours()
        if not subjects:
            return None
        return max(subjects, key=subjects.get)

    def weakest_subject(self):
        subjects = self.subject_wise_hours()
        if not subjects:
            return None
        return min(subjects, key=subjects.get)

    def weekly_hours(self):
        weekly = {}
        for session in self.sessions:
            week = datetime.strptime(session["date"], "%Y-%m-%d").isocalendar()[1]
            weekly[week] = weekly.get(week, 0) + session["hours"]
        return weekly

    def __init__(self, sessions):
        self.sessions = sessions

    def productivity_score(self):
        total = self.total_hours()
        if total >= 50:
            return "Excellent"
        elif total >= 30:
            return "Good"
        elif total >= 15:
            return "Average"
        else:
            return "Needs Improvement"
