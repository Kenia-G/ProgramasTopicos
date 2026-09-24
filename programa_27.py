# imprimir una L de asteriscos invertida de cierta altura

altura = int(input())

print("*"*altura)
for _  in range(altura-1):
    print(" "*(altura-1), end = "")
    print("*")

# no me dio resultado