# 📡 Time-Sensitive Networking (TSN) for Industrial WSN

## 📌 Overview

This project implements a **software-based simulation of Time-Sensitive Networking (TSN)** in a Wireless Sensor Network (WSN) for **industrial applications**.

The goal is to demonstrate how TSN enables:
- Deterministic communication  
- Low latency and low jitter  
- Reliable delivery of critical data  

Traditional WSNs suffer from unpredictable delays and collisions, making them unsuitable for industrial systems. This project shows how TSN principles overcome these limitations.

---

## 🎯 Objectives

- Simulate a Wireless Sensor Network (WSN)  
- Implement time synchronization (PTP/gPTP concept)  
- Apply TSN-based time-slot scheduling  
- Support priority-based (critical) data transmission  
- Compare TSN vs Normal WSN performance  

---

## 🏭 Industrial Use Case

The system models a **smart factory environment**:

- Node 0 → Temperature Sensor  
- Node 1 → Pressure Sensor  
- Node 2 → Conveyor Monitoring  
- Node 3 → Fault Detection (Critical)  
- Node 4 → Control Unit  

Normal sensors send periodic data, while the fault detection node generates **time-critical alerts**.

---

## 🏗️ System Architecture

Sensor Nodes → TSN Scheduler → Network → Analyzer → Graphs  

Components:
- Nodes → Generate sensor data  
- Clock → Synchronizes all nodes  
- Scheduler → Controls transmission using TSN  
- Network → Simulates delay and packet loss  
- Analyzer → Computes performance metrics  

---

## ⚙️ Key Features

### ⏱️ Time Synchronization
- Global clock simulating PTP/gPTP  
- Ensures all nodes share the same time reference  

### ⏳ TSN Scheduling
- Time-slot-based transmission  
- Each node transmits only in its assigned slot  
- Eliminates collisions  

### ⚡ Priority Handling
- Critical data bypasses scheduling  
- Immediate transmission for fault alerts  

### 📊 Performance Metrics
- Latency  
- Jitter  
- Packet loss  

---

## 💻 Project Structure

tsn_wsn_project/
│
├── main.py                # Main simulation driver  
├── config.py              # Simulation parameters  
│
├── models/
│   ├── node.py            # Node behavior  
│   ├── clock.py           # Time synchronization  
│   ├── network.py         # Delay and packet loss  
│
├── tsn/
│   ├── scheduler.py       # TSN scheduling logic  
│
├── analysis/
│   ├── metrics.py         # Performance calculations  
│   ├── plotter.py         # Graph generation  
│
└── results/
    └── comparison.png     # Output graphs  

---

## 🚀 How to Run

1. Install dependencies:
pip install matplotlib numpy pandas  

2. Run the simulation:
python main.py  

---

## 📈 Results

### Normal WSN
- Random delays  
- High jitter  
- Packet collisions  
- Unreliable communication  

### TSN WSN
- Fixed latency  
- Near-zero jitter  
- No collisions  
- Guaranteed delivery of critical data  

---

## 📊 Performance Comparison

Metric | Normal WSN | TSN WSN  
------ | ----------- | --------  
Latency | High & variable | Low & fixed  
Jitter | High | Very low  
Packet Loss | Possible | Minimal  
Reliability | Low | High  

---

## 🧠 Conclusion

This project demonstrates that:

- Traditional WSN is non-deterministic and unreliable  
- TSN enables predictable communication, real-time guarantees, and industrial reliability  

Therefore, TSN is essential for Industrial Wireless Sensor Networks.

---

## 🔮 Future Scope

- Hardware implementation using ESP32 + FreeRTOS  
- Large-scale simulation using NS-3  
- Integration with industrial protocols (PROFINET, EtherCAT)  
- AI-based anomaly detection  

---

## 🎤 One-Line Summary

This project simulates a TSN-based Wireless Sensor Network that ensures deterministic, low-latency communication for industrial applications.