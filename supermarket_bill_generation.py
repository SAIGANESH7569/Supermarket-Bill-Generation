from datetime import datetime

name=input("enter your name:")
#list of items 
lists='''
rice      Rs 20/kg
sugar     Rs 30/kg
salt      Rs 20/kg
oil       Rs 80/lit
paneer    Rs 110/kg
maggi     Rs 50/pak
boost     Rs 90/each
colgate   Rs 85/each
'''
#print(items)
#declarations 
price=0
pricelist=[]
totalprice=0
finalprice=0
ilist=[]#itemlist
qlist=[]#quantitylist
plist=[]#price list

#rates for items

items={'rice':20,
       'sugar':30,
       'salt':20,
       'oil':80,
       'paneer':110,
       'maggi':50,
       'boost':90,
       'colgate':85}

'''ipativaraku data time tesukunnam and kone vallu 
ela aite teskuntaro ala name user nunchi tesukunnam
list of items display cheyataniki tesukunnam
and future lo use chese anni declare cheskunnam 
future lo error rakunda'''

#ippudu conditions rayali user kosam 

option=int(input("enter 1 for list of items: "))
if option==1:
    print(lists)
for i in range(len(items)):
    inp1=int(input("if you want to buy press 1 or 2 for exit: "))
    if inp1==2:
        break
    if inp1==1:
        item=input("enter your items: ")
        quantity=int(input("enter your quantity: "))
        if item in items.keys():
            price=quantity*(items[item])
#print(price)
            pricelist.append((item,quantity,items,price))
#paina multiple items kosam append use chestunnam
#but append eppudaina singlr arg matrame teskuntundu
#so andhuke tuple laga pamputhunnam
            totalprice+=price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
#mana reuirement entante supermarket lo GST kuda cut avvali 
            gst=(totalprice*5)/100
            finalamount=gst+totalprice

#ipudu rice anedi undi kabatti paina ichina calc jarugutunfi
#lekapote else rastunnam
        else:
            print("sorry entered item is not available")
    else:
        print("you enteered wrong number")#1,2 kakunda veredi iste ee st vastadi
#ipudu calclation aipoindi
# #ippudu bill generate cheyali
    inp=input("can i bill the items: yes/no: ")
    if inp=='yes':
        pass
        if finalamount!=0:#vallu emaina kontene bill gen avvali so vallu konnaru kabattio final amount 0 undadhu
#ippudu bill super market lo ye format lo vastundo manam kuda ala design chesstunnam 
#kinda ala print chestunnam kabattio 
#print lopal;a konni numbers icham avvi entente space kavalante ala istam 
#datetime.now enti ante inbuillt fn adi at present unna date and time ni istundi automatic ga
            print(25*"=","SAI SUPERMARKET",25*"=")
            print(28*"=","PALVONCHA",25*"=")
            print("Name:",name,30*" ","Date:",datetime.now())
            print(75*"-")
            print("sno",9*" ",'items',6*" ",'quantity',3*" ",'price')
            print(75*'-')
            for i in range(len(pricelist)):
                print(i,3*' ',7*' ',ilist[i],8*' ',qlist[i],10*" ",plist[i])

#once execute till here
            print(75*"-")
            print(50*" ",'totalamount:','Rs',totalprice)
            print("gst amount:",40*" ",'Rs',gst)
            print(75*"-")
            print(50*" ",'Finalamount:','Rs',finalamount)
            print(75*"-")
            print(20*" ","THANKS FOR VISITING")
            print(75*"-")