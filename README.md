# Peer-to-Peer Publisher-Subscriber System

## Introduction

This project implements a peer-to-peer (P2P) topic hosting system where each peer can host, delete, and query topics via an indexing server. The indexing server acts as a central registry, maintaining the topics and the peers hosting them. The system is designed to support multiple peers running concurrently and uses asynchronous networking in Python for non-blocking operations.

## Table of Contents
- [Features](#features)
- [Components](#files)
- [Technologies](#technologies)
- [Installation](#installation)
- [Project Structure](#order)
- [Usage](#running-the-application)

## Features
- **Topic Hosting**: Peers can host topics by registering them with the index server.
- **Topic Deletion**: Peers can delete topics from the index server.
- **Topic Querying**: Peers can query the index server to find which peers are hosting specific topics.
- **Multithreading & AsyncIO**: Peers can perform asynchronous operations while running on separate threads.
- **Benchmarking**: Includes a benchmarking script to evaluate the performance of the topic querying operation.
- **Visualization**: Visualize benchmarking results using Matplotlib.

## Components
- **indexing_server.py**: Implements a Flask-based indexing server that handles topic registration, deletion, and querying.
- **peer_node.py**: Simulates a peer node that can host, delete, and query topics from the indexing server.
- **benchmark.py**: Benchmarks the query performance by simulating multiple peers querying a topic concurrently.

## Technologies
- Python 3.x : The primary programming language used for the entire project.
- Visual Studio Code (VS Code) with Python extensions (for IDE-based development)
- Flask: A lightweight web framework used to create the REST API for the indexing server (indexing_server.py).
- AsyncIO: Python's built-in library for asynchronous programming, used to handle non-blocking operations in peer_node.py and benchmark.py.
- Aiohttp: An asynchronous HTTP client/server framework used for handling HTTP requests asynchronously in peer_node.py and benchmark.py.
- Threading: Python's threading module is used to run multiple peer nodes concurrently in peer_node.py.
- Matplotlib: A plotting library used in benchmark.py to visualize benchmark results.
- Logging: Python's built-in logging module, used to log system actions and events throughout the project.
- Argparse: A module for handling command-line arguments, used in peer_node.py to configure peer nodes.
- JSON: The data format used for exchanging information between peers and the indexing server via HTTP requests.

## Installation
**Step 1: Install Python and Pip
Make sure you have Python 3.x and pip installed.

For Ubuntu/Debian:

bash
[Copy code]
sudo apt update
sudo apt install python3 python3-pip

For CentOS/Fedora:

bash
[Copy code]
sudo yum install python3 python3-pip

Verify installation:

bash
[Copy code]
python3 --version
pip3 --version

**Step 2: Install Required Libraries

Use pip to install Flask, AIOHTTP, and Matplotlib:

bash
[Copy code]
pip3 install flask aiohttp matplotlib

(or)

pip3 install -r requirements.txt
from the document made in the PA2 zip file.

## Project Structure
- `indexing_server.py`: Implements the server that registers, unregisters, and queries topics.
- `peer_node.py`: Peer-side logic for hosting, deleting, and querying topics.
- `benchmark.py`: Script to measure performance of querying topics with multiple peers.

## Usage
--**Step 1**: Start the Indexing Server

Run the indexing server to handle topic management:

bash
[Copy code]
python3 indexing_server.py
The server will start at http://127.0.0.1:5000.

--**Step 2**: Start Peer Nodes

To start a peer node, use the following command:

bash
[Copy code]
python3 peer_node.py --peer-id <PEER_ID> --index-server-url http://127.0.0.1:5000

For example:

bash
[Copy code]
python3 peer_node.py --peer-id peer1 --index-server-url http://127.0.0.1:5000

The peer will be prompted for actions like host, delete, query, or exit.

--**Step 3**: Benchmark the System

Run the benchmark script to measure the average query time for different numbers of peers:

bash
[Copy code]
python3 benchmark.py

This will simulate multiple peers querying the indexing server and plot the results using Matplotlib.
------------------------------------------------------------------------------------------------------------------------------------------