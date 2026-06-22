import random


class TelemetrySimulator:

    def __init__(self):

        self.battery = 82
        self.temperature = 22
        self.signal = -62
        self.altitude = 540

        self.cpu = 40
        self.ram = 35
        self.speed = 7.6
        self.vertical_speed = -2.0

        self.latitude = 41.0082
        self.longitude = 28.9784

        self.roll = 0
        self.pitch = 0
        self.yaw = 0

        self.apam_active = False

        self.devices = {
            "gps": True,
            "mpu": True,
            "pressure": True,
            "battery_module": True,
            "communication": True
        }


    def generate(self):

        self.battery += random.uniform(-0.2, 0.1)
        self.temperature += random.uniform(-0.5, 0.5)
        self.signal += random.randint(-2, 2)

        self.cpu += random.randint(-3, 3)
        self.ram += random.randint(-2, 2)
        self.speed += random.uniform(-0.05, 0.05)

        self.vertical_speed += random.uniform(-0.8, 0.8)

        self.latitude += random.uniform(-0.005, 0.005)
        self.longitude += random.uniform(-0.005, 0.005)

        self.roll += random.uniform(-2.0, 2.0)
        self.pitch += random.uniform(-1.5, 1.5)
        self.yaw += random.uniform(-4.0, 4.0)

        self.cpu = max(0, min(100, self.cpu))
        self.ram = max(0, min(100, self.ram))
        self.speed = max(7.2, min(7.9, self.speed))
        self.vertical_speed = max(-30, min(10, self.vertical_speed))

        self.roll = max(-30, min(30, self.roll))
        self.pitch = max(-20, min(20, self.pitch))
        self.yaw = self.yaw % 360

        if self.altitude < 450:
            self.apam_active = True

        gps_health = self.calculate_gps_health()
        mpu_health = self.calculate_mpu_health()
        pressure_health = self.calculate_pressure_health()
        battery_module_health = self.calculate_battery_module_health()
        communication_health = self.calculate_communication_health()

        return {
            "battery": round(self.battery, 1),
            "temperature": round(self.temperature, 1),
            "signal": self.signal,
            "altitude": self.altitude,
            "speed": round(self.speed, 2),
            "vertical_speed": round(self.vertical_speed, 2),

            "cpu": int(self.cpu),
            "ram": int(self.ram),

            "latitude": round(self.latitude, 6),
            "longitude": round(self.longitude, 6),

            "roll": round(self.roll, 1),
            "pitch": round(self.pitch, 1),
            "yaw": round(self.yaw, 1),

            "apam_active": self.apam_active,

            "gps_health": gps_health,
            "mpu_health": mpu_health,
            "pressure_health": pressure_health,
            "battery_module_health": battery_module_health,
            "communication_health": communication_health,

            "gps_enabled": self.devices["gps"],
            "mpu_enabled": self.devices["mpu"],
            "pressure_enabled": self.devices["pressure"],
            "battery_module_enabled": self.devices["battery_module"],
            "communication_enabled": self.devices["communication"],
        }


    def calculate_gps_health(self):

        if not self.devices["gps"]:
            return {
                "score": 0,
                "status": "disabled",
                "reasons": ["GPS modülü operatör tarafından devre dışı bırakıldı."]
            }

        satellite_count = random.randint(4, 12)
        hdop = round(random.uniform(0.8, 3.5), 2)
        last_update_ms = random.randint(100, 2500)

        score = 100
        reasons = []

        if satellite_count < 6:
            score -= 30
            reasons.append("GPS uydu sayısı düşük.")

        if hdop > 2.0:
            score -= 25
            reasons.append("HDOP değeri yüksek, konum hassasiyeti düşük.")

        if last_update_ms > 1500:
            score -= 25
            reasons.append("GPS verisi gecikmeli geliyor.")

        return {
            "score": max(0, score),
            "status": "active",
            "reasons": reasons or ["GPS verisi sağlıklı alınıyor."]
        }


    def calculate_mpu_health(self):

        if not self.devices["mpu"]:
            return {
                "score": 0,
                "status": "disabled",
                "reasons": ["MPU modülü operatör tarafından devre dışı bırakıldı."]
            }

        noise_level = random.randint(5, 45)
        last_update_ms = random.randint(50, 1800)

        score = 100
        reasons = []

        if noise_level > 30:
            score -= 35
            reasons.append("MPU sensöründe gürültü seviyesi yüksek.")

        if last_update_ms > 1000:
            score -= 30
            reasons.append("MPU verisi gecikmeli geliyor.")

        return {
            "score": max(0, score),
            "status": "active",
            "reasons": reasons or ["MPU ivme ve gyro verileri sağlıklı."]
        }


    def calculate_pressure_health(self):

        if not self.devices["pressure"]:
            return {
                "score": 0,
                "status": "disabled",
                "reasons": ["Basınç sensörü operatör tarafından devre dışı bırakıldı."]
            }

        pressure_noise = random.randint(2, 35)

        score = 100
        reasons = []

        if pressure_noise > 20:
            score -= 40
            reasons.append("Basınç sensöründe dalgalanma yüksek.")

        return {
            "score": max(0, score),
            "status": "active",
            "reasons": reasons or ["Basınç sensörü sağlıklı veri üretiyor."]
        }


    def calculate_battery_module_health(self):

        if not self.devices["battery_module"]:
            return {
                "score": 0,
                "status": "disabled",
                "reasons": ["Batarya modülü operatör tarafından devre dışı bırakıldı."]
            }

        score = 100
        reasons = []

        if self.battery < 30:
            score -= 45
            reasons.append("Batarya seviyesi düşük.")

        if self.temperature > 40:
            score -= 25
            reasons.append("Batarya çevresel sıcaklığı yüksek.")

        return {
            "score": max(0, score),
            "status": "active",
            "reasons": reasons or ["Batarya modülü normal seviyede."]
        }


    def calculate_communication_health(self):

        if not self.devices["communication"]:
            return {
                "score": 0,
                "status": "disabled",
                "reasons": ["Haberleşme modülü operatör tarafından devre dışı bırakıldı."]
            }

        score = 100
        reasons = []

        if self.signal < -80:
            score -= 35
            reasons.append("Sinyal seviyesi zayıflıyor.")

        if self.signal < -90:
            score -= 35
            reasons.append("Paket kaybı riski yüksek.")

        return {
            "score": max(0, score),
            "status": "active",
            "reasons": reasons or ["Haberleşme modülü sağlıklı."]
        }


    def set_device_enabled(self, device_key, enabled):

        if device_key in self.devices:
            self.devices[device_key] = enabled