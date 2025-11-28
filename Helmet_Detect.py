import os
from azure.cognitiveservices.vision.customvision.prediction import CustomVisionPredictionClient
from msrest.authentication import ApiKeyCredentials
from dotenv import load_dotenv

#Loading environemt variables
load_dotenv()
prediction_key = os.getenv("PREDICTION_KEY")
endpoint = os.getenv("PREDICTION_ENDPOINT")
project_id = os.getenv("PROJECT_ID")
published_model_name = os.getenv("PUBLISHED_MODEL_NAME")

#Authenticating client
credentials = ApiKeyCredentials(in_headers={"Prediction-key": prediction_key})
predictor = CustomVisionPredictionClient(endpoint, credentials)

#Reading Image
with open(r"C:\Users\saini\Downloads\trainingimages\worker2.jpg", "rb") as image_data:
    results = predictor.detect_image(project_id, published_model_name, image_data)

#Predictions logic
helmet_detected = False
for prediction in results.predictions:
    
    if prediction.tag_name.lower() == "helmet" and prediction.probability > 0.5:
        helmet_detected = True

#Printing final results
if helmet_detected:
    print("Helmet detected")
else:
    print("No helmet detected ")
