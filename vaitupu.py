import requests
from bs4 import BeautifulSoup
import time


dates = ['1-1-2023', '1-3-2023', '1-5-2023', '1-7-2023', '1-9-2023', '1-11-2023']
days = ['59', '61', '61', '62', '61', '61']

region = ['TUV']

tz = ['Pacific/Vaitupu']

js=['UTC']

sid= ['INT_TP054']

print('Starting')
track=0
for b in region:
    #time.sleep(60)
    count=0
    for d in dates:
        #track=5
        print(d)
        print(days[count])
        filename = region[track]+"_"+sid[track]+".txt"
        print(filename)
        url = "http://reg.bom.gov.au/australia/tides/print.php?aac="+sid[track]+"&type=tide&date="+d+"&region="+region[track].strip()+"&tz="+tz[track]+"&tz_js="+js[track]+"&days="+days[count]
        headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
        print(url)
        response = requests.get(url)
        soup = BeautifulSoup(response.text,"html.parser")
        #items = soup.find_all(class_='tide-day first-day')
        #wave1 = wave2 = wave3 = wave4 = ""
        """
        for x in items:
            date = x.find("h3")
            th = x.findAll('th')
            td = x.find('td').attrs
            tdd = x.findAll("td")
            
            tr = x.find_all("tr")
            wave1+= date.get_text()+","+th[0].get_text()+","
            wave2+= date.get_text()+","+th[1].get_text()+","
            wave3+= date.get_text()+","+th[2].get_text()+","
            wave4+= date.get_text()+","+th[3].get_text()+","

            wave1+=tdd[0].get_text()+","
            wave1_chk=wave1.split(',')
            if wave1_chk[1].strip() != '':
                img1 = x.find("img") is None
                if img1 == True:
                    img1 = 'no'
                else:
                    p = str(x.find("img")).split('=')
                    img1 = p[2]

                val = str(tdd[0]).split('"')
                wave1+=val[2].replace('=', '')+","+val[3]+","+val[4].replace('=', '')+","+val[5]+","+img1
            
            wave2+=tdd[2].get_text()+","
            wave2_chk=wave2.split(',')
            if wave2_chk[1].strip() != '':
                val1 = str(tdd[2]).split('"')
                wave2+=val1[2].replace('=', '')+","+val1[3]+","+val1[4].replace('=', '')+","+val1[5]+","

            wave3+=tdd[4].get_text()+","
            wave3_chk=wave3.split(',')
            if wave3_chk[1].strip() != '':
                val2 = str(tdd[4]).split('"')
                wave3+=val2[2].replace('=', '')+","+val2[3]+","+val2[4].replace('=', '')+","+val2[5]+","

            wave4+=tdd[6].get_text()+","
            wave4_chk=wave4.split(',')
            if wave4_chk[1].strip() != '':
                val3 = str(tdd[6]).split('"')
                wave4+=val3[2].replace('=', '')+","+val3[3]+","+val3[4].replace('=', '')+","+val3[5]+","
            
            #print(wave1)
            #print(wave2)
            #print(wave3)
            #print(wave4)
            f= open(filename,"a+")
            f.write(wave1+"\n")
            f.write(wave2+"\n")
            f.write(wave3+"\n")
            f.write(wave4+"\n")
            f.close()

        """
        ##Many lines
        items_z = soup.find_all(class_='tide-day')

        for x in items_z:
            wave1 = wave2 = wave3 = wave4 = ""
            date = x.find("h3")
            th = x.findAll('th')
            td = x.find('td').attrs
            tdd = x.findAll("td")
            
            tr = x.find_all("tr")
            wave1+= date.get_text()+","+th[0].get_text()+","
            wave2+= date.get_text()+","+th[1].get_text()+","
            wave3+= date.get_text()+","+th[2].get_text()+","
            wave4+= date.get_text()+","+th[3].get_text()+","

            wave1+=tdd[0].get_text()+","+tdd[1].get_text()+","
            wave1_chk=wave1.split(',')
            if wave1_chk[1].strip() != '':
                img1 = x.find("img") is None
                if img1 == True:
                    img1 = 'no'
                else:
                    p = str(x.find("img")).split('=')
                    img1 = p[2]

                val = str(tdd[0]).split('"')
                wave1+=val[2].replace('=', '')+","+val[3]+","+val[4].replace('=', '')+","+val[5]+","+img1
            
            wave2+=tdd[2].get_text()+","+tdd[3].get_text()+","
            wave2_chk=wave2.split(',')
            if wave2_chk[1].strip() != '':
                val1 = str(tdd[2]).split('"')
                wave2+=val1[2].replace('=', '')+","+val1[3]+","+val1[4].replace('=', '')+","+val1[5]+","

            wave3+=tdd[4].get_text()+","+tdd[5].get_text()+","
            wave3_chk=wave3.split(',')
            if wave3_chk[1].strip() != '':
                val2 = str(tdd[4]).split('"')
                wave3+=val2[2].replace('=', '')+","+val2[3]+","+val2[4].replace('=', '')+","+val2[5]+","

            wave4+=tdd[6].get_text()+","+tdd[7].get_text()+","
            wave4_chk=wave4.split(',')
            if wave4_chk[1].strip() != '':
                val3 = str(tdd[6]).split('"')
                wave4+=val3[2].replace('=', '')+","+val3[3]+","+val3[4].replace('=', '')+","+val3[5]+","
            
            #print(wave1)
            #print(wave2)
            #print(wave3)
            #print(wave4)
            f= open(filename,"a+")
            f.write(wave1+"\n")
            f.write(wave2+"\n")
            f.write(wave3+"\n")
            f.write(wave4+"\n")
            f.close()
        
        count+=1
    track+=1
    print('Finish itr')