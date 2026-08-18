Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #string methods
>>> #len()
>>> a="hello"
>>> len(a)
5
>>> b="python course"
>>> len(b)
13
>>> c=""
>>> len(c)
0
>>> d=" "
>>> len(d)
1
>>> 1
1
>>> #count
>>> #count
>>> #count()
>>> a="twinkle twinkle little star"
>>> count(a)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
>>> a.count("twinkle")
2
a.count("t")
5
a.count("l")
4
a.count(" ")
3
len(a)
27
#find a string
a="python"
a[2]
't'
a.find("t")
2
a.find("n")
5
b="hello"
b.find("l")
2
b[2:4]
'll'
#escape sequences
#\n->new line
#\t->tab space
a="name\nmobileno\tmailid\ncity"
print(a)
name
mobileno	mailid
city
b="name:prashanth\nmobileno:7675949157\tmailid:gangarapuprashanth966@gmail.com\ncity:banglore"
print(b)
name:prashanth
mobileno:7675949157	mailid:gangarapuprashanth966@gmail.com
city:banglore
c="name:bindu\nmobileno:90000877352\tmailid:bindu@gmail.com\ncityputtaparthi"
print(c)
name:bindu
mobileno:90000877352	mailid:bindu@gmail.com
cityputtaparthi
#replace
a="wait until you succeed"
a.replace("wait","work")
'work until you succeed'
b="india,pakisthan")
SyntaxError: unmatched ')'
b="india,pakisthan"
b.replace("pakisthan","australia")
'india,australia'
c="prashanth,ashritha"
c.replace("ashritha","bindu")
'prashanth,bindu'
#upper()
a="hello"
a.upper()
'HELLO'
#lower()
b="hi"
b.lower()
'hi'
a="python"
a.upper()
'PYTHON'
#capitalize()
a.capitalize()
'Python'
c="python course"
c.capitalize()
'Python course'
c.title()
'Python Course'
d="i am in class"
d.capatalized()
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    d.capatalized()
AttributeError: 'str' object has no attribute 'capatalized'. Did you mean: 'capitalize'?
a="data"
a.islower()
True
a.isupper()
False
a.isdigit()
False
a.isalpha()
True
b="data science"
b.isalpha()
False
c="datascince"
c.isalpha()
True
d=5678
d.isdigit()
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    d.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
e="5678"
e.isdigit()
True
x="jawa"
x.isalnum()
True
a="hellow world"
a.startswith("h")
True
a.endswith("d")
True
#concatention
a="python"
b="course"
print(a+b)
pythoncourse
a="code"
b="gnan"
print(a+b)
codegnan
a="prashanth"
b="gangarapu"
print(a+b)
prashanthgangarapu
fname="prashanth"
lname="gangarapu"
print(fname+lname)
prashanthgangarapu
print(fname+ " "+lname)
prashanth gangarapu
print(fname.title()+" "+lname.title())
Prashanth Gangarapu
#strip()
#lstrip(),rstrip()
a="             prashanth          "
a.strip()
'prashanth'
a.lstrip()
'prashanth          '
a.rstrip()
'             prashanth'
#split()
a="python jawa c c++"
a.split()
['python', 'jawa', 'c', 'c++']
b="i am learning python full stack"
b.split()
['i', 'am', 'learning', 'python', 'full', 'stack']
#join()
a="vja","hyd","vzg"
"".join(a)
'vjahydvzg'
" ".join(a)
'vja hyd vzg'
#formatting
a=4
b=7
print(a+b)
11
print("the sum is",a+b)
the sum is 11
print("the sum is,a+b")
the sum is,a+b
city="vja"
print("city is",city)
city is vja
#formate method
a="mothu"
b="pathlu"
print("hello  {}{}".format(a,b))
hello  mothupathlu
print("hello  {} {}".format(a,b))
hello  mothu pathlu
print("hello {} hello {}".formate(a,b))
Traceback (most recent call last):
  File "<pyshell#136>", line 1, in <module>
    print("hello {} hello {}".formate(a,b))
AttributeError: 'str' object has no attribute 'formate'. Did you mean: 'format'?
print("hello{}\hello{}".formate(a,b))
Traceback (most recent call last):
  File "<pyshell#137>", line 1, in <module>
    print("hello{}\hello{}".formate(a,b))
AttributeError: 'str' object has no attribute 'formate'. Did you mean: 'format'?


#fstring
a="sweety"
b="cuty"
print(f"hello {a}{b}")
hello sweetycuty
print(f"hello {a} {b}")
hello sweety cuty
print(f"hell {a} hello {b}")
hell sweety hello cuty
