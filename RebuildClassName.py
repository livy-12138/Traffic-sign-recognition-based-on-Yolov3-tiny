
import os
if __name__ == '__main__':
    input_path = "E:\yolov3-master\data\VOCdevkit\TinyData.names"
    output_path = "E:\yolov3-master\data\VOCdevkit\Class.txt"
    open(output_path, "a+").close()
    file = open(input_path, "r")
    c = file.readlines()
    for i in range(len(c)):
        with open(output_path,"a+")as f:
            f.write(str(i)+": "+c[i])
    print("Finish")

