from ultralytics import YOLO

# Load YOLO model once
model = YOLO("yolov8n.pt")

# Map YOLO labels to your product categories
LABEL_MAP = {
    "shirt": "shirt",
    "t-shirt": "tshirt",
    "tshirt": "tshirt",
    "jeans": "jeans",
    "pants": "trouser",
    "trousers": "trouser",
    "dress": "dress",
    "skirt": "skirt",
    "handbag": "bag",
    "backpack": "bag",
    "bag": "bag",
    "shoe": "shoe",
    "sneaker": "shoe",
    "heels": "shoe",
    "kurta": "kurta",
    "kurti": "kurta",
    "top": "top"
}

def detect_outfit_components(image_path):
    results = model(image_path)

    detected = set()

    for box in results[0].boxes:
        label = results[0].names[int(box.cls)].lower()

        # If label exists in category map → add
        for key in LABEL_MAP:
            if key in label:
                detected.add(LABEL_MAP[key])

    return list(detected)
