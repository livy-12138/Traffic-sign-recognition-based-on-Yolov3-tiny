##############################################
### 向长幸毕业设计<<交通标志识别>>示例文件使用指南 ###
##############################################


###################################主要文件介绍###############################################
##可执行文件##
##train.py  -- 训练
##detect_and_classfy -- 预测与分类
##UI.py -- Qt交互界面
##RebuildClassName.py -- 重新编写类别枚举
##CreatNameList.py -- 根据图片和标签名称创建名称列表

##数据集(约1G的TT100K数据集,共131类)##
##图片 -- data\VOCdevkit\images
##标记 -- data\VOCdevkit\labels
##类别枚举 -- data\VOCdevkit\TinyData.names
##yaml -- data\TSR.yaml(基于coco.yaml进行修改)

##权重##
##yaml -- models\TSR_yolov3-tiny.yaml(基于yolov3-tiny.yaml修改)
##权重 -- yolov3-tiny.pt
##训练后的权重 -- runs\train\exp7\weights\best.pt(best.pt是经过100次epoch之后的最好的模型权重)

##训练结果##
##权重 runs\train\exp7\weights
##参数变化图 runs\train\exp7

##UI.py识别结果##
##输入 -- input
##输出 -- output\exp

#########################################使用################################################
#1.使用requirements.txt进行环境的安装
#pip install -r requirements.txt
#2.使用train.py开始训练
#3.使用UI.py开始识别