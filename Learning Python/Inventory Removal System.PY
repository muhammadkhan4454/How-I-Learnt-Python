list=["GPT OSS 20B","FABLE 5.2","KIMI K3.1 PRO","QWEN 4 MAX"]
print(list)
item_to_Remowe=(input("ENTER ITEM YOU WANNA REMOWE"))
if item_to_Remowe in list:
    list.remove(item_to_Remowe)
else:
    print("ITEM NOT FOUND")
item_to_Remowe=(input("ENTER ITEM YOU WANNA REMOWE"))
new_inwentory=len(list)-int(item_to_Remowe)
print(len(new_inwentory))