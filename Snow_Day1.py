#Step 1
elf = "  gary the elf  "
print (elf.title().strip())
candyKanes = 17
elfs = 5 
print (f"There are {elfs} that means each elf can have 3.4 Candy Kanes with no remanders.")

#step 2
reindeer = ["dasher","dancer", "praqncer", "vixen"]
reindeer.append ("rudolplh")
print (reindeer[-1])
print (reindeer [0:3])
print(sorted(reindeer))
print (f"Santa has {len(reindeer)}")
reindeer.pop(3)

#Step 3
snacks = ["Coco", "cookies"]
backupSnacks = snacks[:]
Gary_Snacks = snacks
snacks.append ("fruitcake")
print (snacks)
print (backupSnacks)
print (Gary_Snacks)

#Step 4
snowman = {"name":"frosty",
           "carrots":1}
snowman ["hat"] = "tophat"
snowman ["carrots"] = 2 
for k,v in snowman.items():
    print (f"{k}:{v}")
for k in snowman.values():
    print (k)
for v in snowman.values():
    print (v)

#Step 5
age = int(input("how old are you?"))
print (f"You were norn in {2026-age}.")
if age >= 16:
    print ("you can drive the sleigh")
elif age >=13 and age <= 15:
    print ("you can feed a reindeer")
else:
    print ("you can serve cookies")

#Step 6
size = 3
while size < 500:
    print (size)
    size = size*2
iceCubes = []
for i in range (1,11):
    iceCubes.append (i**3)
print (iceCubes)
print (sum(iceCubes))
print (min(iceCubes))

#step 7
def reindeer (job,name):
    print (f"My {job} reindeer is named {name}")

reindeer ("noseglowing", "rudolph")
reindeer  (name = "rudolph", job = "nose_glowing")
reindeer (name = "commit", job = "speedy" )

#Step 8
def hotCoco (cups, marshmallows = 10):
     return cups*marshmallows 

total = hotCoco (4)
print (f"we will use {total} marshmallows")
totalq = hotCoco (4,3)
print (f"we will use {totalq} marshmallows")

#Step 9 
def iseven (num):
    if num%2 == 0:
        return True
    else:
        return False 

for i in range (1,7):
    print (iseven(i))
    if iseven (i) == True:
        print ("everyone gets teh same")
    else:
        print ("someone will cry")

#step 10
def FormatName (first, last,middle = "")
    if middle == "":
        fullName = first + "" + last
        print (fullName.title ())
