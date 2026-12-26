import sys
text = open(sys.argv[1]).read()

result = ''
for character in text:
    if character in 'aeiouAEIOU':
        result += character

from collections import Counter
print('Vowel counter: ', Counter(result))
