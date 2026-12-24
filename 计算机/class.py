import re
s='ad\nb00adb000000acb'
ab=re.findall(r'a.*b',s)
print(ab)
ab=re.findall(r'a.*?b',s)
print(ab)
ab=re.findall(r'a(.*?)b',s)
print(ab)
ab=re.findall(r'a(.*?)b',s,re.S)
print(ab)