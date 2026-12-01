from SinhVien import SinhVien
class QuanLySinhVien:
    listSinhVien = []
    def generateID(self):
        maxId = 1
        if(self.soLuongSinhVien() > 0):
            maxId = self.listSinhVien[0]._id
            for sv in self.listSinhVien:
                if(maxId < sv._id):
                    maxId = sv._id
            maxId = maxId + 1
        return maxId

    def soLuongSinhVien(self):
        return self.listSinhVien.__len__()

    def nhapSinhVien(self):
        svId = self.generateID()
        name = input("Enter student name: ")
        sex = input("Enter student sex: ")
        major = input("Enter student major")
        avgScore = float(input("Enter student average score: "))
        sv = SinhVien(svId, name, sex, major, avgScore)
        self.xepLoaiHocLuc(sv)
        self.listSinhVien.append(sv)

    def updateSinhVien(self, ID):
        sv:SinhVien = self.findByID(ID)
        if(sv != None):
            name = input("Enter student name: ")
            sex = input("Enter student sex: ")
            major = input("Enter student major")
            avgScore = float(input("Enter student average score: "))
            sv._name = name
            sv._sex = sex
            sv._major = major
            sv._avgScore = avgScore
            self.xepLoaiHocLuc(sv)
        else: print("Student with ID = {} does not exist.".format(ID))

    def sortByID(self):
        self.listSinhVien.sort(key = lambda x: x._id, reverse=False)
    def sortByName(self):
        self.listSinhVien.sort(key = lambda x: x._name, reverse=False)
    def sortByAvgScore(self):
        self.listSinhVien.sort(key = lambda x: x._avgScore, reverse=False)
    def findByID(self, ID):
        searchResult = None
        if(self.soLuongSinhVien() > 0):
            for sv in self.listSinhVien:
                if(sv._id == ID):
                    searchResult = sv
        return searchResult
    def findByName(self, keyword):
        listSV = []
        if(self.soLuongSinhVien() > 0):
            for sv in self.listSinhVien:
                if(keyword.upper() in sv._name.upper()):
                    listSV.append(sv)
        return listSV

    def deleteById(self, ID):
        isDeleted = False
        sv = self.findByID(ID)
        if(sv != None):
            self.listSinhVien.remove(sv)
            isDeleted = True
        return isDeleted

    def xepLoaiHocLuc(self, sv:SinhVien):
        if(sv._avgScore >= 8):
            sv._hocluc = "Gioi"
        elif(sv._avgScore >= 6.5):
            sv._hocluc = "Kha"
        elif(sv._avgScore >= 5):
            sv._hocluc = "Trung Binh"
        else: sv._hocluc = "Yeu"

    def showSinhVien(self, listSV):
        print("{:<8} {:<18} {:<8} {:<8}{:<8} {:<8}".format("ID", "Name", "Sex", "Major", "Average Score", "Hoc Luc"))
        if(listSV.__len__() > 0):
            for sv in listSV:
                print("{:<8} {:<18} {:<8} {:<8}{:<8} {:<8}".format(sv._id, sv._name, sv._sex, 
                                                                   sv._major, sv._avgScore, sv._hocLuc))
        print("\n")

    def getListSinhVien(self):
        return self.listSinhVien