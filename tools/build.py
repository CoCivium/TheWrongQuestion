import pathlib
b=pathlib.Path("manuscript/BOOK.md").read_text(encoding="utf-8").replace("\r\n","\n")
pathlib.Path("_book.md").write_text(b,encoding="utf-8")
print("ok")
