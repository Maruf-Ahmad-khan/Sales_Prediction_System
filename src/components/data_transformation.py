import sys 
from dataclasses import dataclass
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from src.exception import CustomException
from src.logger import logging
import os
from src.utils import save_object
from sklearn.base import BaseEstimator, TransformerMixin


# ================= CUSTOM OUTLIER HANDLER =====================
class OutlierCapper(BaseEstimator, TransformerMixin):

    def __init__(self, factor=1.5):
        self.factor = factor

    def fit(self, X, y=None):
        self.Q1 = np.percentile(X, 25, axis=0)
        self.Q3 = np.percentile(X, 75, axis=0)
        self.IQR = self.Q3 - self.Q1

        self.lower_bound = self.Q1 - (self.factor * self.IQR)
        self.upper_bound = self.Q3 + (self.factor * self.IQR)

        return self

    def transform(self, X):
        X_capped = np.clip(X, self.lower_bound, self.upper_bound)
        return X_capped


# ================= CONFIG CLASS =====================
@dataclass
class DataTransformationConfig:
    preprocessor_obj_file_path = os.path.join('artifacts', 'preprocessor.pkl')


# ================= MAIN CLASS =====================
class DataTransformation:
    def __init__(self):
        self.data_transformation_config = DataTransformationConfig()
          
    def get_data_transformation_object(self):
        try:
            logging.info("Data Transformation initiated for Advertising Dataset")

            # Numerical Columns in Advertising.csv
            numerical_cols = ['TV', 'radio', 'newspaper']

            logging.info("Pipeline initiated")

            # Numerical Pipeline
            num_pipeline = Pipeline(
                steps=[
                    ('imputer', SimpleImputer(strategy='median')),
                    ('outlier_cap', OutlierCapper(factor=1.5)),
                    ('scaler', StandardScaler())
                ]
            )

            preprocessor = ColumnTransformer(
                transformers=[
                    ('num_pipeline', num_pipeline, numerical_cols)
                ]
            )

            logging.info("Pipeline completed successfully")

            return preprocessor

        except Exception as e:
            logging.info("Error in Data Transformation Object")
            raise CustomException(e, sys)
          
          
    def initiate_data_transformation(self, train_path, test_path):
        try:
            # Reading train and test data
            train_df = pd.read_csv(train_path)
            test_df = pd.read_csv(test_path)
               
            logging.info("Read train and test data completed")
            logging.info(f"Train DataFrame Head: \n{train_df.head().to_string()}")
            logging.info(f"Test DataFrame Head : \n{test_df.head().to_string()}")
               
            logging.info("Obtaining Preprocessing object")
            preprocessing_obj = self.get_data_transformation_object()
               
            target_column_name = 'sales'
               
            input_feature_train_df = train_df.drop(columns=[target_column_name], axis=1)
            target_feature_train_df = train_df[target_column_name]
               
            input_feature_test_df = test_df.drop(columns=[target_column_name], axis=1)
            target_feature_test_df = test_df[target_column_name]
               
            # Transforming using preprocessing object
            input_feature_train_arr = preprocessing_obj.fit_transform(input_feature_train_df)
            input_feature_test_arr = preprocessing_obj.transform(input_feature_test_df)
               
            logging.info("Applied preprocessing object on training and testing datasets.")
               
            train_arr = np.c_[input_feature_train_arr, np.array(target_feature_train_df)]
            test_arr = np.c_[input_feature_test_arr, np.array(target_feature_test_df)]
               
            save_object(
                file_path=self.data_transformation_config.preprocessor_obj_file_path,
                obj=preprocessing_obj
            )
               
            logging.info('Preprocessor pickle file saved')
               
            return (
                train_arr,
                test_arr,
                self.data_transformation_config.preprocessor_obj_file_path,
            )
               
        except Exception as e:
            logging.info("Exception occurred in initiate_data_transformation")
            raise CustomException(e, sys)
