class GestureInterpreter:
    def __init__(self):
        self.tips = [4, 8, 12, 16, 20]

        self.prev_count = None
        self.counter = 0
        self.threshold = 6

    def count_fingers(self, hand):
        fingers = []

        if hand.landmark[4].x < hand.landmark[3].x:
            fingers.append(1)
        else:
            fingers.append(0)

        for tip in self.tips[1:]:
            if hand.landmark[tip].y < hand.landmark[tip - 2].y:
                fingers.append(1)
            else:
                fingers.append(0)

        return sum(fingers)

    def get_stable_count(self, hand):
        count = self.count_fingers(hand)

        if count == self.prev_count:
            self.counter += 1
        else:
            self.prev_count = count
            self.counter = 0

        if self.counter >= self.threshold:
            return count
        return None

    def get_choice(self, count):
        return {1: "A", 2: "B", 3: "C", 4: "D"}.get(count)

    def get_action(self, count):
        if count == 5:
            return "submit"
        return None