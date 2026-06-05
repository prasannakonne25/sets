Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets
a ={1,4.3,"pyhton",4+5j,True,False}
print(a)
{False, 1, (4+5j), 4.3, 'pyhton'}
type(a)
<class 'set'>
a = {5,6,7,8,9,10}
print(a)
{5, 6, 7, 8, 9, 10}
a = {2,3,4,5,6,7}
b = {5,6,7}
b.issubset(a)
True
a.issubset(b)
False
a ={1,2,3,4,5,6}
a.add(7)
a
{1, 2, 3, 4, 5, 6, 7}
#superset
a = {3,4,5,6,7,8,9}
b ={7,8,9}
a.issuperset(b)
True
b.issuperset(a)
False
#union
a ={2,3,4,5,6,7,8}
b ={3,4,5,6,10,11}
a.union(b)
{2, 3, 4, 5, 6, 7, 8, 10, 11}
#intersection
a = {1,2,3,4,5,6,7,8}
b = {2,3,4,5,11,12,13}
a.inetsection(b)
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    a.inetsection(b)
AttributeError: 'set' object has no attribute 'inetsection'. Did you mean: 'intersection'?
aa.intersection(b)
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    aa.intersection(b)
NameError: name 'aa' is not defined. Did you mean: 'a'?
a.intersection(b)
{2, 3, 4, 5}
b.intersection(a)
{2, 3, 4, 5}
#update()
a {2,3,4,5,6,7}
SyntaxError: invalid syntax
a= {2,3,4,5,6,7}
b ={8,9,10,7,11}
a.update(b)
a
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
b.update(a)
b
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
a
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
b
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
#difference
a = {12,13,14,18,20}
b = {12,17,16,14,13}
a.difference(b)
{18, 20}
b.difference(a)
{16, 17}
#symmetric_difference
a ={1,2,3,4,10,11}
b ={2,3,4,5,6,7,8}
a.symmetric_difference(b)
{1, 5, 6, 7, 8, 10, 11}
b.symmetric_difference(a)
{1, 5, 6, 7, 8, 10, 11}
#difference_update()
a ={2,3,4,5,6,7,11}
b ={6,7,11,12,13,14}
a.difference_update(b)
a
{2, 3, 4, 5}
b.difference_update(a)
a
{2, 3, 4, 5}
b
{6, 7, 11, 12, 13, 14}
#intersection_update()
a ={2,3,4,10,11,12}
b ={10,11,12,2,3,4}
a.intersection_update(b)
a
{2, 3, 4, 10, 11, 12}
b.intersection_update(a)
a
{2, 3, 4, 10, 11, 12}
a ={2,3,4,10,11}
b ={10,11,5,6,7}
a.intersection_update(b)
b
{5, 6, 7, 10, 11}
b.intersection_update(a)
a
{10, 11}
b
{10, 11}
#symmetric_difference()
a ={1,2,3,4,5,6}
b ={3,4,5,10,11}
a.symmetric_difference_update(b)
a
{1, 2, 6, 10, 11}
b.symmetric_difference_update(a)
b
{1, 2, 3, 4, 5, 6}
b
{1, 2, 3, 4, 5, 6}
#copy()
a ={10,20,30,40}
a.copy()
{40, 10, 20, 30}
#clear
a.clear
<built-in method clear of set object at 0x000001CA5D8F2500>
9
>>> a.clear()
>>> a
set()
>>> b = set()
>>> b.add(60)
>>> b
{60}
>>> #pop()
>>> a ={2,3,4,5,6}
>>> a.pop()
2
>>> #if you want to del any element just use remove()
>>> a.remove(4)
>>> a
{3, 5, 6}
>>> #discard()
>>> a ={2,3,4,5}
>>> a.discard(4)
>>> a
{2, 3, 5}
>>> #len
>>> a ={2,3,4,5,6}
>>> a.len()
Traceback (most recent call last):
  File "<pyshell#101>", line 1, in <module>
    a.len()
AttributeError: 'set' object has no attribute 'len'
>>> len(a)
5
>>> #disjoint
>>> a ={1,2,3,4,5}
>>> b ={2,3,4,6,7}
>>> a.isdisjoint(b)
False
>>> a ={23,4,5}
>>> b={6,7,8}
>>> a.isdisjoint(b)
True
>>> 
