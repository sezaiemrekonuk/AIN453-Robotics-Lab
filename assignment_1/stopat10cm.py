import rospy
from duckietown_msgs.msg import Twist2DStamped
from sensor_msgs.msg import Range

class StopAt10Cm:
    def __init__(self):
        self.pub = rospy.Publisher("~wheels_cmd", Twist2DStamped, queue_size=1)
        self.sub = rospy.Subscriber("~tof_range", Range, self.cb_range)
        self.stop_dist = 0.10 # 10 cm target

    def cb_range(self, msg):
        move = Twist2DStamped()
        if msg.range <= self.stop_dist:
            move.v = 0.0  # 0 speed for emergency stop
            rospy.loginfo("OBSTACLE IN RANGE OF 10CM")
        else:
            move.v = 0.2  # constant velocity forward if no objects
        self.pub.publish(move)

if __name__ == "__main__": # ? for ros?
    rospy.init_node("stop_at_10cm")
    node = StopAt10Cm()
    rospy.spin()