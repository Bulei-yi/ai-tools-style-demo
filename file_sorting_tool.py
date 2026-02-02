import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

# 创建主窗口
class FileSorterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("文件整理工具")
        self.geometry("500x300")

        # 文件夹路径展示
        self.folder_path = tk.StringVar()

        # 添加文件夹选择区域
        self.create_widgets()

    def create_widgets(self):
        # 路径选择标签
        tk.Label(self, text="选择文件夹：").pack(pady=10)
        path_entry = tk.Entry(self, textvariable=self.folder_path, width=40)
        path_entry.pack(pady=5)

        # 浏览按钮
        browse_button = tk.Button(self, text="浏览", command=self.select_folder)
        browse_button.pack(pady=5)

        # 整理按钮
        sort_button = tk.Button(self, text="开始整理", command=self.sort_files)
        sort_button.pack(pady=20)

    def select_folder(self):
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            self.folder_path.set(folder_selected)

    def sort_files(self):
        folder = self.folder_path.get()
        if not folder:
            messagebox.showwarning("警告", "请选择一个文件夹！")
            return

        # 分类规则
        categories = {
            "图片": [".jpg", ".png", ".gif"],
            "文档": [".docx", ".pdf", ".txt"],
            "视频": [".mp4", ".avi"],
            "压缩包": [".zip", ".rar"],
            "其他": []
        }

        # 遍历文件分类
        for filename in os.listdir(folder):
            filepath = os.path.join(folder, filename)
            if os.path.isfile(filepath):
                dest_folder = "其他"
                for category, extensions in categories.items():
                    if any(filename.lower().endswith(ext) for ext in extensions):
                        dest_folder = category
                        break

                # 移动文件
                target_dir = os.path.join(folder, dest_folder)
                os.makedirs(target_dir, exist_ok=True)
                shutil.move(filepath, os.path.join(target_dir, filename))

        messagebox.showinfo("完成", "文件整理完成！")

# 运行程序
if __name__ == "__main__":
    app = FileSorterApp()
    app.mainloop()
