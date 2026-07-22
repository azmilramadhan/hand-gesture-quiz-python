import cv2
import pygame
pygame.mixer.init()

correct_sound = pygame.mixer.Sound("assets/correct.mp3")
wrong_sound = pygame.mixer.Sound("assets/wrong.mp3")

def main():
    cap = cv2.VideoCapture(0)

from hand_tracker import HandTracker
from gesture import GestureInterpreter
from quiz import QuizSystem
from ui import draw_ui
from playsound import playsound

def main():
    cap = cv2.VideoCapture(0)

    tracker = HandTracker()
    gesture = GestureInterpreter()
    quiz = QuizSystem()

    while True:
        success, frame = cap.read()
        frame = cv2.flip(frame, 1)

        hand = tracker.get_hand(frame)

        if hand:
            stable_count = gesture.get_stable_count(hand)

            if stable_count is not None:
                choice = gesture.get_choice(stable_count)
                action = gesture.get_action(stable_count)

                quiz.update(choice, action)

        if quiz.just_submitted:
            if quiz.result == "Correct!":
                correct_sound.play()
            else:
                wrong_sound.play()

            quiz.just_submitted = False

        draw_ui(frame, quiz, gesture)

        cv2.imshow("Gesture Quiz AI", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()