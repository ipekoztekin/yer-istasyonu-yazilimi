class AlarmEngine:

    def __init__(self):

        self.confirmation_limit = 3
        self.active_alarm_keys = set()
        self.counters = {}


    def check(self, data):

        detected = []

        self.check_thresholds(data, detected)
        self.check_health(data, detected)
        self.check_apam(data, detected)

        return self.confirm_alarms(detected)


    def check_thresholds(self, data, detected):

        battery = data["battery"]
        temperature = data["temperature"]
        signal = data["signal"]
        cpu = data["cpu"]
        ram = data["ram"]
        vertical_speed = data.get("vertical_speed", 0)

        if battery < 20:
            detected.append({
                "key": "battery_critical",
                "level": "critical",
                "message": f"Batarya kritik seviyede: %{battery}"
            })

        elif battery < 30:
            detected.append({
                "key": "battery_warning",
                "level": "warning",
                "message": f"Batarya uyarı seviyesinde: %{battery}"
            })

        if temperature > 45:
            detected.append({
                "key": "temperature_critical",
                "level": "critical",
                "message": f"Sıcaklık kritik seviyede: {temperature} °C"
            })

        elif temperature > 38:
            detected.append({
                "key": "temperature_warning",
                "level": "warning",
                "message": f"Sıcaklık yükseliyor: {temperature} °C"
            })

        if signal < -95:
            detected.append({
                "key": "signal_critical",
                "level": "critical",
                "message": f"Haberleşme sinyali kritik: {signal} dBm"
            })

        elif signal < -80:
            detected.append({
                "key": "signal_warning",
                "level": "warning",
                "message": f"Haberleşme sinyali zayıf: {signal} dBm"
            })

        if cpu > 90:
            detected.append({
                "key": "cpu_critical",
                "level": "critical",
                "message": f"CPU kullanımı kritik: %{cpu}"
            })

        elif cpu > 80:
            detected.append({
                "key": "cpu_warning",
                "level": "warning",
                "message": f"CPU kullanımı yüksek: %{cpu}"
            })

        if ram > 90:
            detected.append({
                "key": "ram_critical",
                "level": "critical",
                "message": f"RAM kullanımı kritik: %{ram}"
            })

        elif ram > 80:
            detected.append({
                "key": "ram_warning",
                "level": "warning",
                "message": f"RAM kullanımı yüksek: %{ram}"
            })

        if vertical_speed < -25:
            detected.append({
                "key": "descent_critical",
                "level": "critical",
                "message": f"Aşırı düşüş hızı algılandı: {vertical_speed} m/s"
            })

        elif vertical_speed < -15:
            detected.append({
                "key": "descent_warning",
                "level": "warning",
                "message": f"Düşey hız uyarı seviyesinde: {vertical_speed} m/s"
            })


    def check_health(self, data, detected):

        health_items = [
            ("gps_health", "GPS"),
            ("mpu_health", "MPU"),
            ("pressure_health", "Basınç sensörü"),
            ("battery_module_health", "Batarya modülü"),
            ("communication_health", "Haberleşme modülü")
        ]

        for key, name in health_items:

            health = data.get(key)

            if not health:
                continue

            score = health["score"]
            status = health["status"]
            reasons = ", ".join(health["reasons"])

            if status == "disabled":
                detected.append({
                    "key": f"{key}_disabled",
                    "level": "warning",
                    "message": f"{name} devre dışı: {reasons}"
                })

            elif score < 40:
                detected.append({
                    "key": f"{key}_critical",
                    "level": "critical",
                    "message": f"{name} sağlığı kritik: %{score}. Sebep: {reasons}"
                })


    def check_apam(self, data, detected):

        if data.get("apam_active", False):
            detected.append({
                "key": "apam_active",
                "level": "warning",
                "message": "APAM aktivasyonu algılandı."
            })


    def check_watchdog(self, telemetry_elapsed_seconds):

        detected = []

        if telemetry_elapsed_seconds > 5:
            detected.append({
                "key": "telemetry_timeout_critical",
                "level": "critical",
                "message": f"Telemetri akışı kesildi. Son veri {telemetry_elapsed_seconds:.1f} saniye önce alındı."
            })

        elif telemetry_elapsed_seconds > 3:
            detected.append({
                "key": "telemetry_timeout_warning",
                "level": "warning",
                "message": f"Telemetri akışı gecikiyor. Son veri {telemetry_elapsed_seconds:.1f} saniye önce alındı."
            })

        return self.confirm_alarms(detected)


    def confirm_alarms(self, detected):

        confirmed_alarms = []
        current_keys = {alarm["key"] for alarm in detected}

        for alarm in detected:

            key = alarm["key"]

            if key not in self.counters:
                self.counters[key] = 0

            self.counters[key] += 1

            if self.counters[key] >= self.confirmation_limit:

                if key not in self.active_alarm_keys:

                    self.active_alarm_keys.add(key)
                    confirmed_alarms.append(alarm)

        for key in list(self.counters.keys()):

            if key not in current_keys:
                self.counters[key] = 0

                if key in self.active_alarm_keys:
                    self.active_alarm_keys.remove(key)

        return confirmed_alarms