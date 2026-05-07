from pyscript import document

gallery_data = [
    {"name": "Pasig River Clean Up", "caption": "Coastal Clean-up Drive", "image": "img1.jpg"},
    {"name": "Slam Dunkers", "caption": "Food Fair 2025", "image": "img2.jpg"},
    {"name": "Red Bulldogs", "caption": "Intramurals Fun", "image": "img3.jpg"},
    {"name": "JCO 2025", "caption": "Camping Fun", "image": "img4.jpg"},
    {"name": "Sabayang Pagbigkas 2025", "caption": "Theater Showcase", "image": "img5.jpeg"},
    {"name": "Band Exhibition", "caption": "Marching Band Graduation Performance", "image": "img6.jpeg"},
    {"name": "Peace Congress 2026", "caption": "Awarding Ceremony", "image": "img7.png"},
    {"name": "Class Christmas Party 2025", "caption": "Minions Themed Christmas Party", "image": "img8.jpeg"}
]

def render_gallery():
    gallery_container = document.querySelector("#gallery-grid")
    gallery_container.innerHTML = ""
    
    # Loop to generate the cards
    for item in gallery_data:
        card = f"""
        <div class="col-12 col-md-6 col-lg-3">
            <div class="photo-card">
                <img src="{item['image']}" class="photo-img" alt="e">
                <div class="photo-info">
                    <div class="photo-name">{item['name']}</div>
                    <div class="photo-caption">{item['caption']}</div>
                </div>
            </div>
        </div>
        """
        gallery_container.innerHTML += card

# Run the render function
render_gallery()