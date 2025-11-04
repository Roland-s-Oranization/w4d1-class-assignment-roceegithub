#Roland Carlisle
#Family Tree Database
#Dictionaries can be complex. The idea of key value pairs is easily comprehendible, however, the notion of using lists to create keys or using dict comprehension is complex. List appear simple initially, but list can include any data type, including other list, and dictionaries can be included in the list. Understanding the implications, and the best use of operations on these mutable objects will take practice.Recalling what data types are immutable vs mutable is very important noting what objects can include immutable vs mutable is critical in understanding particular objects. I would like to understand how using a database management system such as SQlite, MongoDB, or PostgreSQL is required vs using a list and dictionary.  I currently don't know the advantages, or disadvantages of either or when a DBMS is required vs when I can use dictionaries encapsulated in a list. Therefore, I am not certain when I would utilize the list in conjunction with the dictionary, but I am certain I will regularly use list to iterate through choices of data. I typically like to try to use pseudocode in my mind to guide me and then utilize what I know to correct the errors. I could not even think where to begin or the best method because I am still don't grasp the concepts and operations completely because mutable objects are complex to me due to all the implications and methods. For instance, the variable is not to the left when updating a dictionary value. 

family_tree = []

def additem():
  family_member = {}
  family_member["first_name"] = input("Enter first name:")
  family_member["last_name"] = input("Enter last name:")
  family_member["phone"] = input("Enter phone number:")
  family_tree.append(family_member)
  return family_member

additem()

print(family_tree)

with open("W4D1.txt", "w") as file:
  file.write(str(family_tree))

#Update database

update_name = input("Would you like to update your name Y/N? ")

def update():
  if update_name == "Y":
    name_to_update = input("Update first name:")
  for member in family_tree:
    if member["first_name"] == name_to_update:
      new_first_name = input("Enter new first name:")
      member["fist_name"] = new_first_name
      print("Updated")
      return
      
update()
    
#Remove item from list

delete_item= input("Would you like to delete an item? Y/N:")

def remove_item():
  family_tree.remove(family_tree[0])

if delete_item == "Y":
  remove_item()

print(family_tree)

  




















# family_tree = [{
#   "first_name": "Roland",
#   "last_name": "Carlisle",
#   "street_number": "123",
#   "street_name": "Main",
#   "unit": "1A",
#   "city": "America City",
#   "state": "Georgia", 
#   "postal_code": "32401",
#   "country": "United States",
#   "email": "family@gmail.com",
#   "phone": "123-123-3333"
# }]


# family_keys = family_tree.keys()

# print(family_keys) 




