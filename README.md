# CN-Project-Socket-programing-using-python-TCP-UDP-File-transfer

# Python Networking Suite

**TCP • UDP • File Transfer with Flask Interface**

## Overview

This repository contains a comprehensive **Python networking project** that demonstrates core concepts of **computer networks** using **socket programming**.
The project includes implementations of **TCP echo communication**, **UDP echo communication**, **TCP-based file transfer**, and an **interactive Flask web application** that unifies all functionalities into a single interface.

The project is designed for **academic learning**, **practical networking labs**, and **demonstration purposes**.

---

## Key Features

* TCP Echo Server & Client (connection-oriented communication)
* UDP Echo Server & Client (connectionless communication)
* TCP File Transfer (client → server)
* Flask-based web interface for interaction
* Multi-threaded server execution
* Real-time server and client logs
* Clean and modular Python code

---

## Technologies Used

* **Python 3**
* **Socket Programming**
* **Flask (Web Framework)**
* **Threading**
* **HTML (Flask Templates)**

---

## Project Structure

```
├── app.py                  # Flask web application (TCP, UDP, File server)
├── tcp_echo_server.py      # TCP Echo Server
├── tcp_echo_client.py      # TCP Echo Client
├── udp_echo_server.py      # UDP Echo Server
├── udp_echo_client.py      # UDP Echo Client
├── tcp_file_server.py      # TCP File Receiver
├── tcp_file_client.py      # TCP File Sender
├── templates/
│   └── index.html          # Web interface
├── received_file.txt       # File received via TCP
├── README.md
```

---

## How It Works

### TCP Echo Communication

* Server listens on a TCP socket
* Client establishes a persistent connection
* Messages sent by the client are echoed back by the server

### UDP Echo Communication

* Uses connectionless UDP sockets
* Messages are sent without session establishment
* Server immediately echoes received messages

### TCP File Transfer

* Client sends a file in binary chunks
* Server receives and stores the file locally
* Demonstrates reliable data transfer using TCP

### Flask Web Interface

* Allows users to select TCP, UDP, or File Transfer mode
* Displays real-time logs for both server and client
* Manages networking threads in the background

---

## Installation & Setup

### Prerequisites

* Python 3.8 or later
* pip package manager

### Install Dependencies

```bash
pip install flask
```

### Run the Web Application

```bash
python app.py
```

### Open in Browser

```
http://127.0.0.1:5000
```

---

## Running Individual Programs

### Start TCP Echo Server

```bash
python tcp_echo_server.py
```

### Run TCP Echo Client

```bash
python tcp_echo_client.py
```

### Start UDP Echo Server

```bash
python udp_echo_server.py
```

### Run UDP Echo Client

```bash
python udp_echo_client.py
```

### Start TCP File Server

```bash
python tcp_file_server.py
```

### Run TCP File Client

```bash
python tcp_file_client.py
```

---

## Learning Objectives

* Understand differences between **TCP and UDP**
* Implement **client–server architecture**
* Learn **socket lifecycle and data transmission**
* Practice **file transfer using TCP**
* Integrate networking with a **web application**
* Apply **multithreading** in Python

---

## Use Cases

* Computer Networks Lab
* Semester / Mini Project
* Viva or Practical Demonstration
* Python Socket Programming Practice

---

## Group Members
Haseeb Ahmed
Moiz Ali
Abdul Bisat
Diyan Ghani Khan
Jumma Khan
Computer Science Students
Interests: Networking, Python, Systems Programming

---

## License

This project is provided for **educational purposes only**.
Free to use, modify, and learn from.
