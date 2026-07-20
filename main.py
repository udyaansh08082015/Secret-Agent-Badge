#We are using Data Types,typecasting,user input and string operations.
name= input("Enter your name agent!")
gadget=input("what is your favourite gadget?")

#taking details
agent_number = 7
speed_rating = 18.63
mission_count = 514
height = 1.83
is_active = True

print("name:", name ,"-> type:",type(name) )
print("gadget:",gadget,"-> type:",type(gadget))
print("agent number",agent_number,"-> type:",type(agent_number) )

agent_number_text = str(agent_number)

print("agent number as text",agent_number_text,"-> type:",type(agent_number_text) )

first_three= name[0:3]
last_letter= name[-1:]
code_name = first_three + last_letter
print("First three letters of name:",first_three)
print("Last letter of name:",last_letter)
print("Secret code name:",code_name)

reversed_gadget =gadget [::-1]
print("Reversed Gadget Name",reversed_gadget)

badge_line1= "Agent"+ code_name.upper()
badge_line2= "ID" + agent_number_text + "| Missions" + str(mission_count)


print("")
print("===== Secret Agent Badge =====")
print(badge_line1)
print(badge_line2)
print("========================================")