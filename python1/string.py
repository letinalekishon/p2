#TASK1 

#Clean up the following variable to give the clean version in lower case. Using inbuilt methods in the str class 
#name = “  JOHn  .“ to “john”

name = "  JOHn  ."
clean_name = name.strip().replace(".", "").lower()
print(clean_name)


#Slice the below string to get you the resulting sentence:
#sentence_one = “The Dog Breed is German Shepherd” only display “Breed is German”

sentence_one = "The Dog Breed is German Shepherd"
result = sentence_one[8:22]
print(result)


#sentence_two = “Defeats for the Clinton forces, this was her moment of triumph” only display “Clinton forces”

sentence_two = "Defeats for the Clinton forces, this was her moment of triumph"
result = sentence_two[16:31]
print(result)


#Split the below sentence using a semicolon i.e ; And display length of the result. 
#“The lazy dog; ran so fast; it hit the wall.” 

text = "The lazy dog; ran so fast; it hit the wall."
p1 = text.split(";")
print(p1)
print(len(p1))


#first_name="  Joh.n"  last_name="   Do,e" Clean up and display Full name i.e John Doe

first_name = "  Joh.n"
last_name = "   Do,e"
clean_first = first_name.strip().replace(".", "")
clean_last = last_name.strip().replace(",", "")
full_name = clean_first + " " + clean_last
print(full_name)

#Having the string r = '["E","W","C"]' #Manipulate it to display EWC

r = '["E","W","C"]'
clean_r = r.replace('[', '').replace(']', '').replace('"', '').replace(',', '')
print(clean_r)
