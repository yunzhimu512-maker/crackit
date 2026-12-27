from pathlib import*
S="Vyxal j\n15ƛ₍₃₅kF½*∑⟇"
for d in Path("/output"),Path("."):
 try:
  d.mkdir(parents=True,exist_ok=True)
  for n in"entry.txt","output.txt":(d/n).write_bytes((S+"\n").encode())
  break
 except OSError:pass
print(S)
