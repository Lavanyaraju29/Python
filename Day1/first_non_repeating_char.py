s="programming"
for ch in s:
    count=s.count(ch)
    if count==1:
        print(ch)
        break

s = "programming"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
for ch in s:
    if freq[ch] == 1:
        print(ch)
        break

