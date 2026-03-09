# Readers–Writers Problem with Load Balancing

**Student Name:** Naik Pashayev<br>
**Student ID:** 13148<br>
**Course:** Spring 2026 Principles of Operating Systems<br>
**CRN:** 20981<br>

---

## Description

This project is a Python simulation of the **Readers–Writers synchronization problem**.

A program that demonstrates a race condition situation that has many reader threads reading shared variables and a single writer thread that occasionally writes to these variables is given. This program also explains the concept of data redundancy. In this program, the program keeps **three copies (replicas) of the same data file** to achieve better performance.

Readers may read from any replica. The program attempts to balance the load by assigning readers to the replica with the minimum number of readers.

Replicas are updated periodically by the writer thread. This writer thread is given priority, so any new readers have to wait till the write has completed.

The writer updates all three replicas simultaneously.

---

## How the program works

* Reader threads start at random times.
* Each reader reads **one replica once** and then finishes.
* The writer streams writes to primary replica continuously and asynchronously writes to other replicas with a small, random delay.
* When I would like to write, new readers must wait until I finish.
* Each operation read/write is recorded in the log file (log.txt).

---

## Files in this project

```
readers_writers.py          -> main Python program
README.md                   -> project description
log.txt                     -> log file generated when the program runs
Assignment 1 Report.docx    -> report for this assignment
```

---

## Requirements

This program only uses **Python built-in libraries**, so no need to download any other library.

Libraries used:

* threading
* time
* random
* datetime

Make sure Python 3 is installed.

Check your Python version:

```bash
python3 --version
```

---

## Running the program (MacBook)

1. Open **Terminal**

2. Navigate to the project folder

```bash
cd path/to/project_folder
```

Example:

```bash
cd ~/Desktop/ReadersWritersAssignment
```

3. Run the program

```bash
python3 readers_writers.py
```

---

## Example Output

These are the “Hello, world!” messages output from each machine running the program. If all went well, you should see at least two such lines printed in your terminal.

```
Reader-1 is reading from Replica 0
Reader-1 read: Shared file before writer update
Reader-1 done.
Writer waiting to access replicas...
Writer is writing: Updated by writer (version 1) at 12:45:03
```

At the same time, a **log file (`log.txt`)** is created.
This file records the system state after every operation.

Each log entry includes:

* timestamp
* thread name
* action performed (reader finished / writer update)
* replica accessed
* number of readers per replica
* whether the writer is active
* current contents of all replicas

---

## Summary

This program demonstrates:

* the **Readers–Writers synchronization problem**
* **writer priority**
* **load balancing across three replicas**
* **thread-safe access using locks and condition variables**
* **logging of system activity**