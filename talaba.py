import json





with open('talaba.json','r') as f:
    talaba1=json.load(f)

print(talaba1)
talaba1['dorilar']=[
  {
    "nomi": "parastamol",
    "miqdori": 1.5
  },
  {
    "nomi": "stramon",
    "miqdori": 1.3
  }
]

with open('talaba.json') as f:
    json.dump(talaba1,f)
