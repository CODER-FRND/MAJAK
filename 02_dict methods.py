d={}#empty dict
marks={                     #{} denotes dictionary
    "apurv":100,
    "HARRY":56,
    "LIST" :[12,56,23],
     9:"lajawab"
}
print(marks.keys())
print(marks.items())
print(marks.values())
print(len(marks))
marks.pop("apurv") 
z=marks.popitem() # removes last added thing in dict
print(z)
marks.update({"HARRY":55,"renuka":77})#existing things will be updated and new thinks will be added in the dicrionary 
print(marks)
print(marks.get("apurv7"))#prints none if not present
# print(marks["apurv7"])#prints error