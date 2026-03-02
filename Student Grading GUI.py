import tkinter
import tkinter.messagebox

screen = tkinter.Tk()
screen.geometry("600x600")
screen.title("Student Grading")


studentDetails = {}
grade = ""
def calc():
    global grade
    mathMarks = int(mathEntry.get())
    scienceMarks = int(scienceEntry.get())
    englishMarks = int(englishEntry.get())
    totalMarks = mathMarks + scienceMarks + englishMarks
    averageMarks = totalMarks / 3
    if averageMarks >= 90 :
        grade = "A"
    elif averageMarks >= 75 :
        grade = "B"
    elif averageMarks >= 60 :
        grade = "C"
    elif averageMarks >= 50 :
        grade = "D"
    elif averageMarks >= 40 :
        grade = "E"
    else :
        grade = "F"

def save():
    name = nameEntry.get()
    roll = rollEntry.get()
    mathMarks = int(mathEntry.get())
    scienceMarks = int(scienceEntry.get())
    englishMarks = int(englishEntry.get())
    totalMarks = mathMarks + scienceMarks + englishMarks
    averageMarks = totalMarks / 3
    studentDetails[name] = [roll,averageMarks,grade]
    for key in studentDetails.keys():
        listbox.insert(tkinter.END,key)

def show(event):
    index = listbox.curselection()
    name = listbox.get(index)
    studentInformation = studentDetails.get(name)
    rollNumber = studentInformation[0]
    averageMarks = studentInformation[1]
    grade = studentInformation[2]
    message = f"Student Name: {name}\n Roll Number: {rollNumber}\n Average Marks: {averageMarks}\n Grade: {grade}"
    tkinter.messagebox.showinfo("Student Details",message)

studentTitle = tkinter.Label(text="Student Grading System")
nameLabel = tkinter.Label(text="Name:")
rollLabel = tkinter.Label(text="Roll Number:")
mathLabel = tkinter.Label(text="Math Marks:")
scienceLabel = tkinter.Label(text="Science Marks:")
englishLabel = tkinter.Label(text="English Marks:")
nameEntry = tkinter.Entry()
rollEntry = tkinter.Entry()
mathEntry = tkinter.Entry()
scienceEntry = tkinter.Entry()
englishEntry = tkinter.Entry()
calculateButton = tkinter.Button(text="Calculate Grade",bg="blue",command=calc)
saveButton = tkinter.Button(text="Save Student",bg="green",command=save)
listbox = tkinter.Listbox(width=30,height=30)

listbox.bind("<<ListboxSelect>>",show)

studentTitle.place(x=200,y=10)
nameLabel.place(x=100,y=100)
rollLabel.place(x=100,y=120)
mathLabel.place(x=100,y=140)
scienceLabel.place(x=100,y=160)
englishLabel.place(x=100,y=180)
nameEntry.place(x=200,y=100)
rollEntry.place(x=200,y=120)
mathEntry.place(x=200,y=140)
scienceEntry.place(x=200,y=160)
englishEntry.place(x=200,y=180)
calculateButton.place(x=200,y=250)
saveButton.place(x=200,y=300)
listbox.place(x=100,y=350)


screen.mainloop()
