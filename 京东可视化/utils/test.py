from .query import querys

if __name__ == '__main__':

    reader = querys('select * from comments',[],'select')
    print(reader)