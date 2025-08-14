import pickle

class Scores():
    def __init__(self):
        self.name = ""
        self.english = 0
        self.maths = 0
        self.science = 0

allScores = [Scores() for x in range (4)]

for x in range (4):
    allScores[x].name = input(f"Please enter the name of Student {x+1}: ")
    allScores[x].english = int(input(f"Please enter an english score for student {x+1}: "))
    allScores[x].maths = int(input(f"Please enter a maths score for student {x+1}: "))
    allScores[x].science = int(input(f"Please enter a science score for student {x+1}: "))

def save_class_records(array_name, file_name):
    binary_file = open(file_name, "wb")
    pickle.dump(len(array_name), binary_file)
    for item in array_name:
        pickle.dump(item, binary_file)
    binary_file.close()

save_class_records(allScores, 'class_array.dat')


def load_class_records_one(array_name, file_name):
    array_name.clear()
    with open(file_name, "rb") as binary_file:
        num_records = pickle.load(binary_file)
        for x in range(num_records):
            temp = pickle.load(binary_file)
            array_name.append(temp)

load_class_records_one(allScores, 'class_array.dat')

for student in allScores:
    print(student.name, student.english, student.maths, student.science)

def load_class_records(file_name):
    with open(file_name, "rb") as binary_file:
        length = pickle.load(binary_file)
        data = [pickle.load(binary_file) for _ in range(length)]
    return data

# Test loading
records = load_class_records('class_array.dat')
for student in records:
    print(student.name, student.english, student.maths, student.science)