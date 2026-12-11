lst_valid_extensions = ["gif", "jpg", "jpeg", "png", "pdf", "txt", "zip"]

dict_ext_type = {
    "gif": "image/gif",
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "png": "image/png",
    "pdf": "application/pdf",
    "txt": "application/text",
    "zip": "application/zip"
}

filename = input("File name: ").strip().lower()

file_extension = filename.split(".")[-1]
print("File extension:", file_extension)
if file_extension in lst_valid_extensions:
    print((dict_ext_type[file_extension]))
else:
    print("application/octet-stream")
