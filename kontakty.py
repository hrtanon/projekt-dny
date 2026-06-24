import os
import json






class kontakt():
    def __init__(self,jmeno,email,telefon):
        self.jmeno=jmeno
        self.email=email
        self.telefon=telefon
    
    def change_jmeno(self,new_name):
        if new_name!=None:
            self.name=new_name
            return f"jmeni zmeneno na {new_name}"
        return f"chyba"
    
    def change_email(self,mail):
        if mail!=None:
            self.email=mail
            return f"mail byl zmenen na {mail}"
        return f"chyba"
    
    def change_email(self,new_telefon):
        if new_telefon!=None:
            self.telefon=new_telefon
            return f"teleofn byl zmenen na {new_telefon}"
        return f"chyba"
    
    def to_dic(self):
        kontakt={
            "jmeno":self.name,
            "email":self.email,
            "telefon":self.telefon
            }
        return kontakt
    
    def from_dic(self,data):
        return kontakt(data["jmeno"],data["email"],data["telefon"])
    
    def __str__(self):
        return f"jmeno {self.jmeno} email {self.email} telefon{self.telefon}"
    








class SpravceKontaktu():
    def __init__(self):
        self.id=0
        self.kontakty=[]
        self.dalsi_id=1
        self.id=max(for id in self.kontakty)+1

    def new_kontakt(self,jmeno,email,telef):
        Kontakt=kontakt(jmeno,email,telef)
        self.kontakty.append(Kontakt)
        Kontakt.id=self.id+ self.dalsi_id
    
    def vypis(self):
        seznam=[]
        for konakt in self.kontakty:
            seznam.append(konakt)
        print(seznam)
    
    def delete(self,jmeno):
        for konakt in self.kontakty:
            if konakt.jmeno==jmeno:
                self.kontakty.remove(konakt)
                return f"kontakt {konakt.jmeno} byl odstranen"
            else:
                return f"jmeno není v seznamu"
    
    def ulozeni(self,path):
        os.path=path
        for konakt in self.kontakty:
            data=konakt.to_dic(konakt)
        with open(path, "w", encoding="utf-8")as f:
            json.dump(data,f, ensure_ascii=False,indent=4)
    
    def nacteni(self,path):
        with open(path,"r",encoding="utf-8")as f:
            datas=json.load(f)
            for item in datas:
                print(item)
                data=kontakt.from_dic(item)
                self.kontakty.append(data)
    
    