latter = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
p = r"FLAG{CAESAR}"
key = 3
upper = p.upper()
enc_text=r""
#  Encrypt ========> C = (P + K)
for i in upper:
    if i not in latter:
        enc_text+=i
        continue
    index_p = latter.index(i)
    c = (index_p + key) % 26
    enc_text+=latter[c]
print(enc_text)
# Decrypt ====> P = (C - K) % 26 

for i in range(1,26):
    dec_text = ""
    for j in enc_text:
        if j not in latter:
            dec_text+=j
            continue
        key = i
        index_p = latter.index(j)
        c = (index_p - key) % 26
        dec_text+=latter[c]
        flag = dec_text[0:4]
      
    if flag == "FLAG":
        print(dec_text, " || KEY : " , key ) 
        break
    else:
        print(dec_text) 





    
    
    
    
