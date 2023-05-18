# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。
import os


def Creat_List(name):
    path = "E:\\Data_lite\\images\\" + name  # 文件夹目录
    SavePath = "E:\\Data_lite\\" + name + ".txt"
    files = os.listdir(path)  # 得到文件夹下的所有文件名称
    open(SavePath, "a+").close()
    for i in range(len(files)):
        with open(SavePath, "a+") as f:
            f.write(path +"\\"+ files[i]+"\n")

# 按间距中的绿色按钮以运行脚本。
if __name__ == '__main__':

    Creat_List("train")
    Creat_List("test")
    Creat_List("val")
    print("Finish")
