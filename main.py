from database import Database
from models import Human
from models import PhoneNumber
from models import Address
from manager import HumanRepository

db=Database()
db.connect()


db.create_tabel_1()
db.create_tabel_2()
db.create_tabel_3()

repository=HumanRepository(db)


user=Human("Benyamin","Kachouei","benykachouei@gmail.com","friend")
phone_number=PhoneNumber("09938489257","mobile",1)
address=Address(1,"karaj","Fardis","Dehghan","65")


repository.add_1(user)
repository.add_2(phone_number)
repository.add_3(address)

repository.update(1,fname="Beny",email="Benka@gmail.com")


humans=repository.get_all_1()
phones=repository.get_all_2()
addresses=repository.get_all_3()


for human in humans:
    print(humans)

for phone in phones:
    print(phone)

for address in addresses:
    print(address)