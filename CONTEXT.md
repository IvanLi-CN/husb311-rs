# HUSB311 TCPC Driver

This crate provides a reusable, register-level interface to the Hynetek
HUSB311 USB Type-C Power Delivery port controller. It deliberately stops before
USB-PD policy and application power management.

## Language

**Port controller (TCPC)**:
The port-side hardware that terminates CC, encodes and decodes BMC signalling,
and buffers Power Delivery messages. It reports events and transmits whatever
the policy layer hands it.
_Avoid_: PD stack, sink controller, policy engine

**Port-controller manager (TCPM)**:
The policy layer that constructs Power Delivery messages, chooses contracts,
and decides roles. It lives outside this crate.
_Avoid_: driver, firmware

**Port controller interface**:
The standard register layout and transport contract a TCPC exposes to its
manager, including the receive and transmit buffers and their byte counts.
_Avoid_: vendor registers, private interface

**Message**:
One Power Delivery frame as this crate transports it: a frame type, a message
header, and up to seven 32-bit data objects. It carries no negotiation or
power-selection meaning here.
_Avoid_: contract, request policy, extended message

**Frame type**:
The Start-of-Packet kind carried by a transmitted or received frame, including
the headerless Hard Reset and Cable Reset signalling.
_Avoid_: message type

**Transport buffer**:
The receive and transmit windows the controller exposes as one address range
each. The receive buffer reports its own byte count, which the driver must
trust instead of reading the whole window.
_Avoid_: FIFO, queue

**Vendor block**:
The register range above the standard port-controller interface. This driver
never reads it and writes exactly one register in it, the soft reset.
_Avoid_: private registers, extensions

**Soft reset**:
The vendor-block write that restarts the controller. After it, only the low
registers read correctly until initialization finishes.
_Avoid_: device reset, power-on reset

**Alarm versus alert**:
An alert is a latched flag the driver reads and clears; an alarm is a
continuous measurement condition the hardware raises. This driver reports the
former and does not configure the latter.
_Avoid_: interrupt status, event
