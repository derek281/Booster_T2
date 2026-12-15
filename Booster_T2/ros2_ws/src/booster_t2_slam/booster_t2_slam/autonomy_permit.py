"""Hold a local mouse button to authorize the fitted SDK motion bridge."""

import tkinter as tk

import rclpy
from std_msgs.msg import Bool


def main():
    with rclpy.init():
        node = rclpy.create_node("autonomy_permit")
        topics = ("/booster_t2/teleop/deadman", "/booster_t2/teleop/execute_enable",
                  "/booster_t2/autonomy/permit")
        publishers = [node.create_publisher(Bool, topic, 1) for topic in topics]
        window = tk.Tk()
        window.title("Booster T2 autonomy permit")
        button = tk.Button(window, text="Hold to permit autonomous motion", padx=24, pady=18)
        button.pack()
        held = False

        def publish(value):
            for publisher in publishers:
                publisher.publish(Bool(data=value))

        def stop(_event=None):
            nonlocal held
            held = False
            publish(False)

        def press(_event):
            nonlocal held
            held = True
            publish(True)

        def tick():
            if not rclpy.ok():
                window.quit()
                return
            if held:
                publish(True)
            window.after(100, tick)

        button.bind("<ButtonPress-1>", press)
        window.bind("<ButtonRelease-1>", stop)
        button.bind("<Leave>", stop)
        window.bind("<FocusOut>", stop)
        window.bind("<Escape>", stop)
        window.after(100, tick)
        try:
            window.mainloop()
        finally:
            if rclpy.ok():
                stop()
            node.destroy_node()
