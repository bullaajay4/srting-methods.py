Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a="python course"
a[-1:-8:-3]
'eu '
a[-2:-12:-4]
'sch'
a[-3:-8:-5]
'r'
a[8:3:2]
''
a[-6:-2:-1]
''
#string methods
#len()
a="codegnan"
len(a)
8
a="python course"
len(a)
13
b=""
len(b)
0
b=" "
len(b)
1
a
'python course'
a="ajay bulla"
len(a)
10
#count
a='twinkle twinkle little star"
SyntaxError: unterminated string literal (detected at line 1)
a="twinkle twinkle little star"
a.count("twinkle")
2
a.count("t")
5
a.count("i")
3
a.count(" ")
3
a.count("b")
0
#find a string
a="python"
a[1]
'y'
a.find("n"0
       
SyntaxError: '(' was never closed
a.find("n")
       
5
b="codegnan"
       
b.find("n")
       
5
b[5]+b[7]
       
'nn'
a="ajay bulla"
       
a.find("a")
       
0
>>> a[0]+a[2]+a[9]
...        
'aaa'
>>> #escape sequences
...        
>>> #\n->new line
...        
>>> #\t->tap space
...        
>>> a="name\nmobileno\tmailid\ncity"
...        
>>> print(a)
...        
name
mobileno	mailid
city
>>> a="name:ajay\nmobileno:7993467237\tmailid:ajay@gmail.com\ncity:vij"
...        
>>> print(a)
...        
name:ajay
mobileno:7993467237	mailid:ajay@gmail.com
city:vij
>>> #replace
...        
>>> a="wait until you succeed"
...        
>>> a.replace("wait","work")
...        
'work until you succeed'
>>> b="wait wait until you succeed"
...        
>>> b.replace("wait","work")
...        
'work work until you succeed'
>>> b.replace("wait","work",1)
...        
'work wait until you succeed'
