# Architecture

## Basic architecture

The basic architecture of the AGL distribution consists of a six-layer software stack, with hardware at the bottom and applications at the top.

**Table 1** provides an overview of the six layers.
**Figure 1** shows an architecture diagram featuring Flutter-based applications and the corresponding application framework.

**Table 1.** *Six-layer software stack.*

| Layer | Layer role |
| --- | --- |
| Applications | This layer consists of demo applications that show how to use the AGL platform. |
| Application frameworks | This layer provides a consistent interface for application development. AGL offers two application frameworks, one based on Flutter and the other on Qt 6. |
| Application services | This layer provides system features such as audio mixing and radio playback. Application frameworks expose each service’s functionality to applications through APIs. |
| Atomic services and system services | This layer provides atomic services such as audio playback and low-level CAN communication. It also provides system services such as the windowing system and audio management. |
| Linux kernel | DRM/KMS, audio, SocketCAN, V4L2, input, networking, storage and process management. |
| Hardware | Example processors, memory, graphics, displays, input devices, audio equipment, vehicle buses and sensors. |


[![AGL IVI architecture diagram](image/agl-ivi-architecture-flutter.svg){ width="800" }](image/agl-ivi-architecture-flutter.svg)

**Figure 1.** *AGL IVI architecture diagram using Flutter.*

The AGL architecture addresses three areas where automotive systems have distinctive requirements.

- **Graphics**  
  AGL uses Wayland as a common window system protocol. agl-compositoris an original Wayland compositor to support automotive use cases. It is developed by the AGL community. For product development, you can customize agl-compositor to meet the needs of a specific vehicle or product.
- **Audio**  
  AGL supports both audio mixing and priority-based arbitration between audio streams. When a higher-priority stream starts playing, the audio policy can mute or pause a lower-priority stream or reduce its volume. For example, a navigation prompt can temporarily reduce the volume of music.
- **Vehicle signals**  
  AGL includes KUKSA.val Databroker, which supports COVESA's Vehicle Signal Specification (VSS). VSS is emerging as a de facto standard for describing vehicle signals. Applications can use the databroker's API to access signals by their VSS paths, such as `Vehicle.Speed` for the vehicle's current speed.


### Graphics architecture

[![Graphics diagram](image/agl-ivi-graphics.svg){ width="800" }](image/agl-ivi-graphics.svg)

**Figure 2.** *Graphics architecture diagram.*

AGL supports OpenGL ES (GLES) and Vulkan for graphics rendering. It uses Wayland as a common window system protocol.

Wayland carries buffer references, window state, and input events. A Wayland client attaches a buffer to a surface and commits the surface state.
agl-compositor acts as the Wayland server. It is responsible for positioning and compositing surfaces. The client and compositor select their rendering backends independently.

The graphics diagrams show five layers. Wayland and shell clients connect directly to system services, so the graphics path bypasses the application services layer.
Rendered surfaces and shell control requests are handled by the same compositor. Its DRM backend uses libdrm to access the Linux kernel's DRM/KMS interfaces for display output.

| Component | Description  |
| --- | --- |
| Flutter | Flutter Engine 3.50.0 and flutter-auto 3.0. Flutter submits Vulkan-rendered buffers via Wayland. |
| Qt | Qt Quick / QML and Qt Wayland QPA. Qt Quick RHI supports GLES / EGL. Vulkan is also available. |
| Graphics stack | EGL, GLES, GBM, libdrm. EGL creates rendering contexts and surfaces, GLES renders graphics, GBM manages buffers and libdrm provides access to DRM/KMS. |
| Composition | agl-compositor uses libweston. |

The home screen uses agl_shell to set the background and panels. Flutter's AppLauncher and the Qt home screen use gRPC to control visibility.


### Audio architecture

[![Audio diagram](image/agl-ivi-audio.svg){ width="800" }](image/agl-ivi-audio.svg)

**Figure 3.** *Audio architecture diagram.*

PipeWire processes audio streams. WirePlumber discovers devices, links nodes, and manages priorities.
Audio volume information is exposed to applications through KUKSA.val. agl-service-audiomixer maps KUKSA signals to PipeWire mixer controls.

When volume control requests originate from hardware controls such as steering wheel volume buttons, they follow a path such as the following:  
CAN (example) → Provider → Databroker → Audiomixer → WirePlumber mixer API

Music streams flow from MPD to PipeWire. Radio audio, navigation voice guidance, and other audio streams follow the same path.

All audio streams are routed through PipeWire for output. It supports routing and policy management through WirePlumber.


