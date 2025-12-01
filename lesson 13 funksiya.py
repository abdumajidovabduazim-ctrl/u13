radius = int(input("Radiusini kiriting "))

def get_radius(r):
    deametr = r * 2
    peremetr = r * 3.14
    yuzi = (r * 3.14) * 2
    l = {
        "diametri":deametr,
        "perimetri":peremetr,
        "yuzi":yuzi,
    }
    return l

print(get_radius(radius))

