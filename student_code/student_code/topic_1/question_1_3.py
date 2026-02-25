import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

# TODO: Q1.3
class TutorialTopic_1_3(Node):
    def __init__(self):
        super().__init__('tutorial_node_q_1_3')
        ### STUDENT CODE HERE
        self.publisher_ = self.create_publisher(
            Int32,
            "/tutorial/counter25",
            10
        )
        ### END STUDENT CODE
        
        # This calls the function timer_callback every 0.01 second
        self.timer = self.create_timer(0.01, self.timer_callback)

        self.count = 0
    
    def timer_callback(self):
        if self.count <= 25:
            msg = Int32()
            msg.data = self.count
            self.publisher_.publish(msg)
            
            # Increment for the next time the timer fires
            self.count += 1
        else:
            pass

def main(args=None):
    rclpy.init(args=args)
    node = TutorialTopic_1_3()
    rclpy.spin(node)
