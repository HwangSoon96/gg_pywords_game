import random
import time
from pathlib import Path
from pygame import mixer


class WordGame:

    def __init__(self, round, pass_score):
        mixer.init()  # 초기화
        base_path = Path(__file__).parent

        self.read_file_path = base_path / 'data' / 'word.txt'
        self.write_file_path = base_path / 'data' / 'word_game_score.csv'
        self.correct_sound_path = base_path / 'assets' / 'good.wav'
        self.wrong_sound_path = base_path / 'assets' / 'bad.wav'

        self.round = round          # 게임 횟수
        self.pass_score = pass_score  # 합격 기준

        self.words = []
        self.total_time = 0
        self.correct_count = 0

    # 워드 파일을 로딩하여 words 리스트에 대입하는 기능
    def wordLoad(self):
        words = []

        try:
            with open(self.read_file_path, "r", encoding="utf-8") as file:
                for line in file:
                    words.append(line.strip())
        except Exception as err:
            print(f"예외가 발생했습니다. {err}")
            exit()

        self.words = words
        return words

    # 워드 게임 실행하는 기능
    def gameRun(self):

        while True:
            enter = input("준비? 엔터를 입력하세요. 종료하려면 q 입력")
            if enter == "":
                start_time = time.time()  # 시작 시간
                break
            elif enter == "q":
                exit()

        count = 0          # 현재 문제 번호
        correct_count = 0  # 맞은 횟수

        while count < self.round:
            count += 1
            print(f"Question #{count}")
            word = random.choice(self.words)
            print(word)
            answer = input()

            if answer == word:
                try:
                    mixer.music.load(self.correct_sound_path)
                    mixer.music.play()
                    print("맞춰서~\n")
                    correct_count += 1
                except Exception as err:
                    print(f"예외가 발생했습니다. {err}")
                    exit()
            else:
                try:
                    mixer.music.load(self.wrong_sound_path)
                    mixer.music.play()
                    print("못맞춰서~\n")
                except Exception as err:
                    print(f"예외가 발생했습니다. {err}")
                    exit()

        end_time = time.time()  # 종료 시간
        total_time = end_time - start_time

        self.total_time = total_time
        self.correct_count = correct_count
        return total_time, correct_count, self.round

    # 게임 결과 출력
    def scorePrint(self):
        print()
        if self.correct_count >= self.pass_score:
            print("합격했습니다.")
            print(f"게임 걸린시간 : {self.total_time:.2f} 초, 맞춘 개수 : {self.correct_count} 개")
        else:
            print("불합격했습니다.")
            print(f"게임 걸린시간 : {self.total_time:.2f} 초, 맞춘 개수 : {self.correct_count} 개")

    # 게임 결과를 누적하여 저장
    def scoreSave(self):
        try:
            with open(self.write_file_path, "a", encoding="utf-8") as file:
                file.write(
                    f"게임 시간 : {self.total_time:.2f} 초, "
                    f"맞춘 갯수 : {self.correct_count} 개, "
                    f"틀린 갯수 : {self.round - self.correct_count} 개\n"
                )
        except Exception as err:
            print(f"예외가 발생했습니다. {err}")
            exit()

    # 전체 흐름 실행
    def run(self):
        self.wordLoad()
        print(self.words)

        self.gameRun()

        self.scorePrint()

        self.scoreSave()


if __name__ == "__main__":
    wg = WordGame(5, 3) # 총 몇 라운드 할건지, 합격 커트라인(몇 개 맞아야 합격인지)을 인자로 넘겨준다
    wg.run()