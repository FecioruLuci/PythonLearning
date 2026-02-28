playing = True
while playing:
    q = input("In ce vrei sa transformi? kg sau lbs? \n")
    if q == "lbs":
        kg = int(input("Cate kg ai? \n"))
        lbs = kg * 10
        print(f"Inseamna ca tu ai {lbs} lbs")
    elif q == "kg":
        lbs = int(input("Cate lbs ai ? \n"))
        kg = lbs / 10
        print(f"Inseamna ca tu ai atatea {kg} kgs")
    else:
        print("Ati iesit din program...")
        playing = False