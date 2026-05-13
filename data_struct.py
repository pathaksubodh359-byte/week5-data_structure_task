'''
Qn1
items=[3,5,7,9,11,13]
var=items.pop(4)
items.insert(2,var)
items.append(var)
print(items)'''

'''
Qn2
firs_set={23,42,65,57,78,83,29}
sec_set={57,83,29,67,73,43,48}
a=firs_set.intersection(sec_set)


if a:
   print(firs_set.difference(sec_set))
   print(firs_set.intersection(sec_set))
else:
   print("no common element")
   '''
'''
Qn3

firs_set={27,43,34}
sec_set={34,93,22,27,43,53,48}

if firs_set.issubset(sec_set):
  firs_set.clear()
elif firs_set.issupperset(sec_set):
  firs_set.clear
'''

'''
Qn4

month={'jan':47,'feb':52,'march':47,'apr':44,'may':52,'june':53,'jul':54,'aug':44,'sept':54}
list_1=list(set(month.values()))
print(list_1)'''

'''
Qn5
sample_list=[87,45,41,65,94,41,99,94]
tuple(set(sample_list))
print(max(sample_list))
print(min(sample_list))'''

'''
Qn6

club_a={'ram','hari','shyam'}
club_b={'ram','gita','hari'}

common_ele=club_a.intersection(club_b)
if common_ele:
    print('the following members exist in both groups')
else:
    print('no overlapping members found between groups')'''

'''
Qn7
req_task={'report','email','meeting'}
comp_task={'email','report'}
x= req_task.issubset(comp_task)
if x:
    print("all task completed")
else:
    print("some task completed")'''

'''
Qn8
std_data={
    'ram':"ram@gmail.com",
    'hari':"hari@gmail.com",
    'har':"har@gmail.com"
}
std=input('enter student name')
if std in std_data:
    print(std_data[std])
else:
    print('no contact found')'''

'''
Qn9
shopping_list={'milk','bread','eggs'}
bought_items={'bread','eggs'}
status=shopping_list.difference(bought_items)
if status:
    print(status)
else:
    print('shopping complete')'''

'''
Qn10
class_list=['ram','sita','laxman']
new=input('enter name')

if new not in class_list:
    class_list.append(new)
    print(class_list)
else:
    print('name already exist')'''

'''
Qn11
votes=['blue','red','blue','green','blue']
if votes.count('blue')>=3:
    print('blue wins')
else:
    print("blue didn't win")'''

'''
Qn12
grades={'ram':92,'sita':88}
stds=input('enter std name')

if stds in grades:
    print(grades[stds])
else:
    print('student record not found')'''


'''
Qn13
applicant={'name':'priyaa','skills':['java', 'sql'],'experience':1}
required_skills={'python','java'}

x=set(applicant['skills'])
if required_skills in x and applicant['experience']>2:
    print('priya is qualified')
else:
    print('priya is not qualified')'''

'''
Qn14

banned_items={'scissors','knife','lighter'}
items=input('enter your items you are carrying').lower()
weight=float(input("enter weight"))
if items not in banned_items and weight<=7:
    print('cabin baggage is allowed')
else:
    print('cabin baggage is not allowed')'''

'''
Qn15

sample_dic={
    'emp1':{'name':"john",'salary':7500},
    'emp2':{'name':"emma",'salary':8000},
    'emp3':{'name':"shyam",'salary':500}
}
sample_dic['emp3']['salary']=8500
print(sample_dic)'''

''' 
Qn16
ram = {"apple", "banana", "mango"}
laxman = {"grapes", "orange", "banana"}

if ram.isdisjoint(laxman):
    print("They picked completely different items")
else:
    print("They have some common items")'''