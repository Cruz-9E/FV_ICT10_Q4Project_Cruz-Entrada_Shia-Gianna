from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt
import logging

# Prevent matplotlib logging from cluttering the console
logging.getLogger('matplotlib').setLevel(logging.ERROR)

# Start with 0s so the graph is complete on load
days = np.array(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'])
absences = np.zeros(5) 

def update_chart(event):
    day_dropdown = document.getElementById("day_select")
    value_input = document.getElementById("absences")
    
    # Process input only if a button was clicked (event is not None)
    if event is not None:
        input_text = value_input.value.strip()
        if input_text:
            try:
                idx = int(day_dropdown.value)
                absences[idx] = float(input_text)
                # Clear input field after adding
                value_input.value = ""
            except ValueError:
                pass

    # Generate graph
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(days, absences, marker='o', linestyle='-', color='#4a90e2', linewidth=2, markersize=8)
    
    ax.set_title("Weekly Attendance (Absences)", fontsize=12, fontweight='bold')
    ax.set_ylabel("Number of Absences")
    ax.set_ylim(-0.2, 10) 
    ax.grid(True, linestyle='--', alpha=0.6)
    
    # tight_layout makes sure that the graph doesn't get cut off on smaller screens
    plt.tight_layout()
    
    output_div = document.getElementById("output")   
    output_div.innerHTML = ""
    
    # Render the figure to the targeted div
    display(fig, target="output")

# Show the full graph immediately on page load
update_chart(None)