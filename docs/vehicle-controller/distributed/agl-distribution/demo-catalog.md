# Demo Catalog

![AGL IVI Logo](../../../common/image/agl-ivi.png){ width="300" }  ![AGL IC Logo](../../../common/image/agl-ic.png){ width="300" }  ![AGL GW Logo](../../../common/image/agl-gw.png){ width="300" }

## AGL distribution assets

After choosing a demo, follow [Build AGL Distribution](build/index.md) to build an image for your target.

The AGL distribution provides three profiles:

- **In-Vehicle Infotainment (IVI):** A software platform for in-vehicle infotainment systems.
- **Instrument Cluster (IC):** A software platform for the graphical display portion of instrument cluster systems.
- **Gateway (GW):** A software platform that makes vehicle signals available to applications on other controllers.

| Name | Image name | Arch. Type | Overview |
| --- | --- | --- | --- |
| Flutter based IVI demo | `agl-ivi-demo-flutter` | [Basic](architecture.md#basic-architecture) | AGL IVI with a Flutter-based application runtime environment. |
| Qt6 based IVI demo | `agl-ivi-demo-qt` | [Basic](architecture.md#basic-architecture) | AGL IVI with a Qt 6-based application runtime environment. |
| Momi IVI demo | - | [Lean](architecture.md#lean-architecture) | AGL demo software for use as a guest in an integrated system. |
| Flutter based IC demo | `agl-cluster-demo-flutter` | [Basic](architecture.md#basic-architecture) | AGL Flutter IC demo built on the AGL IVI software stack using Flutter. |
| Qt based IC demo | `agl-instrument-cluster-standalone-demo` | [Lean](architecture.md#lean-architecture) | AGL IC demo built on the AGL IC software stack using Qt. |
| Slint based IC demo | `agl-instrument-cluster-standalone-demo-slint` | [Lean](architecture.md#lean-architecture) | AGL IC demo built using Slint with a Rust runtime on an experimental basis. |
| Gateway demo | `agl-gateway-demo` | [Basic](architecture.md#basic-architecture) | Shared vehicle signals for IVI and instrument cluster applications. |

The image name is the BitBake build target. Momi IVI runs as a guest in the
container demo.

### In-Vehicle Infotainment (IVI)

#### Flutter based IVI demo

![Flutter IVI dashboard](image/flutter-ivi-dashboard.png){ width="169" }  ![AGL Flutter IVI HVAC](image/flutter-ivi-hvac.png){ width="169" }  ![AGL Flutter IVI settings](image/flutter-ivi-setting.png){ width="169" }

The Flutter home screen combines the dashboard, climate controls, media player, radio, settings and app launcher. The driver can open navigation, a camera preview and a terminal as separate applications.

| Feature | Implementation and behavior |
| --- | --- |
| App launcher | The home screen requests the app list from `applaunchd`. It sends launch requests over gRPC. `applaunchd` asks systemd to start the selected application, and the AGL shell handles foreground placement. |
| Dashboard | The Flutter dashboard reads speed, engine speed, fuel level, estimated range, cabin and outside temperatures, four tire pressures and left and right child lock states. It also includes a hybrid power-flow animation. |
| Child locks | The dashboard writes left and right child lock states to KUKSA.val. These updates change the displayed state. Physical lock operation would require a vehicle-side implementation. |
| Climate controls | The HVAC screen offers separate driver and passenger temperatures, synchronized temperatures, fan speed, air conditioning, front and rear defrost, and recirculation. The app writes requests through the KUKSA.val client. |
| HVAC service | `agl-service-hvac` handles temperatures, fan speed, air conditioning, defrost and recirculation. With an open SocketCAN interface it sends temperature and fan speed data on `can0`. It publishes current values itself, so a screen update alone cannot confirm an ECU response. |
| Music | The media screen offers track selection, playlists, playback controls, seeking, repeat and shuffle. MPD (Music Player Daemon) plays local files, including sample music under `/media/pre-install`, and sends audio to PipeWire. |
| Bluetooth media | The media screen can switch to a compatible Bluetooth player. BlueZ provides device and playback control. The available controls depend on the paired device. |
| Radio | The radio screen offers tuning, forward and backward scanning, playback and presets. It controls `agl-service-radio` over gRPC. The service uses GStreamer and `pipewiresink`. Reception requires a supported tuner. The fallback backend is silent. |
| Volume and tone | The home screen controls media volume, balance, fade, bass and treble. The mixer service also handles navigation volume and mute. It writes target values to KUKSA.val and subscribes to current values. `agl-service-audiomixer` applies the settings through WirePlumber and reports volume changes back to the broker. |
| Steering wheel controls | `kuksa-can-provider` publishes volume-up, volume-down and mute switch values to the Databroker. The audio mixer responds through WirePlumber's mixer API. |
| Audio routing | PipeWire carries music, radio and navigation audio to ALSA sound devices or Bluetooth. WirePlumber manages devices, stream links and priorities. It can lower media volume during guidance. The PipeWire equalizer handles bass and treble. |
| Navigation | The separate Qt `navigation` app uses Qt Location and MapLibre for maps, destination selection and route guidance. It can simulate travel along a route. It exchanges position, heading, destination and route state through KUKSA.val. Flite and Open JTalk provide speech synthesis. |
| Positioning | The image includes gpsd and GeoClue2. Live positioning depends on the available location source. Map and route availability depend on the configured data sources. |
| Camera preview | `camera-gstreamer` displays a local camera feed. WirePlumber manages video capture, GStreamer reads from PipeWire and Wayland displays the preview. Direct V4L2 input is configurable. A compatible camera is required. |
| Profiles and units | Users can create, select and remove profiles and choose distance, temperature and tire pressure units. `StorageClient` uses the persistent storage API to save profiles and preferences in RocksDB. |
| Bluetooth settings | The home screen supports discovery, pairing, connecting, disconnecting and removing devices through BlueZ. The image also includes oFono for telephony support. |
| Network settings | The wired screen displays IP information. The Wi-Fi screen uses a sample network list and a local switch. ConnMan and the Wi-Fi supplicant provide system networking. |
| Other screens | The launcher includes a clock and a weather screen with sample forecasts. Settings include date, time and version information. The voice assistant screen is disabled by default. |
| External storage | UDisks2 and automount handle removable media. |
| Vehicle signals | The Dart `ValClient` exchanges current values and requested targets with the KUKSA.val Databroker. `agl-vss-helper` initializes 44 values and simulates six controls for display units and cruise control. |
| CAN input | `kuksa-can-provider` decodes frames using `agl-vcar.dbc` and the VSS mapping. `can-dev-helper` can create a virtual `can0` when the physical interface is absent. A sender must supply changing values for live gauges. |
| Administration | Weston Terminal, OpenSSH, CAN inspection and replay tools, system logging, SELinux and audit services are included. |


#### Qt6 based IVI demo

![Qt 6 IVI home screen](image/qt-ivi-home.png){ width="169" }

The Qt home screen and launcher run as separate processes. The launcher opens individual Qt applications for the dashboard, climate controls, music, radio, phone, messaging, settings and navigation. It also provides access to the camera preview and Weston Terminal.

| Feature | Implementation and behavior |
| --- | --- |
| Home screen | The home screen shows the clock, Bluetooth status, shortcuts and media controls. Its volume panel controls the master media level. |
| App launcher | The launcher obtains the application list from `applaunchd` and sends the selected app ID over gRPC. `applaunchd` requests the corresponding systemd unit. The AGL shell controls window activation. |
| Dashboard | The dashboard uses `libqtappfw` to subscribe to vehicle speed, engine speed and the distance unit. Its four tire pressure readings are fixed demonstration values in QML. |
| Climate controls | The HVAC app offers separate left and right temperatures and fan speed. Its interface also shows A/C, automatic mode, circulation, airflow and seat heating controls. |
| HVAC service | The Qt client sends driver temperature, passenger temperature and fan speed targets through KUKSA.val. Its seat heating and mode buttons have no corresponding requests in that client. `agl-service-hvac` sends a frame on `can0` when it has an open SocketCAN interface. Its own current-value updates cannot establish an ECU response. |
| Music | The `mediaplayer` app provides track selection, playlist playback, seeking and looping. Its MPD backend plays local music, including sample files under `/media/pre-install`. MPD (Music Player Daemon) sends audio to PipeWire. |
| Bluetooth media | The media player includes a BlueZ backend for compatible external players. Pairing and the device's supported profiles determine the available controls. |
| Radio | The radio app provides FM tuning, station scanning, playback and presets. It controls `agl-service-radio` over gRPC. GStreamer sends audio to PipeWire through `pipewiresink`. Reception requires a supported tuner. The fallback backend is silent. |
| Volume and tone | The home screen writes the requested media volume to KUKSA.val and receives current values. `agl-service-audiomixer` handles media and navigation volume, navigation mute, balance, fade, bass and treble. It uses WirePlumber's mixer API and the PipeWire equalizer. |
| Steering wheel controls | `kuksa-can-provider` publishes volume-up, volume-down and mute switch values to the Databroker. The mixer service reacts to those updates and reports the current volume back to KUKSA.val. |
| Audio routing | PipeWire routes music, radio, navigation guidance and ringtone audio to ALSA sound devices or Bluetooth. WirePlumber manages devices, links and priorities, including reducing media volume during guidance. |
| Phone | The phone app includes a dialer, contacts, recent calls and a GStreamer ringtone player. The build disables the telephony and phonebook (PBAP) message transport in `libqtappfw`. The dialer cannot place calls through that client. |
| Messaging | The messaging app provides notifications and a compose screen. The Bluetooth messaging (MAP) transport is disabled in `libqtappfw`, so the compose screen cannot send messages through it. |
| Settings | The settings app provides date and time, version information, wired and Wi-Fi network configuration, and Bluetooth controls. Its networking and Bluetooth clients use ConnMan and BlueZ. The image also includes oFono. |
| Navigation | The Qt `navigation` app uses Qt Location and MapLibre for maps, destination selection and route guidance. It supports simulated travel and exchanges position, heading, destination and route state through KUKSA.val. Flite and Open JTalk provide speech synthesis. |
| Positioning | gpsd and GeoClue2 are available. Live positioning depends on the location source. Maps and routes depend on the configured data sources. |
| Camera preview | `camera-gstreamer` displays a local camera feed. WirePlumber manages video capture, GStreamer reads from PipeWire and Wayland displays the preview. Direct V4L2 input is configurable. A compatible camera is required. |
| External storage | UDisks2 and automount handle removable media. |
| Vehicle signals | Qt applications use `VehicleSignals` and `QtKuksaClient` to access the KUKSA.val Databroker. `agl-vss-helper` initializes 44 values and simulates six controls for display units and cruise control. |
| CAN input | `kuksa-can-provider` decodes frames using `agl-vcar.dbc` and the VSS mapping. `can-dev-helper` can create a virtual `can0` when the physical interface is absent. Changing speed readings require incoming updates. |
| Administration | Weston Terminal, OpenSSH, CAN inspection and replay tools, system logging, SELinux and audit services are included. |


#### Momi IVI demo

![AGL logo](../../../common/image/agl.png){ width="169" }

Momi IVI is a Qt-based infotainment guest for the AGL container demo. It combines a home screen and Wayland compositor with three applications for navigation, local media playback and weather. Navigation appears first when its surface connects. The home screen switches between running applications.

| Feature | Implementation and behavior |
| --- | --- |
| Application startup | Guest systemd enables `momiscreen`, `mominavi`, `momiplay` and `momiweather`. The three applications start after `momiscreen`. |
| Home screen | `momiscreen` displays the AGL logo and a clock. Selecting the logo opens the application tiles. Selecting a tile expands its surface to fill the screen. The fourth tile is a settings placeholder with no corresponding application in this image. |
| Graphics and input | The Qt Quick home screen embeds a Wayland compositor. It uses EGLFS and a DRM/KMS lease from the host's DRM lease manager. The three clients use Qt Wayland, Wayland EGL and the IVI shell. The host configuration passes display devices and can expose input devices to the guest. |
| Maps | `mominavi` uses Qt Location, Qt Positioning and MapLibre. It supports panning, zooming, rotating the map, changing its orientation and returning to the current position. The default map style is retrieved over HTTPS. |
| Route planning | Pressing and holding a map location adds a destination or waypoint. The app requests a fastest driving route through the Qt Location OpenStreetMap plugin. It displays the route and lets the user start guidance or clear the waypoints. |
| Simulated guidance | The trip starts from configured coordinates in Las Vegas. The app advances a simulated vehicle along the route, shows maneuver instructions and displays progress toward the next intersection. The default speed is 60 km/h. The app uses its own position simulation. |
| Local media | `momiplay` scans the user's Music directory for MP3, WAV, MPG, MPEG, AVI, MP4 and WMV files. It builds a playlist and starts the first item automatically. The image includes `ic-container-ces2024.mp4` under `/home/root/Music`. Playback depends on the available decoders. |
| Playback controls | The player supports play, pause, previous and next items, seeking when supported, shuffle, single-item repeat and playlist repeat. It displays metadata and playback errors. Double-tapping the video toggles full-screen mode. The supplied playlist contains one item, so shuffle has no alternative item to select. |
| Multimedia and sound | The player uses Qt Multimedia. The image includes FFmpeg and GStreamer backends. The system PulseAudio service opens a configured ALSA output. Audible playback requires the host to expose the matching sound device. |
| Weather | `momiweather` shows city labels and weather icons on a world map. It requests current weather codes from Open-Meteo over HTTPS, selects day or night icons using local time offsets and displays the last update time. The first refresh is scheduled after 10 seconds, followed by 15-minute intervals. |
| Networking | The guest uses a virtual Ethernet interface connected to the host bridge. systemd-networkd requests an address through DHCP. systemd-resolved provides name resolution. Online maps, routing and weather require network access to their respective services. |
| Diagnostics | The DLT system adapter forwards journal entries through the shared DLT runtime directory when the host provides it. The image includes guest SELinux support. |

**Note.**  
The Momi IVI demo is designed for demonstration purposes. It can only run on AGL container integration.

### Instrument Cluster (IC)

#### Flutter based IC demo

![Flutter cluster with speed and engine speed gauges](image/flutter-ic.png){ width="400" }

This image runs a Flutter instrument panel and a separate network video receiver. It uses the IVI graphics and vehicle signal services. The dashboard needs changing vehicle signals to animate its gauges.

| Feature | Implementation and behavior |
| --- | --- |
| Display | `flutter-auto` renders the dashboard using Wayland and Vulkan. The dashboard fills the background. The compositor uses DRM/KMS to drive the display. |
| Gauges | The dashboard shows speed, engine speed, fuel level, coolant temperature and outside temperature. It displays the selected gear, a clock and the performance mode. The mode changes the gauge colors. |
| Lighting | The dashboard displays left and right turn signals, low and high beams, parking lights and hazard lights. |
| Driver assistance | Steering wheel switch events control the cruise indicator and toggle the lane warning icon. The dashboard also subscribes to cruise status, set speed and error signals. |
| Charging and service | The battery icon is green while charging and red otherwise. The service-due signal turns the malfunction icon red. The door and seat belt icons use that same service-due flag. |
| Signal subscription | `DashboardVssClient` subscribes to 28 paths through KUKSA VAL v1 over gRPC. These include the displayed vehicle data, display units, trunk state and steering wheel switches. The dashboard uses current values. |
| Demo values | `agl-vss-helper` supplies 44 initial values and simulates six controls for display units and cruise control. Initial speed is zero and charging is false. The helper supplies an initial state for the gauges. |
| CAN input | `kuksa-can-provider` reads SocketCAN frames from `can0` and decodes `agl-vcar.dbc` using the VSS mapping. `can-dev-helper` can create a virtual `can0`. An external sender must supply changing frames. Speed, engine speed and hazards have CAN mappings. Charging and service due require another source for live changes. |
| Video input | The receiver accepts RTP/JPEG over UDP port 5005. GStreamer decodes the stream and displays it through `waylandsink`. An external sender and network connectivity are required. |
| Video placement | The receiver requests a floating window from `agl-shell-grpc-server`. The compositor places the video over the dashboard. The installed layout specifies a 420 × 472 pixel window. |
| Audio and networking | The image includes ALSA, ConnMan, BlueZ, oFono and Bluetooth media controls through `mpris-proxy`. The dashboard and video receiver have no configured audio stream. |
| Administration | OpenSSH, CAN inspection and replay tools, system logging, SELinux and audit services are included. |

#### Qt based IC demo

![Qt cluster with navigation and media information](image/qt-ic.png){ width="400" }

The Qt reference cluster receives a simulated drive cycle from a separate service. The minimal instrument cluster stack passes the generated values to the gauges over local IPC.

| Feature | Implementation and behavior |
| --- | --- |
| Display | Qt Quick and QML use EGLFS and OpenGL ES. The application accesses DRM/KMS directly through the Qt display integration. |
| Drive simulation | The service advances a built-in table of speed, engine speed, gear and turn signal values every 10 ms. The simulation runs without a vehicle connection. |
| Local data exchange | The service maintains a data pool and sends snapshots over a Unix domain socket at a configured 16 ms interval. |
| Instruments | The display includes a speedometer, tachometer, outside temperature, gear position and left and right indicators. |
| Warning indicators | The GUI reads fields for front seat belts, doors, general warnings, engine, low battery, airbags, brakes, ABS, stability control, hill descent, immobilizer, power steering, lane departure and high beams. The drive cycle varies only a subset of these fields. |
| Views and controls | The interface has normal, driver assistance and map views, turn-by-turn graphics and menus. |
| CAN input | The service can decode SocketCAN frames into its data pool. The installed unit selects the generator and supplies no CAN interface. |
| Alarm sound | The service includes an alarm module that plays audio through ALSA. The installed startup configuration leaves playback disabled. |

**Note.**  
The instrument cluster GUI application is designed for demonstration purposes. You must replace it for production use.  
The cluster service is provided as a reference implementation. You must modify and qualify it for production use.

#### Slint based IC demo

![Slint cluster with battery charge and estimated range](image/slint-ic.png){ width="400" }

The Slint dashboard generates its own driving scenario.

| Feature | Implementation and behavior |
| --- | --- |
| Display | The Rust application renders the Slint interface with Skia. The LinuxKMS backend accesses DRM/KMS directly and uses GBM for buffers. |
| Drive simulation | The GUI polls the simulator every 50 ms. The speed trace covers acceleration, cruising and slowing down. The simulator derives power, efficiency, range and energy levels from the drive. |
| Instruments | The display shows speed, power, efficiency, average consumption, remaining range, battery and fuel levels, outside temperature, odometer, trip time, a clock, gear and readiness. The demo uses drive gear and a fixed outside temperature. |
| Turn guidance | The simulator supplies a street name, a repeating countdown to the next turn and a flashing right indicator. The GUI can display both turn directions. |
| Driver assistance | The display includes cruise speed and status, lane tracking and lane change assistance indicators. The simulation activates cruise during steady travel. |
| Lighting and warnings | The GUI supports low and high beams, parking brake, ABS, engine, oil, battery, seat belt and door indicators. The default drive uses low beams and keeps the warning indicators off. |

**Note.**  
The instrument cluster GUI application is designed for demonstration purposes. You must replace it for production use.  
The cluster service is provided as a reference implementation. You must modify and qualify it for production use.


### Gateway (GW)

#### Gateway demo

The gateway lets the IVI system and instrument cluster use vehicle signals
from a shared source. The `kuksa-dbc-feeder` decodes CAN messages and
publishes the values to the KUKSA.val Databroker on the gateway. Applications
on other controllers can subscribe to signals such as vehicle speed and
receive updates as the values change.

