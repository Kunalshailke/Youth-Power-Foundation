from django.shortcuts import render
import mysql.connector as sql
import os
from dotenv import load_dotenv
load_dotenv()


n=''
em=''
sub=''
mes=''

# Create your views here.
def contactaction(request):
    global n,em,sub,mes
    if request.method=="POST":
        m = sql.connect(
            host=os.getenv("MYSQL_HOST"),
            user=os.getenv("MYSQL_USER"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DATABASE")
        )
        cursor=m.cursor()
        d=request.POST
        for key,value in d.items():
            if key=="Name":
                n=value
            if key=="Email":
                em=value
            if key=="Subject":
                sub=value
            if key=="Message":
                mes=value
        
        c = "INSERT INTO ContactUs VALUES (%s, %s, %s, %s)"
        cursor.execute(c, (n, em, sub, mes))
        m.commit()
    
    return render(request,"contact.html")
    