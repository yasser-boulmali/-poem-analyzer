def patterns_word(s):
  result=""
  for i in range(len(s)):
    if s[i] in  ["\u064E","\u064F","\u0650"]:
      result+="1" 
    elif s[i]=="\u0652":
      result+="0"
    elif s[i]=="ا" and i==2 and s[0] in "وفبكأتل" and s[i+2:i+3]=="\u0652":
      continue
    elif s[i] in "اوي" and 0<i<len(s)-1 :
      if s[i-1] in ["\u064E","\u064F","\u0650"] and s[i+1] not in ["\u064E","\u064F","\u0650","\u0652"]:
        result+="0"
    elif s[i] in "اويى" and i==len(s)-1:
      result+="0"
    
  return result
def patterns(l, ishbaa=False):
  result=""
  s=list(l.split())
  if not s:
    raise ValueError("أحد الشطرين لا يحتوي على كلمات")
  if s[0][0]=="ا":
    result="1"
  for i in range(len(s)):
    p=patterns_word(s[i])
    if i+1<len(s):
      if s[i+1][0]=="ا" and s[i][-1] in "اوىي":
        p=p[:-1]
      elif s[i+1][0]!="ا" and len(s[i])>2 and s[i][-2]=="ه" and s[i][-1] in ["\u064F","\u0650"] and (ishbaa or s[i][-3] in ["\u064E","\u064F","\u0650"]):
        p+="0"
    result+=p
  if s[-1][-1] in ["\u064E","\u064F","\u0650"]:
    return result +"0"
  return result