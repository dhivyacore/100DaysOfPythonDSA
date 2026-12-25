a = [12,5,18,7,18,15,12]
a = list(set(a))
a.sort()
if len(a) < 2:
  print(None)
else:
  print(a[-2])
