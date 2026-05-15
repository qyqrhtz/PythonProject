import os
import shutil

files = os.listdir('/Users/qyqrhtz/Downloads')
#print(files,"\n")
os.makedirs('/Users/qyqrhtz/Downloads/文档',exist_ok = True)
os.makedirs('/Users/qyqrhtz/Downloads/图片',exist_ok = True)
os.makedirs('/Users/qyqrhtz/Downloads/应用程序',exist_ok = True)
# for file in files:
#   path = os.path.join('/Users/qyqrhtz/Downloads', file)
#   filename = os.path.splitext(file)
#   print(filename)
#   print(path)
for file in files:
  path = os.path.join('/Users/qyqrhtz/Downloads', file)
  if os.path.isdir(path):
    continue
  filename = os.path.splitext(file)
  if filename[1] == '.doc' or filename[1] == '.pdf'or filename[1] == '.docx'or filename[1] == '.xlsx'or filename[1] == '.xls' :
    shutil.move(path, "/Users/qyqrhtz/Downloads/文档")
  elif filename[1] == '.jpg' or filename[1] == '.jpeg' or filename[1] == '.png' :
    shutil.move(path, "/Users/qyqrhtz/Downloads/图片")
  elif filename[1] == '.app' or filename[1] == '.dmg' :
    shutil.move(path, "/Users/qyqrhtz/Downloads/应用程序")
