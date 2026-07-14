# My practice list
guest_list = ['washington', 'ulysses', 'abraham']

# my list variables
president_16 = guest_list[2]
president_1 = guest_list[0]
president_18 = guest_list[1]
print(guest_list)

#Messages with the list variables embedded in the print statement

print("\nGood evening" ,president_1.title(), "I would like to cordially invite you to dinner to the White House")
print("Good evening" ,president_18.title(), "is respectfully invited to dinner at the White House")
print(f"Good evening {president_16.title()} you are most invited to dinner at the White House.")

# Ulysses can't make it anymore, have to remove him from the list and add a replacement

guest_list.remove('ulysses')
print(guest_list)
guest_list.append('obama')
president_44 = guest_list[2]
print(f'Very Good Evening President {guest_list[2].title()} and the president assocaition invites you to dinner at the White House')

#print("President Ulysses could no longer attend the event, in his place President Obama has been respectfully invited to attend the dinner")

#print(guest_list)

guest_list.insert(0, 'Eisenhower')
guest_list.insert(3, 'Trump')
guest_list.append('Biden')

print(f"Please attend this dinner in the presidents' honor President {guest_list[0]}, very respectfully,")
print(f"You are invited most defintely to a dinner President {guest_list[3]}")
print(f"President {guest_list[5]} you are invited to the White House dinner.")

print("We have found a bigger table, thus more people are expected to attend.")
print(guest_list)

#using len on the guest list.
len(guest_list)