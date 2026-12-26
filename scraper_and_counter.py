import sys
text = open(sys.argv[1]).read()

result = ''
for character in text:
    if character in 'aeiouAEIOU':
        result += character

from collections import Counter
l = list(result)
print('Vowel counter: ', Counter(l))
