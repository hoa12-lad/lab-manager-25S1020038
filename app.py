MUC_PHAT = 9000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]


def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    if so_ngay <= 0:
        return False, "Số ngày mượn phải lớn hơn 0"

    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is not None:
                return False, f"Thiết bị {ma_tb} đang được mượn bởi {tb['nguoi_muon']}"
            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True, f"Mượn thành công {tb['ten']} ({ma_tb}) cho SV {ma_sv} trong {so_ngay} ngày"

    return False, f"Không tìm thấy thiết bị {ma_tb}"


def xem_dang_muon():
    return [tb for tb in thiet_bi if tb["nguoi_muon"] is not None]


def tra_thiet_bi(ma_tb, so_ngay_giu):
    if so_ngay_giu < 0:
        return False, "Số ngày giữ không được âm", 0

    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                return False, f"Thiết bị {ma_tb} hiện chưa được mượn", 0

            so_ngay_tre = max(0, so_ngay_giu - tb["so_ngay"])
            tien_phat = so_ngay_tre * MUC_PHAT
            nguoi_muon_cu = tb["nguoi_muon"]

            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0

            if tien_phat > 0:
                return (
                    True,
                    f"Trả {ma_tb} (SV {nguoi_muon_cu}) trễ {so_ngay_tre} ngày. Tiền phạt: {tien_phat} VNĐ",
                    tien_phat,
                )
            return True, f"Trả {ma_tb} (SV {nguoi_muon_cu}) đúng hạn. Tiền phạt: 0 VNĐ", 0

    return False, f"Không tìm thấy thiết bị {ma_tb}", 0


if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")
    print(muon_thiet_bi("TB01", "25S1020038", 2))
    print("Đang mượn:", xem_dang_muon())
    print(tra_thiet_bi("TB01", 4))