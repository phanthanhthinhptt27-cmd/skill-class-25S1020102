HOC_PHI = 30000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]

def tim_lop(ma_lop):
    for l in lop:
        if l["ma"] == ma_lop:
            return l
    return None


def dang_ky(ma_lop, ma_sv):
    l = tim_lop(ma_lop)
    if l is None:
        return False
    if len(l["ds_sv"]) >= l["si_so"]:
        return False
    if ma_sv in l["ds_sv"]:
        return False
    l["ds_sv"].append(ma_sv)
    return True


def xem_lop():
    tong_hoc_phi = 0
    for l in lop:
        so_dk = len(l["ds_sv"])
        tong_hoc_phi += so_dk * HOC_PHI
        print(f"{l['ma']} - {l['ten']}: {so_dk}/{l['si_so']} SV")
    return tong_hoc_phi

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    l_cu = tim_lop(lop_cu)
    l_moi = tim_lop(lop_moi)
    if l_cu is None or l_moi is None:
        return False
    if ma_sv not in l_cu["ds_sv"]:
        return False
    if len(l_moi["ds_sv"]) >= l_moi["si_so"]:
        return False
    if ma_sv in l_moi["ds_sv"]:
        return False
    l_cu["ds_sv"].remove(ma_sv)
    l_moi["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")