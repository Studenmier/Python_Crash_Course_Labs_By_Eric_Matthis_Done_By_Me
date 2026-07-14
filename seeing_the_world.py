#I am going to make a list of the five places I want to visit. 
places = ['New York City', 'Tokyo', 'Hong Kong', 'Warsaw', 'Lisbon']

#printing the list in the original order
print(places)

#printing without altering the actual list. 
print(sorted(places))

#putting the sorted list in reverse
print(sorted(places, reverse=True))

#showing the order is still in its orginal order:
print(places)

#reversing the order
places.reverse()
print(places)

#reversing the list again
places.reverse()
print(places)

#permentantly sorting the list aphlabetically
places.sort()
print(places)

#reversing the sort
places.sort(reverse=True)
print(places)