| Component | Description |
| --- | --- |
| Flutter media UI and Qt mediaplayer | Both applications provide media player functionality. They use MPD and BlueZ. |
| Flutter radio UI and Qt radio | agl-service-radio provides radio tuning and playback. AGL uses RTL-SDR in its example implementation. GStreamer sends audio to pipewiresink with the Multimedia role. |
| navigation | navigation provides navigation and voice guidance functionality. The flite and jtalk scripts synthesize speech. GStreamer decodes and converts the synthesized audio before sending it to pipewiresink with the Navigation role. |
| Qt phone | Qt phone plays ringtone. |
| agl-service-audiomixer | agl-service-audiomixer receives volume and tone settings from KUKSA.val. It applies these settings to PipeWire through WirePlumber's mixer API. It also reports the current volume back to KUKSA.val so that applications can display the current volume. |
| MPD (Music Player Daemon) | MPD is a service that plays music and responds to playback commands from applications. In AGL IVI, MPD sends audio to PipeWire. |
| agl-service-radio | agl-service-radio provides radio tuning and playback. AGL uses RTL-SDR in its example implementation. GStreamer sends audio to pipewiresink with the `Multimedia` role. |
| BlueZ | BlueZ devices and profiles are managed by WirePlumber. The incoming A2DP audio stream uses the Multimedia role. HFP and HSP use the native backend.|
| ALSA (Advanced Linux Sound Architecture) | ALSA provides Linux drivers and APIs for audio playback and recording. In AGL IVI, PipeWire uses ALSA to send audio to local sound devices. |

WirePlumber runs four profiles. The policy profile links streams and applies priorities and ducking. The audio profile manages ALSA devices. The bluetooth profile manages BlueZ devices and profiles. The video-capture profile manages camera sources. PipeWire carries audio and video through the resulting graph.

The policy creates virtual sinks and loopbacks by role. The default role is Multimedia and the ducking factor is 0.2. The policy adjusts volume based on priorities such as navigation and communication. The PipeWire filter chain's eq-sink handles bass and treble. The mixer connects to PipeWire through libwireplumber and uses mixer-api, default-nodes-api and the EQ node's Props.


### Vehicle signal architecture

[![Vehicle signal](image/agl-ivi-vehicle.svg){ width="800" }](image/agl-ivi-vehicle.svg)

**Figure 4.** *Vehicle signal architecture diagram.*

AGL handles vehicle signals using the KUKSA.val infrastructure.
The KUKSA.val Databroker connects applications and services through Vehicle Signal Specification (VSS) paths. The API supports `Get`, `Set`, and `Subscribe` operations.
For more details about KUKSA.val, see the [Eclipse KUKSA website](https://eclipse-kuksa.github.io/kuksa-website/).

| Component | Description |
| --- | --- |
| KUKSA.val Databroker | The KUKSA.val Databroker lets applications and services read vehicle signals, subscribe to changes, and request settings. It tracks both the current value and the requested target for each controllable signal. |
| agl-service-audiomixer | agl-service-audiomixer receives volume and tone settings from KUKSA.val. It also reports the current volume back to KUKSA.val so that applications can display the current volume. |
| agl-vss-helper | Provides demo signal values and mocks selected actuators. |
| agl-service-hvac | Subscribes to targets for front-seat temperatures, fan speeds, air conditioning, defrosting and recirculation. It writes back current values and sends temperature and fan commands over CAN. |
| kuksa-can-provider | Decodes SocketCAN frames with a DBC file and publishes values to the broker using the VSS dbc2vss mapping.  |


### Peripheral architecture

The peripheral diagrams group components by software layer.
The agl-persistent-storage-api provides persistent data storage.
The positioning service provides position data to the navigation application.
Bluetooth, networking, and video clients connect directly to system services.

[![Peripheral](image/agl-ivi-peripherals.svg){ width="800" }](image/agl-ivi-peripherals.svg)

**Figure 5.** *Peripheral architecture diagram.*

### IVI Software Stack Variants

#### Qt IVI

The Qt IVI demo uses the same core services as the Flutter IVI demo, but organizes the user interface into separate applications. The home screen and launcher provide access to the dashboard, climate controls, media player, radio, phone, messaging, and settings.

The Qt applications use Qt Quick and QML for their user interfaces. Qt Wayland connects them to `agl-compositor`, which manages how their windows appear on the display. When the user selects an application, the launcher asks `applaunchd` to start the selected application.

The underlying services work much as they do in the Flutter IVI demo. Qt applications use `libqtappfw` to connect to these services.

[![AGL IVI Qt architecture](image/agl-ivi-architecture-qt.svg){ width="800" }](image/agl-ivi-architecture-qt.svg)

**Figure 6.** *AGL IVI architecture diagram using Qt6.*


#### Flutter-based Instrument Cluster

The agl-cluster-demo-flutter image uses the same graphics and vehicle signal services as AGL IVI. However, it is built with a smaller set of services.

The Flutter dashboard subscribes to vehicle signals through the KUKSA.val Databroker. It uses these updates to display speed, engine speed, fuel level, and gear position. When a CAN interface is available, kuksa-can-provider reads signals from the vehicle bus and publishes them to the Databroker.

The receiver uses GStreamer to decode video received over the network. agl-compositor places the video in a floating window over the dashboard.

[![AGL Flutter-Based Instrument Cluster architecture](image/agl-ic-flutter-architecture.svg){ width="800" }](image/agl-ic-flutter-architecture.svg)

**Figure 7.** *AGL IVI stack based Instrument Cluster architecture using Flutter.*


## Lean architecture

The lean architecture of the AGL distribution consists of a six-layer software stack too, with hardware at the bottom and applications at the top.

**Figure 8** shows an lean architecture diagram focusing to Instrument Cluster.

[![AGL Instrument Cluster architecture](image/agl-ic-standalone-architecture.svg){ width="800" }](image/agl-ic-standalone-architecture.svg)

**Figure 8.** *AGL distribution lean architecture.*


