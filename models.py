class Human:
    def __init__(self,fname,lname,email,relation,avatar=None):
        self.fname=fname
        self.lname=lname
        self.email=email
        self.relation=relation
        self.avatar=avatar


    def __str__(self):
        return f"name:{self.fname} {self.lname} \n email:{self.email} \n relation:{self.relation} "


class PhoneNumber:
    def __init__(self,number,type,human_id):
        self.number=number
        self.type=type
        self.human_id=human_id

    def __str__(self):
        return f"phon number:{self.number} \n phone type:{self.type}"


class Address:
    def __init__(self,human_id,city,street,alley=None,zipcode=None):
        self.human_id=human_id
        self.city=city
        self.street=street
        self.alley=alley
        self.zipcode=zipcode


    def __str__(self):
        return f"full address:{self.city},{self.street},{self.alley},{self.zipcode}"