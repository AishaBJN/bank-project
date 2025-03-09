import csv  
     
with open('bank_data.csv', mode ='w+')as file:       
   csvFile = csv.writer(file)   
   csvFile.writerow([
      "first_name",
      "last_name",
      "password",
      " balance_chiking",
      "balance_saving"
  ]) 


