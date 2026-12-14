def xem_dang_muon():
    dang_muon = [tb for tb in thiet_bi if tb["nguoi_muon"] is not None]
    for tb in dang_muon:
        print(
            f"- {tb['ma']} | {tb['ten']} | Người mượn: {tb['nguoi_muon']} | Số ngày: {tb['so_ngay']}"
        )
    return len(dang_muon)