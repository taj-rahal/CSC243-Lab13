
try:
  with open("snacks.txt","r") as file:
    sold={}
    kinds={}
    valid=[]
    for line in file:
        name,item,amount=line.strip().split(",")
        try:
          amount=int(amount)
        except ValueError:
            continue
        valid.append((name,item,amount))     
        sold[name]=amount
        if item not in kinds:
            kinds[item]=[]
        if name not in kinds[item]:
            kinds[item].append(name)
except FileNotFoundError:
    print("File not found.")
    
print(len(valid))
print(f"Sold: {sold}")
print(f"Kinds: {kinds}")
print(len(kinds["chips"]))

with open("snacks.txt","r") as file:
    for name,item,amount in valid:
            if amount>=3:
                print(name+"\n")
        



        
    
        
    