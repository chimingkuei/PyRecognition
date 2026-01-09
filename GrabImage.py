import cv2

# 定义鼠标点击回调函数
def save_image(event, x, y, flags, param):
    global frame
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.imwrite("captured_image.bmp", frame)
        print("图像已保存为 captured_image.bmp。")

rtsp_url = "rtsp://admin0930:Asher19910930@192.168.0.130/stream2"

# 初始化内置相机
cap = cv2.VideoCapture(rtsp_url)
# cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
# cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)
# 检查相机是否成功打开
if not cap.isOpened():
    print("无法打开相机。")
    exit()

# 创建窗口并设置鼠标点击回调
cv2.namedWindow('Camera')
cv2.setMouseCallback('Camera', save_image)

while True:
    # 读取图像
    ret, frame = cap.read()

    # 显示图像
    cv2.imshow('Camera', frame)

    # 检测按键事件
    key = cv2.waitKey(1) & 0xFF

    # 如果按下 'q' 键，退出循环
    if key == ord('q'):
        break

# 释放相机资源
cap.release()
cv2.destroyAllWindows()
