import pandas as pd
import joblib
from pathlib import Path

#Locate the PROJECT DIRECTORY
BASE_DIR = Path(__file__).resolve().parent.parent

#Load saved artifact
MODEL_PATH = BASE_DIR/'models'/'student_performance_model.pkl'
PREPROCESSOR_PATH = BASE_DIR/'models'/'preprocessing_pipeline.pkl'

def load_artifacts():
	model = joblib.load(MODEL_PATH)
	preprocessor = joblib.load(PREPROCESSOR_PATH)
	return model,preprocessor

def predict_student_performance(student_data):
	#Load Trained Model and Preprocessor
	model,preprocessor = load_artifacts()

	#Convert User input into a data frame
	input_df = pd.DataFrame(
		[student_data],
		columns=preprocessor.feature_names_in_
	)

	#Apply the same Preprocessing used during training
	processed_input = preprocessor.transform(input_df)

	#Predict the final grade 
	prediction = model.predict(processed_input)

	return float(prediction[0])
