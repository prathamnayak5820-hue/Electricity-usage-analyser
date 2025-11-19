print("Welcome to Electricity usage analyzer")


n =[]
count=0
m = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"] 

for i in range(1,13):
      p = int(input(f"Enter the units {i} :"))
      n.append(p)
maxi = n[0]
mini = n[0]

for i in n:
        if i > maxi:
            maxi = i
        if i < mini:
              mini = i
d = {}
for j,k in enumerate(n):
      d[m[j]] = n[j] 

maxi_month = " "
mini_month =" "

for month,units in d.items():
      if units == maxi:
            maxi_month = month

      if units == mini:
            mini_month = month

print(f"{maxi_month} has highest unit of {maxi} ")
print(f"{mini_month} has lowest unit of {mini} ")
 
for e in n:
      count += e
b = count / len(n)
print(f"Total unit consumed this year is {b}")


