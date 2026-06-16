s="programming"
for ch in set(s): #O(n)
    print(ch, s.count(ch)) #O(n)
#O(n)+O(n)=O(n^2)
  

s="programming"
freq={} #O(1)
for ch in s:  #O(n)
    if ch in freq:
        freq[ch]+=1
    else:
        freq[ch]=1
print(freq) #O(n)

#O(n)+O(1)+O(n)=O(n)

#Space complexity - O(n)