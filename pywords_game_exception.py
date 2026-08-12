import random
import time
from pathlib import Path
from pygame import mixer

mixer.init() # 초기화
base_path = Path(__file__).parent

read_file_path = base_path/'data'/'word.txt'
write_file_path = base_path/'data'/'word_game_score.csv'
correct_sound_path = base_path/'assets'/'good.wav'
wrong_sound_path = base_path/'assets'/'bad.wav'

# 워드 파일을 로딩하여 words 리스트에 대입하는 기능 모듈화 wordLoad()
def wordLoad(path):

    words = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                words.append(line.strip())
    except Exception as err:
            print(f"예외가 발생했습니다. {err}")
            exit()

    return words

# 워드 게임 실행하는 기능 모듈화 gameRun()
def gameRun(words):

    round = 5 # 게임 횟수

    while True:
        enter = input("준비? 엔터를 입력하세요. 종료하려면 q 입력")
        if enter == "":
            start_time = time.time() # 시작 시간
            break
        elif enter == "q":
            exit()

    count = 0 # 게임 횟수
    correct_count = 0 # 맞은 횟수

    while count < round:
        count += 1
        print(f"Question #{count}")
        word = random.choice(words)
        print(word)
        answer = input()

        if answer == word:
            try:
                mixer.music.load(correct_sound_path)
                mixer.music.play()
                print("맞춰서~\n")
                correct_count += 1
            except Exception as err:
                print(f"예외가 발생했습니다. {err}")
                exit()
        else:
            try:
                mixer.music.load(wrong_sound_path)
                mixer.music.play()
                print("못맞춰서~\n")
            except Exception as err:
                print(f"예외가 발생했습니다. {err}")
                exit()

    end_time = time.time() # 종료 시간
    total_time = end_time - start_time

    return total_time, correct_count, round

# 게임 결과 출력 scorePrint()
def scorePrint(total_time, correct_count):
    print()
    if correct_count >= 3:
        print("합격했습니다.")
        print(f"게임 걸린시간 : {total_time:.2f} 초, 맞춘 개수 : {correct_count} 개")
    else:
        print("불합격했습니다.")
        print(f"게임 걸린시간 : {total_time:.2f} 초, 맞춘 개수 : {correct_count} 개")

# 게임 결과를 누적하여 저장 scoreSave()
def scoreSave(total_time, correct_count, round):
    try:
        with open(write_file_path, "a", encoding="utf-8") as file:
            file.write(f"게임 시간 : {total_time:.2f} 초, 맞춘 갯수 : {correct_count} 개, 틀린 갯수 : {round - correct_count} 개\n")
    except Exception as err:
        print(f"예외가 발생했습니다. {err}")
        exit()

if __name__ == "__main__":
    words = wordLoad(read_file_path)
    print(words)

    (total_time, correct_count, round) = gameRun(words)

    scorePrint(total_time, correct_count)

    scoreSave(total_time, correct_count, round)