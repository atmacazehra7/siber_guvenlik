import random
import rclpy
from rclpy.node import Node
from example_interfaces.msg import String

class Bekci(Node):
    def __init__(self):
        super().__init__("sunucu_bekcisi")  # Düğüme ROS 2 ağındaki benzersiz adını verir
        self.pub = self.create_publisher(String, "oda_durumu", 10)  # 'oda_durumu' konusuna mesaj yayımlar
        self.create_timer(2.0, self.yayinla)  # Her 2 saniyede bir yayinla fonksiyonunu tetikler

    def yayinla(self):
        msg = String()
        msg.data = random.choice(["Kapi Kapali", "Kapi Acik!"])  # Rastgele kapı durumu seçer
        self.pub.publish(msg)  # Mesajı ağa gönderir
        self.get_logger().info(f"Durum: {msg.data}")  # Terminale bilgi basar

def main():
    rclpy.init()  # ROS 2 iletişimini başlatır
    rclpy.spin(Bekci())  # Düğümü sürekli aktif tutar
    rclpy.shutdown()  # Kapatılırken sistemi temizler
