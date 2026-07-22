import time

class QuizSystem:
    def __init__(self):
        self.questions = [
            {"q": "2 + 2 = ?", "c": ["A. 3", "B. 4", "C. 5", "D. 6"], "a": "B"},
            {"q": "5 x 3 = ?", "c": ["A. 15", "B. 10", "C. 20", "D. 25"], "a": "A"},
            {"q": "Ibukota Indonesia saat ini?", "c": ["A. Bandung", "B. Jakarta", "C. Surabaya", "D. Medan"], "a": "B"}
        ]
        self.show_hint = True
        self.hint_duration = 2  # detik
        self.hint_start = time.time()
        self.end_time = 0
        self.end_delay = 2  
        self.current = 0
        self.score = 0
        self.selected = None
        self.state = "start"
        self.result = ""
        self.just_submitted = False
        self.time_limit = 10
        self.start_time = time.time()

    def current_q(self):
        return self.questions[self.current]

    def update(self, choice, action):
        if self.state == "start":
            self.hint_start = time.time()
            if choice:
                self.state = "playing"
                self.start_time = time.time()

        elif self.state == "playing":
            if choice:
                self.selected = choice

            if action == "submit" and self.selected:
                self.check_answer()
                self.state = "result"
                self.just_submitted = True

            if time.time() - self.start_time > self.time_limit:
                self.result = "Time's up!"
                self.state = "result"
                self.just_submitted = True

        elif self.state == "result":
            if choice:
                self.next_question()

        elif self.state == "end":
            if time.time() - self.end_time > self.end_delay:
                if choice:
                    self.reset()

    def check_answer(self):
        if self.selected == self.current_q()["a"]:
            self.score += 1
            self.result = "Correct!"
        else:
            self.result = "Wrong!"

    def next_question(self):
        self.current += 1

        if self.current >= len(self.questions):
            self.state = "end"
            self.end_time = time.time()
        else:
            self.selected = None
            self.state = "playing"
            self.start_time = time.time()
            self.just_submitted = False

    def reset(self):
        self.current = 0
        self.score = 0
        self.selected = None
        self.state = "start"
        self.result = ""