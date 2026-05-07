from pyscript import document

# Class named Classmate
class Classmate:

    # Correct constructor
    def __init__(self, name, section, subject):
        self.name = name
        self.section = section
        self.subject = subject

    # Method introduce()
    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.subject}."


# Create classmates
c1 = Classmate("Caleb Malapitan", "Grade 10", "NONE")
c2 = Classmate("Heleina Laconsay", "Grade 10", "English")
c3 = Classmate("Matthew Mendoza", "Grade 10", "Math")
c4 = Classmate("Antonio David", "Grade 10", "Social Studies")
c5 = Classmate("Jazmar Chan", "Grade 10", "Science")

# Store classmates in a list
classmates = [c1, c2, c3, c4, c5]


# Add classmate function
def add(event):

    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    # Create new object
    c = Classmate(name, section, subject)

    classmates.append(c)

    document.getElementById("output").innerHTML = "Classmate added successfully!"


# Show classmates function
def show(event):

    container = document.getElementById("output")

    container.innerHTML = ""

    for c in classmates:

        container.innerHTML += f"""
        <div style='margin:10px; padding:10px; background:white; border-radius:10px;'>
            {c.introduce()}
        </div>
        """