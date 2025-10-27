#python methods

#.strip

month = "  jan"
text = month.strip()
print(text)

#rsrtip
month = "  jan  "
text = month.strip()
print(text)


#lsrtip
month = "  jan  "
text = month.strip()
print(text)

#.tittle
tittles = "the king"
text = tittles.title()
print(text)

#.index
tittles = "the king of the area we love"
text = tittles.index("we")
print(text)

#.find
name = "miles the wan tam"
tam =name.find("miles")
print(tam)

#.count
fruit = "banana"
text = fruit.count("a")
print(text)


#.endswith

text = "hey boiz"
sentences = text.endswith("boiz")
print(sentences)

#.startswith

text = "hey boiz"
sentences = text.startswith("boiz")
print(sentences)



#.split

masenge = "i ,love my, family members,"
text = masenge.split(",")
print(text)


#.join

masenge = "i ,love my, family members,"
text = masenge.join(",")
print(text)


#issupper
month = "  jan  "
text = month.isupper()
print(text)

#issupper
month = "  jan  "
text = month.islower()
print(text)


#formatted string


f_name = "miles"
l_name = "june"
print(f"{f_name} {l_name} is a student")