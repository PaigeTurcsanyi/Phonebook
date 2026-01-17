#Phonebook
#Purpose : To keep a digital catalog of contact information
#Author: Paige Turcsanyi
#Date: January 2nd, 2025

# Setup the initial environment - import what you need to handle text-files
import os.path
from os.path import isfile
import time
from time import sleep

#Welcome screen, instructions
print("""\

 ____  _  _   __   __ _  ____  ____   __    __  __ _ 
(  _ \/ )( \ /  \ (  ( \(  __)(  _ \ /  \  /  \(  / )
 ) __/) __ ((  O )/    / ) _)  ) _ ((  O )(  O ))  ( 
(__)  \_)(_/ \__/ \_)__)(____)(____/ \__/  \__/(__\_)
""") ; sleep(1.0)
print("Welcome to Phonebook. For a list of commands type (h)elp. To exit the program, type (q)uit.") ; sleep(1.0)


#Functions

def newContact(firstName, lastName, phoneNumber, address, postalCode):
    
    '''Creates a contact with 5 pieces of information, appends information to each field type's list.'''
    
    #Adding inputted data to their respective lists:
    firstNlist.append(firstName) 
    lastNlist.append(lastName)
    phoneList.append(phoneNumber)
    addressList.append(address)
    postalCodeList.append(postalCode)
    print("Contact {} {} added.".format(firstName.capitalize(), lastName.capitalize())) #Lets the user know they have successfully
                                                                                        # added a contact, name capitalized.
def deleteContact(firstName, lastName):
    
    '''# Deletes a contact based on matching first and last name (assume unique)'''
    
    if firstName in firstNlist and lastName in lastNlist: #Searches for both a matching last anf first name
        index = firstNlist.index(firstName) #reads the index number
        #Deletes the data at found index in each list:
        del firstNlist[index]
        del lastNlist[index]
        del phoneList[index]
        del addressList[index]
        del postalCodeList[index]
        print("Contact {} {} deleted.".format(firstName.capitalize(), lastName.capitalize())) #Sucess message
    else:
        print("Contact {} {} not found.".format(firstName.capitalize(), lastName.capitalize())) #Error messsage when contact does not exist
    

def findContact(data, field):

    '''# takes in a first or last name, phone number or postal code in field one
# takes in 'first', 'last', 'phone', or 'postal' in field two
# searches based on the field selected and returns the data if found'''
    
    search_results = []
    for i in range(len(firstNlist)):
        if field == 'firstname' and data == firstNlist[i]:
            search_results.append(i)
        elif field == 'lastname' and data == lastNlist[i]:
            search_results.append(i)
        elif field == 'phonenumber' and data == phoneList[i]:
            search_results.append(i)
        elif field == 'postalcode' and data == postalCodeList[i]:
            search_results.append(i)
    return search_results

def updateContact(firstName, lastName, phoneNumber, address, postalCode):
    '''# Updates a contacts information, assuming the first name remains the same. All else can be edited.'''
    if firstName in firstNlist and lastName in lastNlist:
        index = firstNlist.index(firstName)
        phoneList[index] = phoneNumber
        addressList[index] = address
        postalCodeList[index] = postalCode
        print("Contact {} {} updated.".format(firstName.capitalize(), lastName.capitalize()))
    else:
        print("Contact {} {} not found.".format(firstName.capitalize(), lastName.capitalize()))

def listAll():
    
    '''# prints a list of all information for every contact'''
    
    sorted_indices = sorted(range(len(lastNlist)), key=lambda i: (lastNlist[i], firstNlist[i])) #sorts first by last name, then first name
    for i in sorted_indices:
        print(f"{firstNlist[i].capitalize()} {lastNlist[i].capitalize()}, {phoneList[i]}, {addressList[i]}, {postalCodeList[i]}") #capitalizes first and last name, prints out all information.

def listContacts(letter):
    
    '''#Lists every contact with a last name starting with the inputted letter'''
    
    for i in range(len(lastNlist)):
        if lastNlist[i].startswith(letter): #If an item in the last names list starts with the inputted letter, print all information at that index number.
            print(f"{firstNlist[i].capitalize()}, {lastNlist[i].capitalize()}, {phoneList[i]}, {addressList[i]}, {postalCodeList[i]}")

def quitProgram():
    
    '''Saves data into the text file, ends program'''
    
    with open('contacts.txt', 'w') as file:
        for i in range(len(firstNlist)):
            file.write(f"{firstNlist[i]}, {lastNlist[i]}, {phoneList[i]}, {addressList[i]}, {postalCodeList[i]}\n") #overwrites the information in the file to the temporarily stored information
        print('Contacts saved into Phonebook. Exiting program'); sleep(1.0)
        quit() #Ends the program

