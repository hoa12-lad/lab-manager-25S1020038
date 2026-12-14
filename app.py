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
    pass


def tra_thiet_bi(ma_tb, so_ngay_giu):
    pass


if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")