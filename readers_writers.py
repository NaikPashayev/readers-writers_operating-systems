# Assignment 1 – Readers Writers Problem with Load Balancing
# Name: Naik Pashayev
# Student ID: 13148
# Course: Spring 2026 Principles of Operating Systems
# CRN: 20981

import threading
import time
import random
from datetime import datetime


class RWManager:
    def __init__(self):
        # three replicas of the same file
        self.replicas = [
            "Shared file before writer update",
            "Shared file before writer update",
            "Shared file before writer update"
        ]

        # number of readers currently reading each replica
        self.replica_readers = [0, 0, 0]

        self.active_readers = 0
        self.is_writer_active = False
        self.writers_waiting = 0

        self.lock = threading.Lock()
        self.condition = threading.Condition(self.lock)

        self.log_file = "log.txt"

        with open(self.log_file, "w", encoding="utf-8") as f:
            f.write("Readers-Writers Simulation Log\n")
            f.write("=" * 50 + "\n")

    def write_log(self, action, thread_name, file_index=None):
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(f"\nTime: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Thread: {thread_name}\n")
            f.write(f"Action: {action}\n")

            if file_index is not None:
                f.write(f"Replica used: {file_index}\n")

            f.write(f"Readers on each replica: {self.replica_readers}\n")
            f.write(f"Writer active: {self.is_writer_active}\n")
            f.write("Current file contents:\n")

            for i, content in enumerate(self.replicas):
                f.write(f"Replica {i}: {content}\n")

            f.write("-" * 50 + "\n")

    def start_reading(self):
        with self.condition:
            # writer gets priority, so new readers wait here
            while self.is_writer_active or self.writers_waiting > 0:
                self.condition.wait()

            # choose one of the least busy replicas
            min_readers = min(self.replica_readers)
            possible_choices = []

            for i in range(len(self.replica_readers)):
                if self.replica_readers[i] == min_readers:
                    possible_choices.append(i)

            chosen_file = random.choice(possible_choices)

            self.replica_readers[chosen_file] += 1
            self.active_readers += 1

            return chosen_file

    def stop_reading(self, file_index, reader_name):
        with self.condition:
            self.replica_readers[file_index] -= 1
            self.active_readers -= 1

            self.write_log("Reader finished", reader_name, file_index)

            if self.active_readers == 0:
                self.condition.notify_all()

    def start_writing(self):
        with self.condition:
            self.writers_waiting += 1

            # writer waits until there is no active reader or writer
            while self.is_writer_active or self.active_readers > 0:
                self.condition.wait()

            self.writers_waiting -= 1
            self.is_writer_active = True

    def stop_writing(self, new_text, writer_name):
        with self.condition:
            for i in range(len(self.replicas)):
                self.replicas[i] = new_text

            self.write_log("Writer finished updating replicas", writer_name)

            self.is_writer_active = False
            self.condition.notify_all()


def reader(manager, reader_id):
    reader_name = f"Reader-{reader_id}"

    # random arrival time for readers
    time.sleep(random.uniform(0.2, 1.5))

    file_index = manager.start_reading()

    try:
        print(f"{reader_name} is reading from Replica {file_index}")
        time.sleep(random.uniform(0.5, 1.0))
        content = manager.replicas[file_index]
        print(f"{reader_name} read: {content}")
        print(f"{reader_name} done.")
    finally:
        manager.stop_reading(file_index, reader_name)


def writer(manager, stop_event):
    write_count = 1
    writer_name = "Writer"

    while not stop_event.is_set():
        time.sleep(random.uniform(1.0, 3.0))

        print("Writer waiting to access replicas...")
        manager.start_writing()

        try:
            new_text = f"Updated by writer (version {write_count}) at {datetime.now().strftime('%H:%M:%S')}"
            print(f"{writer_name} is writing: {new_text}")

            # simulate write time
            time.sleep(random.uniform(0.8, 1.5))

            manager.stop_writing(new_text, writer_name)
            write_count += 1

        except Exception:
            with manager.condition:
                manager.is_writer_active = False
                manager.condition.notify_all()
            raise


def main():
    manager = RWManager()
    stop_event = threading.Event()

    writer_thread = threading.Thread(target=writer, args=(manager, stop_event))
    writer_thread.start()

    reader_threads = []
    total_readers = 20

    for i in range(1, total_readers + 1):
        t = threading.Thread(target=reader, args=(manager, i))
        reader_threads.append(t)
        t.start()

        # small random gap between reader threads
        time.sleep(random.uniform(0.1, 0.6))

    for t in reader_threads:
        t.join()

    stop_event.set()
    writer_thread.join()

    print("\nSimulation finished.")
    print("Check log.txt for detailed logs.")


if __name__ == "__main__":
    main()