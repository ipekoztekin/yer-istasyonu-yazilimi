from PyQt5.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QLabel
)

from PyQt5.QtCore import Qt

from PyQt5.QtWebEngineWidgets import QWebEngineView


class SatelliteMap(QFrame):

    def __init__(self):
        super().__init__()

        self.latitude = 41.0082
        self.longitude = 28.9784
        self.altitude = 540
        self.speed = 7.6

        self.map_ready = False
        self.pending_position = None

        self.setStyleSheet(
            """
            QFrame{
                background:#020617;
                border-radius:15px;
                border:1px solid #1e3a5f;
            }
            """
        )

        layout = QVBoxLayout()
        layout.setSpacing(6)

        title = QLabel("🌍 UYDU KONUMU")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(
            """
            color:#38bdf8;
            font-size:20px;
            font-weight:bold;
            padding:6px;
            border:1px solid #1e3a5f;
            border-radius:10px;
            """
        )

        self.web_view = QWebEngineView()
        self.web_view.setMinimumHeight(420)

        layout.addWidget(title)
        layout.addWidget(self.web_view)

        self.setLayout(layout)

        self.web_view.loadFinished.connect(
            self.on_map_loaded
        )

        self.load_map()


    def load_map(self):

        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8" />

            <link
                rel="stylesheet"
                href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"
            />

            <script
                src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js">
            </script>

            <style>
                html, body {{
                    margin:0;
                    padding:0;
                    width:100%;
                    height:100%;
                    background:#020617;
                    overflow:hidden;
                }}

                #map {{
                    width:100%;
                    height:100%;
                }}

                .satellite-icon {{
                    font-size:28px;
                    color:#38bdf8;
                    text-shadow:0 0 10px #38bdf8;
                    transform: rotate(35deg);
                }}

                .info-box {{
                    background:rgba(2,6,23,0.88);
                    color:#e2e8f0;
                    border:1px solid #38bdf8;
                    border-radius:8px;
                    padding:8px;
                    font-size:13px;
                    line-height:1.45;
                }}
            </style>
        </head>

        <body>
            <div id="map"></div>

            <script>
                var map = L.map('map', {{
                    zoomControl: true,
                    attributionControl: true
                }}).setView([{self.latitude}, {self.longitude}], 11);

                L.tileLayer(
                    'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{{z}}/{{y}}/{{x}}',
                    {{
                        attribution: 'Esri World Imagery'
                    }}
                ).addTo(map);

                var satelliteIcon = L.divIcon({{
                    className: '',
                    html: '<div class="satellite-icon">🛰</div>',
                    iconSize: [32, 32],
                    iconAnchor: [16, 16]
                }});

                var satelliteMarker = L.marker(
                    [{self.latitude}, {self.longitude}],
                    {{
                        icon: satelliteIcon
                    }}
                ).addTo(map);

                satelliteMarker.bindPopup(
                    '<b>ANKA-1</b><br>Uydu Konumu'
                );

                var groundStation = L.marker(
                    [41.0082, 28.9784]
                ).addTo(map);

                groundStation.bindPopup(
                    '<b>Yer İstasyonu</b><br>İstanbul'
                );

                var pathPoints = [
                    [{self.latitude}, {self.longitude}]
                ];

                var satellitePath = L.polyline(
                    pathPoints,
                    {{
                        color:'#38bdf8',
                        weight:4,
                        opacity:0.95
                    }}
                ).addTo(map);

                var infoControl = L.control({{position:'topleft'}});

                infoControl.onAdd = function(map) {{
                    this._div = L.DomUtil.create('div', 'info-box');
                    this.update({self.latitude}, {self.longitude}, {self.altitude}, {self.speed});
                    return this._div;
                }};

                infoControl.update = function(lat, lon, alt, speed) {{
                    this._div.innerHTML =
                        '<b>ANKA-1</b><br>' +
                        'Lat: ' + lat.toFixed(6) + '<br>' +
                        'Lon: ' + lon.toFixed(6) + '<br>' +
                        'Alt: ' + alt + ' km<br>' +
                        'Hız: ' + speed + ' km/s';
                }};

                infoControl.addTo(map);

                function updateSatellite(lat, lon, alt, speed) {{

                    var newPosition = [lat, lon];

                    satelliteMarker.setLatLng(newPosition);

                    pathPoints.push(newPosition);

                    if (pathPoints.length > 500) {{
                        pathPoints.shift();
                    }}

                    satellitePath.setLatLngs(pathPoints);

                    map.panTo(newPosition, {{
                        animate: true,
                        duration: 0.7
                    }});

                    satelliteMarker.setPopupContent(
                        '<b>ANKA-1</b><br>' +
                        'Latitude: ' + lat.toFixed(6) + '<br>' +
                        'Longitude: ' + lon.toFixed(6) + '<br>' +
                        'Altitude: ' + alt + ' km<br>' +
                        'Speed: ' + speed + ' km/s'
                    );

                    infoControl.update(lat, lon, alt, speed);
                }}
            </script>
        </body>
        </html>
        """

        self.web_view.setHtml(html)


    def on_map_loaded(self):

        self.map_ready = True

        if self.pending_position is not None:
            lat, lon, alt, speed = self.pending_position
            self.update_position(lat, lon, alt, speed)
            self.pending_position = None


    def update_position(self, latitude, longitude, altitude, speed=7.6):

        self.latitude = latitude
        self.longitude = longitude
        self.altitude = altitude
        self.speed = speed

        if not self.map_ready:
            self.pending_position = (
                latitude,
                longitude,
                altitude,
                speed
            )
            return

        js_code = f"""
        updateSatellite(
            {latitude},
            {longitude},
            {altitude},
            {speed}
        );
        """

        self.web_view.page().runJavaScript(js_code)