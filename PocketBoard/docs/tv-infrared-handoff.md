# TV control through a USB infrared transmitter

Owner discussion, 29 December 2026. Status: awaiting hardware. Ian expects to revisit around 8 January 2027; the saved listing showed 11–18 January. Actual arrival determines when bench testing can begin.

## What the owner wants

Use PocketBoard on a Pixel 8 Pro to operate an RCA RTU4300, a 43-inch 4K/60 Hz bedroom TV acquired without its remote. The immediate need is switching between the PC and Nintendo Switch. The TV's physical controls highlight inputs, but the owner has not found a reliable way to confirm a selection. HDMI 4 works with the Switch; it is physically above HDMI 3 on the side panel. Verify other port labels on this unit. A PS5 is currently elsewhere and is a possible later source.

The intended path is **phone → existing PocketBoard Windows receiver on the HP → USB IR transmitter aimed at the TV → TV**. The EliteDesk 800 G6 Desktop Mini runs Windows 10 and has three DisplayPort outputs. A BENFEI 6-foot DP-to-HDMI 4K/60 cable (000394grey-6f, ASIN B0DK7L3VSZ) was in transit for picture and audio. The cable and the IR control path work independently. Waking a console may switch inputs through CEC; PC wake/input switching has not been demonstrated. The RCA has no known network remote interface. No Roku box or Apple TV is connected to serve as a bridge. The project needs no TV firmware modifications.

## Hardware and confidence

- Selected candidate: [AliExpress item 1005012636991086](https://www.aliexpress.com/item/1005012636991086.html), black USB-C phone IR transmitter, YOUHUI Intelligent Digital Store. Saved offer: C$1.75 plus C$6.86 standard shipping = C$8.61 before tax. Listing title specifies Type-C although generic description mentions Lightning; inspect delivered connector.
- A verified buyer of the black variant reported on 20 November that the Ocrustar Android app recognized it over USB OTG, controlled a TV across the room and learned buttons from another remote. This is buyer testimony for the listing. The chipset, USB identifiers, Windows driver compatibility, RCA profile and direct HDMI commands remain unverified. No original RCA handset is available for learning.
- Identifiable alternative considered: [A26Z Ocrustar listing](https://www.aliexpress.com/item/1005012101477171.html), quoted C$11.68 before delivery. Do not assume the two listings contain identical electronics.
- The earlier USB-powered repeater cables merely relay another handset's signal; a receiver-only PC adapter also cannot originate commands. BroadLink RM4C Mini was the local-Wi-Fi fallback (about C$21 new, supported by [python-broadlink](https://github.com/mjg59/python-broadlink)). M5Stack NanoC6 has an onboard emitter but needs firmware. A dedicated RTU4300 replacement handset remains an independent fallback. DDC/CI, CEC and automatic input sensing were discussed but never verified on this installation.

## Prior art and RCA profiles

[iRemote](https://github.com/deadboy18/iRemote) documents Windows USB transmission, WinUSB setup, raw/file-based commands, and learning. The [Ocrustar driver](https://github.com/deadboy18/Ocrustar-USB-IR) documents a D226 with VID:PID **045C:02AA**. The separate [Tiqiaa implementation](https://github.com/deadboy18/Tiqiaa-USB-IR-Windows) targets **10C4:8468**. These IDs identify candidates to compare with the delivered device. Confirm actual driver behavior and license/attribution at the revision selected before incorporating code. Start with an existing utility for a bench test.

The vendor's [Android manual](https://app.elksmart.com/page1000366) describes matching appliance profiles. Try the RCA TV bank. For PC-side data, search [Flipper-IRDB](https://github.com/Lucaslhm/Flipper-IRDB) and [irdb](https://github.com/probonopd/irdb). A [replacement remote listing](https://www.shopjimmy.com/rca-remote-control-for-rled6090-rtu4002-rtu6549-c-rtu5540-b-rlded4016a-h-rtu4300/) cross-lists RLED6090 and RTU4002 with RTU4300; those are search leads, not confirmed code matches. Record the source, format, address, command and observed function for each working code.

## Arrival checklist

1. Photograph or transcribe the dongle markings. On the Pixel, try the Ocrustar app and RCA profiles with the TV on. Test mute twice or volume down/up while aiming at the TV's IR sensor. Record the profile and observed change. Other-device learning can test the receiver but cannot supply this TV's missing handset codes.
2. Plug it into a data-capable port on the HP. In Device Manager → device Properties → Details → Hardware Ids, record VID/PID, interface and current driver. Match against upstream documentation before changing anything. If WinUSB is required, select only the identified dongle interface. Record any USB adapter or extension needed for line of sight.
3. Use the matched desktop utility to transmit one reversible command. Confirm the **TV's own volume display** changes. Record the working code and driver configuration; a successful USB write alone proves only that the host sent data.
4. Test Input/Source, arrows, OK and Back. Verify a round trip from Switch to the live PC input and back. Test discrete HDMI 3/4 commands separately if available. If the TV only offers menu navigation, expose those controls first; record menu order, starting state and timing before relying on a macro.
5. Record which commands survive unplug/replug and receiver restart. Capture power, mute, volume, menu/picture access, repeat behavior and supported input selection individually. One-way IR has no TV-state acknowledgement. Mark toggle-only power and unverified commands accordingly.

## PocketBoard integration after a successful bench test

Extend the current Android app and .NET Windows tray receiver through their existing paired, pinned-TLS command channel. Discovery uses UDP 38477 and the receiver uses TCP 38476. The Windows host must be awake and receiving. Use an explicit TV action group so existing Windows volume, mute, media keys, keyboard and touchpad retain their behavior. Offer TV controls in a secondary panel so the keyboard-open layout remains usable. These UI and protocol details are proposals for implementation.

Map bounded TV actions to a verified local RCA profile. Respect receiver pause/revocation. For missing hardware, unsupported IDs, unknown profiles or an older receiver, surface a useful unavailable status and keep ordinary PocketBoard input functional. Distinguish command transmission from observed TV state. If range permits, the USB dongle can stay at the HP; otherwise reposition it on a data extension facing the TV. Phone-direct IR is a fallback if Android works but Windows support fails. Input-and-launch macros can follow reliable manual input switching.

First end-to-end acceptance: from the Pixel, change the physical RCA input via the HP, see the intended source appear, and switch back; then confirm the existing Windows media controls still target Windows. Capture observed results here with device IDs, driver/tool revision, working profile and outstanding limitations.
