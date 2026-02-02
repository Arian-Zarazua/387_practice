import pandas as pd
import numpy as np
import pyreadr 

traffic_data = pyreadr.read_r("Z:/QAC/qac201/Studies and Codebooks/TrafficStop/Data/2022/traffic_stops_2022.RData")

print(traffic_data.keys())

df = traffic_data['traffic_stops_2022']
print(df.head())