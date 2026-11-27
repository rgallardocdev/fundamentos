print(f"")

texto = "primero python"

print(f"upper(): {texto.upper()}")
print(f"lower(): {texto.lower()}")
print(f"len(): {len(texto)})")
print(f"replace(o,@): {texto.replace('o','@')}")
print(f"letra 12: {texto[12]}")
print(f"find(py): {texto.find('py')}")
print(f"find(w): {texto.find('w')}")
print(f"starswith(p): {texto.startswith('p')}")
print(f"starswith(a): {texto.startswith('a')}")
print(f"endswith(p): {texto.endswith('p')}")
print(f"isdigit(): {texto.isdigit()}")
print(f"isalpha(): {texto.isalpha()}")
print(f"isalnum(): {texto.isalnum()}")
print(f"count(i): {texto.count('i')}")

parteTexto = texto[2:5]
print(f"texto[2:5]: {parteTexto}")
print(f"texto[2:5]:", texto[2:5])

for i in range(len(texto)):
    print(f"{texto[i]}")

print(f"")