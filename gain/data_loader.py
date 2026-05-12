
# Necessary packages
import numpy as np
from utils import binary_sampler
from keras.datasets import mnist
import pandas as pd


def data_loader (data_name, miss_rate):
  '''Loads datasets and introduce missingness.
  
  Args:
    - data_name: letter, spam, or mnist
    - miss_rate: the probability of missing components
    
  Returns:
    data_x: original data
    miss_data_x: data with missing values
    data_m: indicator matrix for missing components
  '''
  
  # Load data
  if data_name in ['letter', 'spam']:
    df = pd.read_csv('noise/miss/miss_0.2.csv')
    df_numeric = df.select_dtypes(include=np.number)
    df_numeric = df_numeric.sort_values('ID')
    data_x = df_numeric.to_numpy()

    """ df_ref = pd.read_csv('final.csv')
    df_ref_numeric = df_ref.select_dtypes(include=np.number)    
    df_ref_numeric = df_ref_numeric.sort_values('ID')
    data_x = df_ref_numeric.to_numpy() """
    #data_x = np.loadtxt('final.csv', delimiter=",", skiprows=1)
    
  elif data_name == 'mnist':
    (data_x, _), _ = mnist.load_data()
    data_x = np.reshape(np.asarray(data_x), [60000, 28*28]).astype(float)

  # Parameters
  no, dim = data_x.shape
  
  # Introduce missing data
  data_m = binary_sampler(1-miss_rate, no, dim)
  miss_data_x=data_x.copy()
  miss_data_x[data_m == 0] = np.nan
      
  print(data_m)
  return data_x, miss_data_x, data_m