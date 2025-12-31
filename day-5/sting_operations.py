# converting the given string into upper case
my_Value1="Converting the given string into upper case"
result1=my_Value1.upper()
print(result1)
#converting th given string into lower case
my_Value2="Converting the given string into lower case"
result2=my_Value2.lower()
print(result2)
# using title method to the given string
my_Value1="Converting the given string into upper case"
my_Value2="Converting the given string into lower case"
result1=my_Value1.title()
result2=my_Value2.title()
print(result1)
print(result2)
#captilize the string
favourate_color="my favourate Color is White"
print(favourate_color.capitalize())
#Removing the spaces using the strip method
name=" ##  Quntam  is evolving  "
print(name.strip())
print(name.strip("##"))
#replacing the words in a string
subject="The QA plays a vital role in programming"
print(subject)
print(subject.replace("QA","Quntitative Ability"))
#finding the number of occurences of words in a string
_letter="Linux is an operating system,linux is widely used"
print(_letter.count("Linux"))
print(_letter.count("is"))
#spliting the given string
banks="SBI,ICICI,HDFC,UNION,CANARA"
print(banks.split())
print(type(banks))
banks='SBI,ICICI,HDFC,UNION,CANARA'
print(type(banks))
print(banks.replace("CANARA","IDBI"),banks.split(','))
print(type(banks))
#joining the strings using list
banks1=['sbi','canara','hdfc','union','canara']
print(type(banks1))
print(','.join(banks1))
print(type(banks1))
#using prefixes and suffixes in strings
url="https://strings.com"
domain_url=url.removeprefix("https://")
print(domain_url)
#using suffix method to remove the last part of the string
file_name="impact_of_ai_2025.pdf"
original=file_name.removesuffix(".pdf")
print(original)
#finding the letters  though index of a  particular string
fruit="An apple a day keeps the doctor away"
print(fruit[2])
print(fruit[7])
print(fruit[5])
print(fruit[0])
print(fruit[8])
print(fruit[-7])
print(fruit[-5])
print(fruit[0])
print(fruit[-1])
print(fruit[-6])
#concatination of strings
core=" python is core for ai"
subject=" it is also used in machine learning"
print("Importance of" + core + subject)
#printing a string multiple times
message="I Love Python"
rep5=message*5
print(rep5)










