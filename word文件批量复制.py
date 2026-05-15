import os
import shutil

# 原始 Word 文件路径
source_file = r"/Users/qyqrhtz/Downloads/附件3：辅导员助理考核学生民主测评表(1).doc"

# 输出文件夹
output_dir = r"/Users/qyqrhtz/Desktop/word批量复制"

# 如果输出文件夹不存在，就创建
os.makedirs(output_dir, exist_ok=True)

# 复制 48 份
for i in range(1, 49):
    new_file_name = f"附件3：辅导员助理考核学生民主测评表({i:02d}).doc"
    target_file = os.path.join(output_dir, new_file_name)
    shutil.copy2(source_file, target_file)

print("复制完成！")