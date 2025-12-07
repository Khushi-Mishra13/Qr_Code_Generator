import pandas as pd
import qrcode
import os
import time

try:
    data = pd.read_csv('data.csv')
except Exception as e :
    print("Error:Failed to read the data file")
    exit()

output_folder = "QrCodeImg"
if not os.path.exists("output_folder"):
    os.makedirs(output_folder)

Log_File = "performance_log.csv"
Log_records = []

for index, row in data.iterrows():
    name = row['name']
    link = row['link']
    start_time= time.time()
    status = "success"
    error_message = ""

   

    img = qrcode.make(link)

    filename = os.path.join(output_folder,f"{name}.png")
    img.save(filename)

    

    end_time = time.time()
    generating_time = round(end_time - start_time,4)

    Log_records.append({
        "name" : name,
        "link" : link,
        "Status" : status,
        "Generation_time" : generating_time,
        "error" : error_message
    })
log_df = pd.DataFrame(Log_records)
log_df.to_csv(Log_File, index=False)