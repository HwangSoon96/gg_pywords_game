import random
import time
from pathlib import Path
from pygame import mixer
from pywords_game_exception_최태순 import wordLoad, gameRun, scorePrint, scoreSave

mixer.init() # 초기화
base_path = Path(__file__).parent
read_file_path = base_path/'data'/'word.txt'
write_file_path = base_path/'data'/'word_game_score.csv'
correct_sound_path = base_path/'assets'/'good.wav'
wrong_sound_path = base_path/'assets'/'bad.wav'

words = wordLoad(read_file_path)
print(words)

(total_time, correct_count, round) = gameRun(words)

scorePrint(total_time, correct_count)

scoreSave(total_time, correct_count, round)