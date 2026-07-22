import cv2
import time

def draw_ui(frame, quiz, gesture):
    h, w, _ = frame.shape

    if quiz.state == "start":
        cv2.putText(frame, "GESTURE QUIZ",
                    (w//2 - 150, h//2 - 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255,255,255), 3)

        cv2.putText(frame, "Angkat 1-4 jari untuk mulai",
                    (w//2 - 220, h//2 + 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (200,200,200), 2)

    elif quiz.state == "playing":
        q = quiz.current_q()

        cv2.rectangle(frame, (30,30), (w-30,110), (40,40,40), -1)
        cv2.putText(frame, q["q"], (50,90),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

        remaining = int(quiz.time_limit - (time.time() - quiz.start_time))
        cv2.putText(frame, f"Waktu: {remaining}",
                    (50,140), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)

        cv2.rectangle(frame, (w-260, 10), (w-30, 50), (50,50,50), -1)
        cv2.putText(frame, f"Soal {quiz.current+1}/{len(quiz.questions)}",
                    (w-250, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

        cv2.putText(frame, f"Skor: {quiz.score}",
                    (w-200,140),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

        for i, choice in enumerate(q["c"]):
            y = 200 + i*70
            color = (255,255,255)
            thickness = 2

            if quiz.selected and choice.startswith(quiz.selected):
                color = (0,255,0)
                thickness = 4
                cv2.rectangle(frame, (40, y-40), (w-40, y+10), (0,255,0), 2)

            cv2.putText(frame, choice, (60,y),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, color, thickness)

        progress = gesture.counter / gesture.threshold
        progress = min(progress, 1)

        center = (w - 80, h - 80)
        radius = 40

        cv2.circle(frame, center, radius, (100,100,100), 2)

        angle = int(360 * progress)
        cv2.ellipse(frame, center, (radius, radius),
                    0, 0, angle, (0,255,255), 4)

        cv2.putText(frame, "Hold",
                    (center[0]-25, center[1]+5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1)

        if quiz.show_hint:
            if time.time() - quiz.hint_start < quiz.hint_duration:

                overlay = frame.copy()
                cv2.rectangle(overlay, (50, h//2 - 80), (w-50, h//2 + 80), (0,0,0), -1)
                cv2.addWeighted(overlay, 0.5, frame, 0.5, 0, frame)

                cv2.putText(frame, "1-4 Jari = Pilih",
                            (w//2 - 140, h//2 - 20),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255,255,255), 2)

                cv2.putText(frame, "5 Jari = Submit",
                            (w//2 - 110, h//2 + 40),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255,255,255), 2)
            else:
                quiz.show_hint = False

        cv2.putText(frame, "1-4 pilih | 5 submit",
                    (50, h-20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200,200,200), 2)

    elif quiz.state == "result":
        overlay = frame.copy()

        if quiz.result == "Correct!":
            color = (0,255,0)
            text = "BENAR!"
        elif quiz.result == "Wrong!":
            color = (0,0,255)
            text = "SALAH!"
        else:
            color = (0,165,255)
            text = "WAKTU HABIS!"

        cv2.rectangle(overlay, (0,0), (w,h), color, -1)
        cv2.addWeighted(overlay, 0.3, frame, 0.7, 0, frame)

        cv2.putText(frame, text,
                    (w//2 - 120, h//2),
                    cv2.FONT_HERSHEY_SIMPLEX, 2, (255,255,255), 4)

        cv2.putText(frame, "Angkat jari untuk lanjut",
                    (w//2 - 200, h//2 + 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)

    elif quiz.state == "end":
        cv2.putText(frame, "SELESAI!",
                    (w//2 - 120, h//2 - 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0,255,0), 3)

        cv2.putText(frame, f"Skor Akhir: {quiz.score}",
                    (w//2 - 150, h//2 + 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

        cv2.putText(frame, "Angkat jari untuk ulang",
                    (w//2 - 200, h//2 + 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)