import glob as _g
F = "stock/fsa_c/"
M = "/home/user/Arman-Project-/mailtrain/stock/fsa_c/"
FM = "stock/films/"
PL = FM + "plow.mp4"; WF = FM + "wheatfarmer.mp4"; CG = FM + "0925_Miracle_of_Corn_Growth_The_12_00_02_11.mp4"
BF = FM + "back_to_the_farm.mp4"; F20 = FM + "farm20yrs.mp4"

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
def FS(*names): return [I(F + n + ".jpg") for n in names]
def MS(*names): return [I(M + n + ".jpg") for n in names]
P = {}
def add(name, *items):
    lst = P.setdefault(name, [])
    for it in items: lst.extend(it if isinstance(it, list) else [it])

add("cornfield", A("cornfield", "cornfield_dawn"), FS("corn_00", "corn_01", "corn_03", "corn_04", "corn_07", "corn_08", "corn_10", "corn_12", "corn_13", "corn_14", "corn_20", "corn_21", "corn_26", "corn_27", "cornharvest_04", "cornharvest_05", "cornharvest_06", "cornharvest_25", "cornharvest_26", "cornharvest_27", "nebraska_04"), V(CG, 195, 215), V(CG, 106, 124), V(CG, 148, 160))
add("cornfield_dawn", A("cornfield_dawn", "cornfield"), FS("corn_00", "corn_10", "corn_21", "nebraska_04"), V(PL, 212, 226))
add("farmhouse", A("farmhouse", "night_farm"), FS("nebfamily_04", "nebfamily_05", "nebfamily_08", "nebfamily_09", "nebfamily_12", "nebfamily_17", "nebraska_01", "nebraska_12", "nebraska_28", "nebfarmer_10", "nebfarmer_27"), V(BF, 160, 176))
add("windmill", FS("nebfarmer_11", "nebfarmer_12", "nebraska_21", "nebraska_22"), MS("windmill_02", "windmill_04", "windmill_06", "windmill_11", "windmill_13", "windmill_22", "windmill_25"))
add("anders", A("anders"), FS("husking_03", "husking_14", "nebfarmer_16", "nebfarmer_00"), MS("farmer2_09", "farmer2_19", "farmer_01"), V(PL, 444, 462))
add("greta", A("greta"), FS("nebfarmer_02", "nebfamily_03"), MS("farmwife_02", "farmwife_09", "farmwife_16"), V(BF, 106, 116))
add("carl", A("carl"), FS("boyfarm_05", "boyfarm_16", "boyfarm_26", "boyfarm_27", "boyfarm_20"))
add("ellie", A("ellie"), FS("girl_00", "girl_02", "girl_03", "girl_08", "nebraska_00"))
add("ellie_writing", A("ellie_writing"), FS("girl_11", "girl_14", "girl_26", "diary_02", "diary_05"))
add("diary_page", A("diary_page", "pocket_diary"))
add("welldig", A("welldig", "windlass"), FS("windlass_00", "windlass_01", "windlass_03", "windlass_04", "welldig_01", "welldig_02"), V(BF, 55, 80))
add("windlass", A("windlass", "welldig"), FS("windlass_00", "windlass_03", "windlass_05"))
add("wellshaft", A("wellshaft", "wellbottom"))
add("wellbottom", A("wellbottom", "wellshaft"))
add("depth_chart", A("welldig", "windlass", "cornfield"))
add("soil_layers", A("soil_layers"), MS("excavation_00", "excavation_02", "excavation_04"))
add("slab", A("slab"))
add("chamber", A("chamber"))
add("giant_skel", A("giant_skel", "thumb"))
add("giant_skel2", A("measuring", "giant_skel"))
add("giant_skull", A("giant_skull"))
add("giant_hand", A("giant_hand", "two_skeletons"))
add("two_skeletons", A("two_skeletons", "giant_hand"))
add("measuring", A("measuring"))
add("watch", A("watch"))
add("pocket_diary", A("pocket_diary", "diary_page"))
add("homesteader", A("homesteader"), FS("sodhouse_03", "sodhouse_12"))
add("sodhouse", A("sodhouse"), FS("sodhouse_00", "sodhouse_02", "sodhouse_04", "sodhouse_05", "sodhouse_06", "sodhouse_07", "sodhouse_13", "sodhouse_14", "sodhouse_16", "sodhouse_17", "sodhouse_19"))
add("prairie", MS("plains_00", "plains_01", "plains_03", "plains_06", "plains_08"), V(PL, 168, 200), V(PL, 212, 250), FS("nebraska_04"))
add("map", A("map"))
add("blizzard", A("blizzard", "blizzard2"), FS("blizzard_00", "blizzard_10", "blizzard_15", "blizzard_23", "snow_09", "nebraska_07"))
add("blizzard2", A("blizzard2", "blizzard"), FS("blizzard_11", "blizzard_14", "blizzard_22", "corn_25", "oxen_27", "oxen_28", "nebraska_06", "nebraska_29"))
add("oxen", A("oxen"), FS("oxen_00", "oxen_02", "oxen_08", "oxen_09", "oxen_10", "oxen_13", "oxen_15", "oxen_21", "oxen_03"))
add("search_party", A("search_party"), FS("snow_12", "snow_13", "snow_14", "blizzard_19"))
add("church", A("church"), FS("pastor_05", "pastor_06", "pastor_10", "pastor_12", "pastor2_00", "pastor2_07", "pastor2_14", "pastor2_23", "pastor2_25", "pastor2_28"), MS("church_00", "church_01"))
add("pastor", A("pastor"), FS("pastor_21", "pastor_22", "pastor2_04", "pastor2_16"))
add("sheriff", A("sheriff"), MS("sheriff_01", "sheriff_03", "sheriff_04", "sheriff_07", "sheriff_12"))
add("sheriff_desk", A("sheriff_desk"), MS("sheriff_14", "sheriff_15", "sheriff_21", "sheriff_22"))
add("professor", A("professor"), FS("professor_02", "professor_05", "professor_17", "professor_15"))
add("assistant", A("assistant"), FS("reporters_02", "reporters_24", "professor_09"))
add("field_notebook", A("field_notebook"), FS("professor_17", "university_23"))
add("museum", A("museum", "thumb2"), FS("museum_01", "museum_17", "fossil_01", "skeleton_16", "skeleton_04", "university_13"))
add("pit_wide", A("pit_wide", "thumb"), MS("excavation_00", "excavation_01", "excavation_03", "excavation_05", "excavation_06"))
add("pit_crowd", A("pit_crowd"), FS("nebraska_09", "nebraska_10", "nebraska_24", "nebraska_26", "nebfarmer_19", "nebfarmer_21", "husking_18"), MS("crowd_09", "crowd_16", "crowd_25"))
add("crowd", A("pit_crowd"), FS("nebraska_24", "nebraska_27"), MS("crowd_10", "crowd_13", "crowd_26"))
add("reporters", A("reporters"), FS("reporters_01", "reporters_13", "reporters_17", "reporters_19", "reporters_06"))
add("eastern_men", A("eastern_men"), FS("reporters_11", "reporters_23", "train_03"))
add("train_station", A("train_station"), FS("train_07", "train_09"), MS("depot_04", "depot_09", "depot_16", "depot_20"))
add("newspaper", A("newspaper"), MS("newspaper_11", "newspaper_12", "newspaper_22", "newspaper_24"))
add("smalltown", MS("mainstreet_00", "mainstreet_01", "mainstreet_02", "smalltown_00", "smalltown_09", "smalltown_19", "smalltown_24", "grainelevator_06"), FS("nebraska_19"))
add("kitchen", A("kitchen"), FS("nebfamily_10", "nebfamily_11"), V(WF, 388, 410))
add("kitchen_lamp", A("kitchen_lamp"), MS("farmwife_07", "farmwife_20"))
add("night_farm", A("night_farm"), FS("nebraska_20", "nebfarmer_10"))
add("lantern_pit", A("lantern_pit"))
add("funeral", A("funeral"), FS("funeral2_00", "grave_13", "grave_14"))
add("marker", A("marker"))
add("plowing", A("plowing"), FS("corn_11", "corn_15", "corn_16", "corn_23", "nebfarmer_01"), V(PL, 456, 470))
add("old_ellie", A("old_ellie"), FS("grandfather_00"))
add("dark", [{"color": 0.04}])
add("black", [{"color": 0.0}])
