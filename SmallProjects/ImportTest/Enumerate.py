#Have you ever been frustrated in choosing an index?
#Looping through a list/variable is convenient, yet losing access to the index(i) means it isnt worth it...
#The enumerate function allows you to have both the cake and eat it too! :))

funds = ['FSCRX', 'TRBCX', 'DODGX']

for i, fund in enumerate(funds, start=1):
    print(f"Fund #{i}: {fund}")

# Output:
# Fund #1: FSCRX
# Fund #2: TRBCX
# Fund #3: DODGX
