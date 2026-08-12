import random
import time
from pathlib import Path
from pygame import mixer

mixer.init() # 초기화
base_path = Path(__file__).parent
file_path = base_path/'data'/'word.txt'
correct_sound_path = base_path/'assets'/'good.wav'
wrong_sound_path = base_path/'assets'/'bad.wav'


# with open(file_path, "r", encoding='utf-8') as file:
#     for line in file:
#         words.append(line.strip())

# 워드 파일을 로딩하여 words 리스트에 대입하는 기능 모듈화 wordLoad()
def wordLoad(path):

    words = []

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            words.append(line.strip())
        return words

# 워드 게임 실행하는 기능 모듈화 gameRun()
def gameRun():

    while True:
        enter = input("준비? 엔터를 입력하세요.")
        if enter == "":
            start_time = time.time() # 시작 시간
            break

    count = 0 # 게임 횟수
    correct_count = 0 # 맞은 횟수

    while count < 5:
        count += 1
        print(f"Question #{count}")
        word = random.choice(words)
        print(word)
        answer = input()

        if answer == word:
            mixer.music.load(correct_sound_path)
            mixer.music.play()
            print("맞춰서~\n")
            correct_count += 1
        else:
            mixer.music.load(wrong_sound_path)
            mixer.music.play()
            print("못맞춰서~\n")

    end_time = time.time() # 종료 시간
    total_time = end_time - start_time

    return total_time, correct_count

# 게임 결과 출력 scorePrint()
def scorePrint(total_time, correct_count):
    print()
    if correct_count >= 3 and wrong_count <= 2:
        print("합격했습니다.")
        print(f"게임 걸린시간 : {total_time:.2f} 초, 맞춘 개수 : {correct_count} 개")
    else:
        print("불합격했습니다.")
        print(f"게임 걸린시간 : {total_time:.2f} 초, 맞춘 개수 : {correct_count} 개")


words = wordLoad(file_path)
print(words)

(total_time, correct_count) = gameRun()

scorePrint(total_time, correct_count)

# while True:
#     enter = input("준비? 엔터를 입력하세요.")
#     if enter == "":
#         start_time = time.time() # 시작 시간
#         break

# count = 0 # 게임 횟수
# correct_count = 0 # 맞은 횟수
# wrong_count = 0 # 틀린 횟수

# while count < 5:
#     count += 1
#     print(f"Question #{count}")
#     word = random.choice(words)
#     print(word)
#     answer = input()

#     if answer == word:
#         mixer.music.load(correct_sound_path)
#         mixer.music.play()
#         print("맞춰서~\n")
#         correct_count += 1
#     else:
#         mixer.music.load(wrong_sound_path)
#         mixer.music.play()
#         print("못맞춰서~\n")
#         wrong_count += 1

# end_time = time.time() # 종료 시간
# total_time = end_time - start_time

# 게임 결과 출력 scorePrint()
# print()
# if correct_count >= 3 and wrong_count <= 2:
#     print("합격했습니다.")
#     print(f"게임 걸린시간 : {total_time:.2f} 초, 맞춘 개수 : {correct_count} 개")
# else:
#     print("불합격했습니다.")
#     print(f"게임 걸린시간 : {total_time:.2f} 초, 맞춘 개수 : {correct_count} 개")