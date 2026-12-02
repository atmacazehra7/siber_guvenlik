import rclpy
from rclpy.node import Node
from example_interfaces.msg import String

class Alarm(Node):
    def __init__(self):
        super().__init__("guvenlik_merkezi")  # Düğüme ROS 2 ağındaki benzersiz adını verir
        self.create_subscription(String, "oda_durumu", self.kontrol, 10)  # 'oda_durumu' konusunu dinler, veri gelince kontrol'ü çalıştırır

    def kontrol(self, msg):
        if "Acik" in msg.data:
            self.get_logger().warn("ALARM! Izinsiz giris!")  # Kapı açıksa ekrana sarı uyarı basar
        else:
            self.get_logger().info("Oda guvenli.")  # Kapı kapalıysa normal bilgi basar

def main():
    rclpy.init()  # ROS 2 iletişimini başlatır
    rclpy.spin(Alarm())  # Düğümü sürekli dinlemede tutar
    rclpy.shutdown()  # Kapatılırken sistemi temizler
