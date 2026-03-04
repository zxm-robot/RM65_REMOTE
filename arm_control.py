import sys
import threading
import time
from robotic_arm_package.robotic_arm import *
import keyboard

# 机械臂连接参数
ROBOT_IP = "192.168.1.18"
ROBOT_PORT = 8080
STEP_JOINT = 1        # 关节步进角度（度）
STEP_POS = 0.003      # 位置步进距离（米）
STEP_ORT = 0.01      # 姿态步进弧度（弧度）
SPEED = 20            # 速度比例
BLOCK = 1             # 阻塞模式

# 关节按键映射
JOINT_INC_KEYS = ['1', '2', '3', '4', '5', '6']
JOINT_DEC_KEYS = ['7', '8', '9', '0', 'o', 'p']
# 位置按键映射
POS_KEYS = {
    'up':    ('RM_Z_DIR_E', STEP_POS),
    'down':  ('RM_Z_DIR_E', -STEP_POS),
    'left':  ('RM_Y_DIR_E', -STEP_POS),
    'right': ('RM_Y_DIR_E', STEP_POS),
    '[':     ('RM_X_DIR_E', STEP_POS),
    ']':     ('RM_X_DIR_E', -STEP_POS)
}
# 姿态按键映射
ORT_KEYS = {
    'q': ('RM_RX_ROTATE_E', STEP_ORT),
    'w': ('RM_RX_ROTATE_E', -STEP_ORT),
    'e': ('RM_RY_ROTATE_E', STEP_ORT),
    'r': ('RM_RY_ROTATE_E', -STEP_ORT),
    't': ('RM_RZ_ROTATE_E', STEP_ORT),
    'y': ('RM_RZ_ROTATE_E', -STEP_ORT)
}

# 模式枚举
MODE_JOINT = 0
MODE_POS = 1
MODE_ORT = 2
mode = MODE_JOINT

# teach_type 枚举
class rm_pos_teach_type_e:
    RM_X_DIR_E = 0
    RM_Y_DIR_E = 1
    RM_Z_DIR_E = 2
class rm_ort_teach_type_e:
    RM_RX_ROTATE_E = 0
    RM_RY_ROTATE_E = 1
    RM_RZ_ROTATE_E = 2

def print_mode():
    if mode == MODE_JOINT:
        print("当前模式：关节点动")
    elif mode == MODE_POS:
        print("当前模式：位置点动")
    elif mode == MODE_ORT:
        print("当前模式：姿态点动")

def main():
    arm = Arm(RM65,"192.168.3.65")
    # handle = arm.rm_create_robot_arm(ROBOT_IP, ROBOT_PORT)
    # print(f"机械臂连接成功，ID: {handle.id}")
    print_mode()
    try:
        while True:
            # 模式切换
            if keyboard.is_pressed('f1'):
                global mode
                mode = MODE_JOINT
                print_mode()
                time.sleep(0.1)
            elif keyboard.is_pressed('f2'):
                mode = MODE_POS
                print_mode()
                time.sleep(0.1)
            elif keyboard.is_pressed('f3'):
                mode = MODE_ORT
                print_mode()
                time.sleep(0.1)
            # 关节点动
            if mode == MODE_JOINT:
                for i, k in enumerate(JOINT_INC_KEYS):
                    if keyboard.is_pressed(k):
                        print(f"joint{i+1} 增加 {STEP_JOINT}°")
                        arm.Joint_Step_Cmd(i+1, STEP_JOINT, SPEED, BLOCK)
                        time.sleep(0.01)
                for i, k in enumerate(JOINT_DEC_KEYS):
                    if keyboard.is_pressed(k):
                        print(f"joint{i+1} 减小 {STEP_JOINT}°")
                        arm.Joint_Step_Cmd(i+1, -STEP_JOINT, SPEED, BLOCK)
                        time.sleep(0.01)
            # 位置点动
            elif mode == MODE_POS:
                for k, (teach_type, step) in POS_KEYS.items():
                    if keyboard.is_pressed(k):
                        print(f"末端 {teach_type} 步进 {step}m")
                        arm.Pos_Step_Cmd(getattr(rm_pos_teach_type_e, teach_type), step, SPEED, BLOCK)
                        time.sleep(0.01)
            # 姿态点动
            elif mode == MODE_ORT:
                for k, (teach_type, step) in ORT_KEYS.items():
                    if keyboard.is_pressed(k):
                        print(f"末端 {teach_type} 步进 {step}rad")
                        arm.Ort_Step_Cmd(getattr(rm_ort_teach_type_e, teach_type), step, SPEED, BLOCK)
                        time.sleep(0.01)
    except KeyboardInterrupt:
        print("退出程序，断开机械臂连接。")
        # arm.rm_delete_robot_arm()
        sys.exit(0)

if __name__ == "__main__":
    main()
