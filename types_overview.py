from os import name
import unicodedata
code_claim_mark = ord("!") #33
code_e = ord("p") #112
code_r = ord("п") # 1087
code_h = ord("פ") #1508
code_smile = ord("😊")#128522
print(code_claim_mark, code_e, code_r, code_h, code_smile)
letter_claim_mark: str = chr(33)
letter_e = chr(112)
letter_r = chr(1087)
letter_h = chr(1508)
letter_smile = chr(128522)
print(f"{letter_claim_mark}:{unicodedata.name(letter_claim_mark)}\
 {letter_e}:{unicodedata.name(letter_e)};\
 {letter_r}:{unicodedata.name(letter_r)};\
 {letter_h}:{unicodedata.name(letter_h)};\
 {letter_smile}:{unicodedata.name(letter_smile)}")
