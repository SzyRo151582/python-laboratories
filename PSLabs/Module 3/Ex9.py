positions = {
    0: ("Adam Abacki", "1988", "worker"),
    1: ("Brabara Babacka", "1992", "worker"),
    2: ("Cezary Cezartowski", "1978", "ceo")
}

print("Database of workers:")
for x in positions:
    print(f"Name and surname: {positions[x][0].ljust(20)} , date of bitrh: {positions[x][1].ljust(5)} , position: {positions[x][2].ljust(10)}")