# Memory Requirements - Global Variables
firstNlist = []       
lastNlist = []        
phoneList  = []
addressList = []      
postalCodeList = []   

#Load pre-existing data
if os.path.isfile('contacts.txt'): #opens file if found in reading mode.
    with open('contacts.txt', 'r') as file:
        for line in file:
                first, last, phone, address, postal = line.replace(' ', '').strip().replace('-', '').split(',') #removes all spaces and splits at the commas, seperating the data into the lists.
                firstNlist.append(first)
                lastNlist.append(last)
                phoneList.append(phone)
                addressList.append(address)
                postalCodeList.append(postal)
else:
    # Create a new file in 'write' mode if it doesn't exist
    with open('contacts.txt', 'w') as file:
        pass  # Creates an empty file


# MAIN PROGRAM LOOP - evaluating the data variable unil user (q)uits.

while True:
    command = input('Enter a command ').replace(' ', '').replace(',', '').lower() #asks user to input a command, converts to lowercase and deletes spaces.
    if command == 'q' or command == 'quit':
        quitProgram() #ends program
        
    elif command == 'h' or command == 'help': #lists commands
        print("""
newContact - adds a new contact
deleteContact - deletes a contact
listAll - list all existing contacts
listContacts - list all contacts whose last names begin with the chosen letter
findContact - search for a contact
updateContact - updates a contact's information
(q)uit - saves changes and exits the program
""")
        
    elif command == 'newcontact': #asks for all information, removing spaces and converting to lowercase
        firstName = input('First name: ').replace(' ', '').replace(',', '').lower()
        lastName = input('Last name: ').replace(' ', '').replace(',', '').lower()
        phoneNumber = input('Phone number: ').replace(' ', '').replace(',', '').replace('-', '').lower()
        address = input('Address: ').replace(' ', '').replace(',', '').lower()
        postalCode = input('Postal code: ').replace(' ', '').replace(',', '').lower()
        newContact(firstName, lastName, phoneNumber, address, postalCode)
        
    elif command == 'deletecontact': #deletes a contact based off of first and last name
        firstName = input('First name: ').replace(' ', '').replace(',', '').lower()
        lastName = input('Last name: ').replace(' ', '').replace(',', '').lower()
        deleteContact(firstName, lastName)
        
    elif command == 'findcontact': #searches for a contact using chosen field
        field_search = True
        data_add = False #flag to prevent infinite loop
        while field_search == True:
            field = input('Choose which field to search by (first name, last name, phone number, postal code) ').replace(' ', '').lower()
            if field in ['firstname', 'lastname', 'phonenumber', 'postalcode']:
                data_add = True
                field_search = False
            else:
                print('Error. Field not found')
        
        while data_add == True: #personalized message based off field chosen
            if field == 'firstname':
                data = input('Enter first name: ')
                data_add = False
            elif field == 'lastname':
                data = input('Enter last name: ')
                data_add = False
            elif field == 'phonenumber':
                data = input('Enter phone number: ')
                data_add = False
            elif field == 'postalcode':
                data = input('Enter postal code: ')
                data_add = False
        findContact(data, field)
        
        search_results = findContact(data, field) #returned search results from the findContact function
        
        if not search_results:  #if list is returned empty, give message
            print('No contacts found.')
        else:
            for index in search_results: #prints the information found
                print(f"{firstNlist[index]} {lastNlist[index]}, {phoneList[index]}, {addressList[index]}, {postalCodeList[index]}")
        
    elif command == 'updatecontact': #Replaces contact's information
        firstName = input('First name: ').replace(' ', '').replace(',', '').lower()
        lastName = input('Last name: ').replace(' ', '').replace(',', '').lower()
        phoneNumber = input('Phone number: ').replace(' ', '').replace('-', '').replace(',', '').lower()
        address = input('Address: ').replace(' ', '').replace(',', '').lower()
        postalCode = input('Postal code: ').replace(' ', '').replace(',', '').lower()
        updateContact(firstName, lastName, phoneNumber, address, postalCode)
        
    elif command == 'listall': #lists all stored information
        listAll()
        
    elif command == 'listcontacts': #searches by letter, for last names.
        letter = input('Enter a letter to search by last name ').replace(' ', '').replace(',', '').lower()
        listContacts(letter)
    else:
        print('Invalid command. Type (h) for help.') #error message