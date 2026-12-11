lst_valid_extensions = ["gif", "jpg", "jpeg", "png", "pdf", "txt", "zip"]

dict_ext_type = {
    "gif": "image",
    "jpg": "image",
    "jpeg": "image",
    "png": "image",
    "pdf": "application",
    "txt": "application",
    "zip": "application"
}

filename = input("File name: ").strip().lower()
if filename.count(".") == 1:
   file_extension = filename.split(".")[1]
   file_name = filename.split(".")[0]
   if file_name.strip() == "":
         print("application/octet-stream")
   else:
       if file_extension in lst_valid_extensions:
        print((dict_ext_type[file_extension])+"/"+file_extension)
       else:
        print("application/octet-stream")
else:
    print("application/octet-stream")