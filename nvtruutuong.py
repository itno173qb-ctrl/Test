# quan ly nhan vien
from abc import ABC, abstractmethod

class nhanVien(ABC):
    def __init__(self,ho_ten="",so_nam_cong_tac=0):
        self.te_ten = ho_ten
        self.so_nam_cong_tac = so_nam_cong_tac

@property
def phu_cap(self):
    return 100 + self.so_nam_cong_tac * 20

@abstractmethod
def luong(self):
    pass


def __str__(self):
    return f"HT: {self.ho_ten},SNCT: {self.so_nam_cong_tac},PC:{self.phuc_cap},Luong:{self.luong()}"

class NVSX(nhanVien):
     def __init__(self,ho_ten="",so_nam_cong_tac=0,muc_luong=0,so_ngay_ngay=0):
       super(). __init__(ho_ten, so_nam_cong_tac)
       self.so_san_pham = so_san_pham

     def __str__(self):
        return super().__str__() + f",SSP: {self.so_san_pham}"
     def luong(self):
         return self.so_san_pham * 10

class NVVP(nhanVien):
    def __init__(self, ho_ten="", so_nam_cong_tac=0, muc_luong=0,so_ngay_nghi=0):
        super().__init__(ho_ten, so_nam_cong_tac)
        self.muc_luong = muc_luong
        self.so_ngay_nghi = so_ngay_nghi

        def __str__(self):
            return super().__str__() +f", ML:{self.muc_luong},SNN: {self.so_ngay_nghi}"
            

        def __str__(self):
            return super().__str__() + f",ML: {self.muc_luong},SNN {self.so_ngay_nghi}"
        def luong(self):
            return self.mucluong - self.so_ngay_nghi * 10
        
        dsnv = []
        
        def nhap_ds():
            try:
                f = open("data.txt")
                data = f.readlines()

            for i in data:
                nv =i.split(",")
                if nv[0] == "S":
                    nvsx = NVSX(nv[1], int(nv[2]), int(nv[3]),float(nv[4]))
                    dsnv.append(nvvp)
                else:
                     nvvp = NVVP(nv[1],int(nv[2]), int(nv[3]),float(nv[4]))
                     dsnv.append(nvvp)
            else:
                print("Da load file du lieu thanh cong")
         except:  
        print("loi file")

    def xuat_ds_ra_man_hinh():
       for i in dsnv:
            print(i)
    def tinh_tong_tien():
        tong = 0
        for  i in dsnv:
            tong += i.luong()
        print(f"Tong luong cua cong ty can tra la: {tong}")

        def xuat_ds_ra_file(filename):
            try:
                file = "truutuong/"+filename
                f = open(file,mode="w",encoding="utf-8")

                for i in dsnv:
                    if  i.so_name_cong_tac > 7:
                        f.write(i.__str__())
                f.close()
            except:
                print("loi file")
         