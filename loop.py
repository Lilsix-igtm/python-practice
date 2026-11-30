#for loop

people = ['Christopher', 'Susan',
          
           {
              'name' : 'Harrison', 
              'age' : 20
          },

           {
              'name' : 'John',
              'age' : 40
          }]

iii = 'Harrison'

guy = [
 
        
]

for n in people:
    if isinstance(n, dict) and n['name'] == 'Harrison':
        print(n)

for i in range(5):
    print(people[i % len(people)])

for nam in range(3):
    print(people[nam])



people.append('Bill')
print(people)


#While loop
index = 0

while index < 7:
    print(people[index % len(people)])
    index = index + 1


password = ''

while password != 'eka123':
    print('wrong password')
    password = input('Enter password:').lower().strip()
    print('checking...\n')

print('you are logged in')


while True:
    passi = input('Password:').lower().strip()

    if passi == 'eka124':
        print('Successfully logged in')
        break
    else:
        print('Wrong password')   

