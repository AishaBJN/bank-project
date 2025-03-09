import csv  
     
with open('bank_data.csv', mode ='r')as file:       
  csvFile = csv.reader(file)   
  for lines in csvFile:  
        print(lines)  