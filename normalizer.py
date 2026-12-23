import unicodedata
import re
def replace_tanween_char(c):
  tanweenFatha="\u064B"
  tanweenDamma="\u064C"
  tanweenKasra="\u064D"
  fatha="\u064E"
  damma="\u064F"
  kasra="\u0650"
  noun="\u0646"
  soukon="\u0652"
  if c==tanweenFatha:
    return fatha+noun+soukon
  if c==tanweenDamma:
    return damma+noun+soukon
  if c==tanweenKasra:
    return kasra+noun+soukon
def replace_tanween(s):
  result=""
  for c in s:
    if c in ["\u064B","\u064C","\u064D"]:
      result+=replace_tanween_char(c)
    else:
      result+=c
  if s[-1] in "اى" and s[-2]=="\u064B":
    return result[:-1]
  elif s[-1]=="\u064B" and s[-2] in "اى":
    return result[:-4]+result[-3:]
  else:
    return result
def replace_chadda_char(harf,haraka):
  soukon="\u0652"
  return soukon+harf+haraka 
def replace_chadda(s):
  result=""
  chadda = "\u0651"
  for i in range(len(s)):
    if s[i]==chadda:
      if s[i-1] in ["\u064E","\u064F","\u0650","\u064B","\u064C","\u064D"]:
        result=result[:-1]
        result+=replace_chadda_char(s[i-2],s[i-1])
      else:
        result+="\u0652"+s[i-1]
    else:
      result+=s[i]
  return result
def replace_AL(s):
  sun_letters = [
    "\u062A",
    "\u062B",  # ث
    "\u062F",  # د
    "\u0630",  # ذ
    "\u0631",  # ر
    "\u0632",  # ز
    "\u0633",  # س
    "\u0634",  # ش
    "\u0635",  # ص
    "\u0636",  # ض
    "\u0637",  # ط
    "\u0638",  # ظ
    "\u0644",  # ل
    "\u0646",  # ن
  ]
  if len(s)>4:
    if s[0]=='ا' and s[1]=='ل':
      if s[2] in sun_letters:
        return s[0]+s[2:]
    if s[2]=='ا' and s[3]=='ل':
      if s[4] in sun_letters:
        return s[0:3]+s[4:]
  return s
