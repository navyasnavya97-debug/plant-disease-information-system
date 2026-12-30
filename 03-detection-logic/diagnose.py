DISEASE_RULES = {
    "yellow leaves": "Tomato Early Blight",
    "concentric rings": "Tomato Early Blight",
    "water-soaked lesions": "Potato Late Blight",
    "white mold": "Potato Late Blight",
    "diamond lesions": "Rice Blast",
    "orange-brown pustules": "Wheat Leaf Rust",
    "powdery": "Cucumber Powdery Mildew",
    "scabby": "Apple Apple Scab",
    "cigar-shaped": "Corn Northern Leaf Blight",
    "vascular strands": "Banana Panama Disease",
    "water-soaked spots": "Chili Bacterial Leaf Spot"
}

def identify_disease(symptom: str) -> str:
    cleaned = symptom.strip().lower()
    for key, disease in DISEASE_RULES.items():
        if key in cleaned:
            return f"Possible match: {disease}"
    return "No exact match found. Consult an agricultural specialist."

if __name__ == "__main__":
    query = input("Enter observed plant symptom: ")
    print(identify_disease(query))
