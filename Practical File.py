import mysql.connector as mcon
import os
from time import sleep
while True:
    con = mcon.connect(host='localhost',user='root', passwd='root',port='3306',database='projectXII')
    print("==========Program Menu==========")
    print("||     A.Create New Data      ||")
    print("||        B.Show Data         ||")
    print("||       C.Search Data        ||")
    print("||       D.Update Data        ||")
    print("||       E.Delete Data        ||")
    print("||         F.Log Out          ||")
    print("================================")
    print("")                            
    ch = input("Enter Your Choice: ")
    print(" ")
    os.system('cls')
    if ch.upper() == 'A':
        print("=======Create New Data=======")
        if con.is_connected():
            company = input('Company: ')
            modelname = input('Model Name: ')
            modelnumber = int(input('Model Number: '))
            colour = input('Colur: ')
            RAM = input("RAM: ")
            ROM = input("ROM: ")
            Network = input("Network: ")
            DisplayType = input("Display Type: ")
            OS = input("OS: ")
            price = int(input("Enter Price: "))
            qry = "INSERT INTO smartphones (Company, Model_Name, Model_Number, Color, RAM, ROM, Network, Display_Type, OS, Price) VALUES ('" + company + "','" + modelname + "'," + str(modelnumber) + ",'" + colour + "','" + RAM + "','" + ROM + "','" + Network + "','" + DisplayType + "','" + OS + "'," + str(price) + ")"
            cur = con.cursor()
            cur.execute(qry)
            con.commit()
            print("Data Created Successfully")
            sleep(1)
            os.system('cls')

    elif ch.upper() == 'B':   
        if con.is_connected():
            qry = "select * from smartphones"
            cur = con.cursor()
            cur.execute(qry)
            data = cur.fetchall()
            if data != []:
                print("=====Show Data=====")
                rcount = cur.rowcount
                a = ' '*6
                os.system('cls')
                print('+---------------------------------------------------------------------------------------------------------------------------------------------+')
                print('|Company       |Model Name    |Model Number  |Colour        |RAM           |ROM           |Network       |Display Type  |OS            |Price |')
                print('+---------------------------------------------------------------------------------------------------------------------------------------------+')
                for rec in data:
                    for val in rec:
                        val = str(val)
                        ts = len(val)
                        count = 14 - ts
                        st = ''
                        for i in range(count):
                            st += ' '
                        val += st
                        print('|',val,end='',sep='')
                    print()
                print('+---------------------------------------------------------------------------------------------------------------------------------------------+') 
                input("Press Enter to Return to Main Menu!")
                os.system('cls')    

            else:
                print("No Data to Show")
                sleep(2)
                os.system("cls")

    elif ch.upper() == 'C':
        if con.is_connected():
            print("Search Using:-")
            print('1.Company')
            print('2.Model Name')
            ch = int(input("Enter your Choice: "))
            os.system('cls')
            if ch == 1:
                n = input('Enter Company: ')
                qry = "select * from smartphones where company='"+n+"'"
                cur = con.cursor()
                cur.execute(qry)
                data = cur.fetchall()
                if data != []:
                    print("*********************************************")
                    print("            Data is as Follows               ")
                    print("*********************************************")

                    count = cur.rowcount
                    record = 1
                    i = 0
                    while i<  count:
                    
                        print("Record #",record)
                        print('Company            :',str(data[i][0]))
                        print('Model Name         :',data[i][1])
                        print('Model Number       :',data[i][2])
                        print('Color              :',data[i][3])
                        print('Display Type       :',data[i][4])
                        print('RAM                :',data[i][5])
                        print('ROM                :',data[i][6])
                        print('Network            :',data[i][7])
                        print('OS                 :',data[i][8])
                        print('Price              :',data[i][9])
                        #print('Launch Date        :',data[i][4])
                        print("")
                        record +=1
                        i += 1
                        input("Press Enter to Return to Main Menu!")
                        os.system('cls')

                else:
                    print("No Data Found")
                    sleep(2)
                    os.system("cls")
                        
            elif  ch == 2:
                n = input('Enter Model Name: ')
                qry = "select * from smartphones where model_name='"+n+"'"
                cur = con.cursor()
                cur.execute(qry)
                data = cur.fetchall()
                if data != []:
                    print("*********************************************")
                    print("            Data is as Follows               ")
                    print("*********************************************")
                    count = cur.rowcount
                    record = 1
                    i = 0
                    while i<  count:
                    
                        print("Record #",record)
                        print('Company            :',str(data[i][0]))
                        print('Model Name         :',data[i][1])
                        print('Model Number       :',data[i][2])
                        print('Color              :',data[i][3])
                        print('Display Type       :',data[i][4])
                        print('RAM                :',data[i][5])
                        print('ROM                :',data[i][6])
                        print('Network            :',data[i][7])
                        print('OS                 :',data[i][8])
                        print('Price              :',data[i][9])
                        print("")
                        record +=1
                        i += 1
                        input("Press Enter to Return to Main Menu!")
                        os.system('cls')

                else:
                    print("No Data Found")
                    sleep(2)
                    os.system("cls")

    elif ch.upper() == 'D':
        con = mcon.connect(host='localhost',user='root', passwd='root',port='3306',database='projectxii')

        if con.is_connected():
            modelnumber = input('Enter Model Number: ')
            qry = "select * from smartphones where model_number ='"+modelnumber+"'"
            cur = con.cursor()
            cur.execute(qry)
            data = cur.fetchall()
            if data != []:
                print("*********************************************")
                print("            Data is as Follows               ")
                print("*********************************************")
                count = cur.rowcount
                record = 1
                i = 0
                while i<  count:
                
                    print('Company            :',str(data[i][0]))
                    print('Model Name         :',data[i][1])
                    print('Model Number       :',data[i][2])
                    print('Color              :',data[i][3])
                    print('Display Type       :',data[i][4])
                    print('RAM                :',data[i][5])
                    print('ROM                :',data[i][6])
                    print('Network            :',data[i][7])
                    print('OS                 :',data[i][8])
                    print('Price              :',data[i][9])
                    print("")
                    record +=1
                    i += 1

                ch = input("update Y/N: ")
                if ch.upper() == 'Y':
                    wh = input('''What do you want to update? (Write in this format - 'What_to_update = 'value' ,What_to_update2 = 'value2' , ....' ): ''')
                    qry1 = f"update smartphones set {wh} where  model_number = '{modelnumber}';"
                    print(qry1)
                    cur.execute(qry1)
                    con.commit()
                    print("Data updated Successfully")
                os.system('cls')

            else:
                print("No Data Found")
                sleep(2)
                os.system("cls")

    elif ch.upper() == 'E':
        con = mcon.connect(host='localhost',user='root', passwd='root',port='3306',database='projectxii')

        if con.is_connected():
            modelnumber = input('Enter Model Number: ')
            qry = "select * from smartphones where model_number ='"+modelnumber+"'"
            cur = con.cursor()
            cur.execute(qry)
            data = cur.fetchall()
            if data != []:
                print("*********************************************")
                print("            Data is as Follows               ")
                print("*********************************************")
                count = cur.rowcount
                record = 1
                i = 0
                while i<  count:
                
                    print('Company            :',str(data[i][0]))
                    print('Model Name         :',data[i][1])
                    print('Model Number       :',data[i][2])
                    print('Color              :',data[i][3])
                    print('Display Type       :',data[i][4])
                    print('RAM                :',data[i][5])
                    print('ROM                :',data[i][6])
                    print('Network            :',data[i][7])
                    print('OS                 :',data[i][8])
                    print('Price              :',data[i][9])
                    print("")
                    record +=1
                    i += 1

                ch = input("Delete Y/N: ")
                if ch.upper() == 'Y':
                    qry1 = f"delete from smartphones where  model_number = '{modelnumber}';"
                    cur.execute(qry1)
                    con.commit()
                    print("Data deleted Successfully")
                    sleep(1)
                os.system('cls')
            else:
                print("No Data Found")
                sleep(2)
                os.system("cls")

    elif ch.upper() == 'F':
        os.system('cls')
        print("Bye!")
        break

    else:
        print(" ")
        print("Wrong Input\U0001F928. Try Again!")   
        print(" ")   
        sleep(2)
        os.system('cls')
con.close()