def normalizing_dictionary(s):
  exceptions = {
    # أسماء الإشارة
    "هَذَا": "هَاذَا",
    "هَذِهِ": "هَاذِهِ",
    "هَذَانِ": "هَاذَانِ",
    "هَذَيْنِ": "هَاذَيْنِ",
    "هَؤُلَاءِ": "هَاؤُلَاءِ",
    "هَكَذَا": "هَاكَذَا",
    "ذَلِكَ": "ذَالِكَ",
    "ذَلِكُمْ": "ذَالِكُمْ",
    "ذَلِكُمَا": "ذَالِكُمَا",
    "كَذَلِكَ": "كَذَالِكَ",
    "أُولَئِكَ": "أُلَائِكَ",
    "أُولَئِكُمْ": "أُلَائِكُمْ",

    # لكن
    "لَكِنْ": "لَاكِنْ",
    "لَكِنِ": "لَاكِنِ",
    "لَكِنَّ": "لَاكِنَّ",
    "لَكِنَّهُ": "لَاكِنَّهُ",
    "لَكِنَّهَا": "لَاكِنَّهَا",
    "لَكِنَّهُمْ": "لَاكِنَّهُمْ",
    "لَكِنَّكَ": "لَاكِنَّكَ",
    "لَكِنَّنِي": "لَاكِنَّنِي",

    # الله
    "اللَّهُ": "اللَّاهُ",
    "اللَّهِ": "اللَّاهِ",
    "اللَّهَ": "اللَّاهَ",
    "اللَّهُمَّ": "اللَّاهُمَّ",
    "وَاللَّهُ": "وَاللَّاهُ",
    "وَاللَّهِ": "وَاللَّاهِ",
    "بِاللَّهِ": "بِاللَّاهِ",
    "تَاللَّهِ": "تَاللَّاهِ",
    "فَاللَّهُ": "فَاللَّاهُ",
    "لِلَّهِ": "لِلَّاهِ",

    # إله
    "إِلَهٌ": "إِلَاهٌ",
    "إِلَهًا": "إِلَاهًا",
    "إِلَهِ": "إِلَاهِ",
    "الْإِلَهُ": "الْإِلَاهُ",

    # الرحمن
    "الرَّحْمَنُ": "الرَّحْمَانُ",
    "الرَّحْمَنِ": "الرَّحْمَانِ",
    "الرَّحْمَنَ": "الرَّحْمَانَ",
    "رَحْمَنٌ": "رَحْمَانٌ",

    # كلمات أخرى
    "طَهَ": "طَاهَا",
    "السَّمَوَاتُ": "السَّمَاوَاتُ",
    "السَّمَوَاتِ": "السَّمَاوَاتِ",
    "سَمَوَاتٌ": "سَمَاوَاتٌ",
    "دَاوُدُ": "دَاوُودُ",
    "عَمْرٌو": "عَمْرٌ",
    "عَمْرٍو": "عَمْرٍ",
    "عَمْرُو": "عَمْرُ",
    "أُولُو": "أُلُو",
    "أُولِي": "أُلِي",
        # الألف تُنطق ولا تُكتب
    "إِلَهَ": "إِلَاهَ",
    "إِلَهُ": "إِلَاهُ",
    "إِلَهِي": "إِلَاهِي",
    "الْإِلَهِ": "الْإِلَاهِ",
    "ذَلِكِ": "ذَالِكِ",
    "هَهُنَا": "هَاهُنَا",
    "لَكِنَّنَا": "لَاكِنَّنَا",
    "لَكِنَّكُمْ": "لَاكِنَّكُمْ",

    # حرف يُكتب ولا يُنطق
    "مِائَةٌ": "مِئَةٌ",
    "مِائَةٍ": "مِئَةٍ",
    "مِائَةً": "مِئَةً",
    "أُولَاتُ": "أُلَاتُ",
    "هَذِي": "هَاذِي",
    "لَكِنِّي": "لَاكِنِّي",
    "لَكِنَّمَا": "لَاكِنَّمَا",
    "دَاوُدَ": "دَاوُودَ",
    "دَاوُدِ": "دَاوُودِ",
    "إِلَهٍ": "إِلَاهٍ",
    "إِلَهَكَ": "إِلَاهَكَ",
    "اللَّهْ": "اللَّاهْ",
    "لرَّحْمَنِ": "لرَّحْمَانِ",
}
  i = 0
  while True:
    if s[i:] in exceptions:
      return s[:i] + exceptions[s[i:]]
    if len(s) > i+2 and s[i] in "أوكفبلت" and s[i+1] in "\u064E\u064F\u0650":
      i += 2
    else:
      return s
def normalizing_word(s):
  s = unicodedata.normalize("NFC", s)
  s = s.replace("\u0649\u0670", "\u0649")        
  s = s.replace("\u064E\u0670", "\u064E\u0627")  
  s = s.replace("\u0670", "\u064E\u0627")       
  if s.endswith(("وا","و\u0652ا")):
    s=s[:-1]
  s=s.replace("آ","أ\u064Eا")
  if len(s)<2:
    raise ValueError(f"الحرف «{s}» مكتوب منفصلًا، صِلْه بالكلمة التي بعده")
  s=normalizing_dictionary(s)
  s=replace_AL(s)
  s=replace_chadda(s)
  s=replace_tanween(s)
  return s
def normalizing(l):
  l = unicodedata.normalize("NFC", l)
  l = l.replace("\u06CC", "\u064A").replace("\u06A9", "\u0643").replace("\u0671", "\u0627")
  l = re.sub(r"[^\u0621-\u063A\u0641-\u0652\u0670\s]", "", l)
  result=[]
  for word in l.split():
    result.append(normalizing_word(word))
  return " ".join(result)