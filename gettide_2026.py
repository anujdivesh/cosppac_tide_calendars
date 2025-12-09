import requests
from bs4 import BeautifulSoup
import time


dates = ['1-1-2026', '1-3-2026', '1-5-2026', '1-7-2026', '1-9-2026', '1-11-2026']
days = ['59', '61', '61', '62', '61', '61']

region = ['COK', 'CXR','FJI','FJI','FSM','KIR','KIR','KIR','MHL','NRU','NFK', 'NIUE','SLB','SLB','SLB', 'TON','TUV','VUT','VUT','WSM', \
'PNG','PNG','FJI','PALAU','TON','TUV','COK','MHL','TUV','TUV','TUV','TUV','TUV','VUT','VUT','FJI','WSM','FJI',\
'TUV','TUV','TON','TON','TON']

tz = ['Pacific/Rarotonga','Indian/Christmas','Pacific/Fiji','Pacific/Fiji','Pacific/Ponape','Pacific/Tarawa','Pacific/Kiritimati','Pacific/Kanton','Pacific/Majuro',\
'Pacific/Nauru','Pacific/Norfolk','Pacific/Niue','Pacific/Guadalcanal','Pacific/Guadalcanal','Pacific/Guadalcanal','Pacific/Tongatapu','Pacific/Funafuti',\
'Pacific/Efate','Pacific/Efate','Pacific/Apia'\
,'Pacific/Port_Moresby','Pacific/Port_Moresby','Pacific/Fiji','Pacific/Palau','Pacific/Tongatapu',\
'Pacific/Vaitupu','Pacific/Penrhyn','Pacific/Ebeye_Island','Pacific/Funafuti','Pacific/Funafuti','Pacific/Funafuti','Pacific/Funafuti','Pacific/Funafuti'\
,'Pacific/Efate','Pacific/Efate','Pacific/Fiji','Pacific/Apia','Pacific/Fiji','Pacific/Funafuti','Pacific/Funafuti','Pacific/Tongatapu','Pacific/Tongatapu','Pacific/Tongatapu']

js=['CKT','CXT','FJST','FJST','PONT','GILT','LINT','LINT','MHT','NRT','NFT','NUT','SBT','SBT','SBT','TOT','TVT','VUT','VUT','WSDT','PGT','PGT',\
'FJST','PWT','TOT','UTC','UTC','UTC','TVT','TVT','TVT','TVT','TVT','VUT','VUT','FJST','UTC','FJST',\
'TVT','TVT','TOT','TOT','TOT']

sid= ['INT_TP001', 'WA_TP009', 'INT_TP003', 'INT_TP004', 'INT_TP002', 'INT_TP005','INT_TP056','INT_TP055', 'INT_TP006', 'INT_TP007', 'NSW_TP005',\
'INT_TP024', 'INT_TP023', 'INT_TP050', 'INT_TP051','INT_TP025','INT_TP026','INT_TP049','INT_TP027','INT_TP022',\
'INT_TP015','INT_TP019',\
'INT_TP052','INT_TP009','INT_TP053','INT_TP054','INT_TP058','INT_TP057','INT_TP060','INT_TP061','INT_TP062','INT_TP063','INT_TP064',\
'INT_TP065','INT_TP066','INT_TP068','INT_TP067','INT_TP074','INT_TP072','INT_TP073','INT_TP069','INT_TP070','INT_TP071']

print('Starting')
track=0
for b in region:
    #if track <= 18:
    #    track +=1
    #    continue
    time.sleep(5)
    count=0
    for d in dates:
        #track=5
        print(d)
        print(days[count])
        filename = region[track]+"_"+sid[track]+".txt"
        print(filename)
        url = "https://reg.bom.gov.au/australia/tides/print.php?aac="+sid[track]+"&type=tide&date="+d+"&region="+region[track].strip()+"&tz="+tz[track]+"&tz_js="+js[track]+"&days="+days[count]
        headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
        print(url)
        response = requests.get(url,verify=False)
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