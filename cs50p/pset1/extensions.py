dict_ext_type = {
    "gif": "image/gif",
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "png": "image/png",
    "pdf": "application/pdf",
    "txt": "text/plain",
    "zip": "application/zip"
}

filename = input("File name: ").strip().lower()
if "." not in filename:
    print("application/octet-stream")
else:
    file_extension = filename.split(".")[-1]
    if file_extension in dict_ext_type:
        print((dict_ext_type[file_extension]))
    else:
        print("application/octet-stream")
