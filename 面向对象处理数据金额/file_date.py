from define_record import Record
import json
class fileread:
    def read_file(self) -> list[Record]:
        pass
class txt_read(fileread):
    def __init__(self,path):
        self.path = path

    def read_file(self) -> list[Record]:
        f = open(self.path,'r',encoding='utf-8')
        record_list:list[Record] = []
        for line in f.readlines():
            line = line.strip('\n')
            line_date = line.split(",")
            record = Record(line_date[0],line_date[1],int(line_date[2]),line_date[3])
            record_list.append(record)
        f.close()
        return record_list
class json_read(fileread):
    def __init__(self,path):
        self.path = path
    def read_file(self) -> list[Record]:
        f = open(self.path,'r',encoding='utf-8')
        record_list: list[Record] = []
        for line in f.readlines():
           date_dict = json.loads(line)
           record = Record(date_dict["date"],date_dict["order_id"],int(date_dict["money"]),date_dict["province"])
           record_list.append(record)
        f.close()
        return record_list

