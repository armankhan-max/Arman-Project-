import glob as _g
F = "stock/fsa_c/"
M = "/home/user/Arman-Project-/mailtrain/stock/fsa_c/"
G = "/home/user/Arman-Project-/giant/stock/fsa_c/"
FM = "stock/films/"
PL = FM + "plow.mp4"; WF = FM + "wheatfarmer.mp4"; BF = FM + "back_to_the_farm.mp4"

def I(p, crop=None, move=None):
    d = {"img": p}
    if crop: d["crop"] = crop
    if move: d["move"] = move
    return d
def V(f, t0, t1, crop=None):
    d = {"vid": f, "t": t0, "t1": t1}
    if crop: d["crop"] = crop
    return d
def A(*pats):
    out = []
    for pat in pats:
        out += [I(p) for p in sorted(_g.glob("ai/" + pat + "_*.png")) + sorted(_g.glob("comp/" + pat + "_*.png"))]
    return out
def FS(*n): return [I(F + x + ".jpg") for x in n]
def MS(*n): return [I(M + x + ".jpg") for x in n]
def GS(*n): return [I(G + x + ".jpg") for x in n]
P = {}
def add(name, *items):
    lst = P.setdefault(name, [])
    for it in items: lst.extend(it if isinstance(it, list) else [it])

add("wheat", A("wheat"), MS("wheat2_00", "wheat2_01", "wheat2_05", "wheat2_06", "wheat2_08", "wheat2_09", "wheat2_10", "wheat3_00", "wheat3_08", "wheat3_11", "combine_14", "combine_15"), V(WF, 244, 258), V(WF, 420, 440), V(WF, 444, 470), V(PL, 860, 900))
add("wheat_dawn", A("wheat_dawn", "wheat"), MS("plains_00", "plains_03"), V(PL, 212, 226))
add("hill", A("hill"), FS("hill_00", "hill_06", "hill_07", "cut_00"))
add("farmhouse", A("farmhouse", "night_farm"), MS("farmhouse_00", "farmhouse_01", "farmwife_17"), GS("nebfamily_04", "nebfamily_08", "nebraska_12"), V(BF, 160, 176))
add("thomas", A("thomas"), MS("farmer2_09", "farmer2_19", "farmer_01", "farmer_14"), V(PL, 444, 462))
add("mary", A("mary"), MS("farmwife_02", "farmwife_09", "farmwife_16"), GS("nebfarmer_02"))
add("mary_writing", A("mary_writing"), GS("girl_26", "diary_05"), MS("letters_09", "letters_17", "letters_23"))
add("map", A("map"))
add("engineer", A("engineer"), FS("engineer_00"))
add("fieldbook", A("fieldbook"))
add("survey", A("survey"), FS("roadcrew_16"))
add("steamshovel", A("steamshovel"), MS("steamshovel_01", "steamshovel_02", "steamshovel_06", "steamshovel_07", "steamshovel_13", "steamshovel_17", "steamshovel_18", "steamshovel_19"), FS("grader_02"))
add("roadcut", A("roadcut"), MS("excavation_00", "excavation_02", "excavation_04", "excavation_05", "excavation_06"), FS("roadcrew_06", "roadcrew_07"))
add("crew", A("crew"), FS("roadcrew_00", "roadcrew_05", "roadcrew_10", "roadcrew_08", "roadcrew_20"), MS("shovel_01", "shovel_02"))
add("depth_chart", A("roadcut", "steamshovel", "hill"))
add("stone_wall", A("stone_wall"))
add("chamber", A("chamber"))
add("giant_woman", A("giant_woman", "thumb"))
add("giant_woman2", A("giant_woman2"))
add("giant_arms", A("giant_arms", "giant_woman"))
add("child_dress", A("child_dress"))
add("locket", A("locket"))
add("doll", A("doll"))
add("skull", A("skull"))
add("blizzard", A("blizzard"), GS("blizzard_00", "blizzard_10", "blizzard_11", "blizzard_15", "blizzard_23", "corn_25", "nebraska_06", "nebraska_29"))
add("blizzard_search", A("blizzard_search"), GS("snow_12", "snow_13", "snow_14"))
add("homestead", A("homestead"), GS("sodhouse_00", "sodhouse_04", "sodhouse_13", "oxen_27", "oxen_28"))
add("jonas", A("jonas"), GS("sodhouse_03"))
add("lottie", A("lottie"))
add("search_ledger", A("search_ledger"))
add("ledger_page", A("ledger_page", "search_ledger"))
add("old_woman", A("old_woman"), MS("farmwife_03", "postmaster_06"))
add("editor", A("editor"), MS("newspaper_11", "newspaper_12"))
add("newspaper", A("newspaper"), MS("newspaper_22", "newspaper_24"))
add("crowd", A("crowd"), GS("nebraska_09", "nebraska_24", "nebraska_26"), MS("crowd_09", "crowd_16", "crowd_25"))
add("reporters", A("reporters"), GS("reporters_01", "reporters_13", "reporters_17", "reporters_19"))
add("museum_men", A("museum_men"), GS("reporters_11", "reporters_23"))
add("sheriff", A("sheriff"), MS("sheriff_01", "sheriff_03", "sheriff_04", "sheriff_07"))
add("church", A("church"), GS("pastor_05", "pastor_06", "pastor_10", "pastor2_07"), MS("church_00", "church_01"))
add("preacher", A("preacher"), GS("pastor_21", "pastor_22"))
add("smalltown", MS("mainstreet_00", "mainstreet_01", "mainstreet_02", "smalltown_00", "smalltown_09", "smalltown_19", "smalltown_24", "grainelevator_06"))
add("kitchen", A("kitchen"), GS("nebfamily_10"), V(WF, 388, 410))
add("kitchen_lamp", A("kitchen_lamp"), MS("farmwife_07", "farmwife_20"))
add("night_farm", A("night_farm"))
add("lantern_cut", A("lantern_cut"))
add("funeral", A("funeral"))
add("marker", A("marker"))
add("road_curve", A("road_curve"), FS("cut_00"), MS("plains_01", "plains_08"))
add("dark", [{"color": 0.04}])
add("black", [{"color": 0.0}])
