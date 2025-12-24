import sys
import os
from src.exception import CustomException
from src.logger import logging
from src.utils import load_object
import pandas as pd

class PredictPipeline:
     def __init__(self):
          pass
     
     def predict(self, features):
          try:
               preprocessor_path = os.path.join('artifacts', 'preprocessor.pkl')
               model_path = os.path.join('artifacts', 'model.pkl')
               
               preprocessor = load_object(preprocessor_path)
               model = load_object(model_path)
               
               data_scaled = preprocessor.transform(features)
               
               pred = model.predict(data_scaled)
               return pred
               
          except Exception as e:
               logging.info("Exception occured in prediction")
               raise CustomException(e, sys)
          
class CustomData:
     
     def __init__(self,
                  TV : float,
                  radio : float,
                  newspaper : float,
                  ):
          
          self.TV = TV
          self.radio = radio
          self.newspaper = newspaper
          
          
          
     def get_data_as_dataframe(self):
          try:
               custom_data_input_dict = {
                    'TV': [self.TV],
                    'radio': [self.radio],
                    'newspaper': [self.newspaper],
                    
               }
               
               df = pd.DataFrame(custom_data_input_dict)
               logging.info("Data Frame Gathered")
               return df
          
          except Exception as e:
               logging.info("Exception Occured in prediction pipeline")
               raise CustomException(e, sys)
               
          
          
               