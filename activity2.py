amount = int(input("Enter the amount: "))
hundreds=amount//100
fiftys= (amount%100)//50
tens= ((amount%100)%50)//10
print ("The denominators are: ")
print ("100s", hundreds)
print ("50s", fiftys)
print ("10s", tens)