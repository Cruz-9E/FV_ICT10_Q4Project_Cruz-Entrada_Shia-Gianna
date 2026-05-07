from pyscript import document

class Classmate:
    def __init__(self, name, section, favorite_subject):
        # Attributes to store student information
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."

classmates_list = [
    Classmate("Gio", "Topaz", "Social Studies"),
    Classmate("Lucas", "Sapphire", "Science"),
    Classmate("Adrian", "Emerald", "Filipino"),
    Classmate("Jairo", "Ruby", "Mathematics"),
    Classmate("Gavin", "Jade", "English")
]

def add_classmate(e):
    # Access HTML elements
    name_new = document.querySelector("#name")
    section_new = document.querySelector("#section")
    subject_new = document.querySelector("#subject")

    # Only add if all fields are filled
    if name_new.value and section_new.value and subject_new.value:
        new_student = Classmate(name_new.value, section_new.value, subject_new.value)
        # Append to the list
        classmates_list.append(new_student)
        
        # Clear input fields
        name_new.value = ""
        section_new.value = ""
        subject_new.value = ""
        
        document.querySelector("#output-list").innerText = "Success: New classmate added to the list!"
    else:
        document.querySelector("#output-list").innerText = "Error: Please fill in all fields."

def show_list(event):
    display_text = ""
    
    # Use a loop to process every classmate object
    for student in classmates_list:
        # Call the method inside the class to list the students
        display_text += "• " + student.introduce() + "\n"
    
    document.querySelector("#output-list").innerText = display_text