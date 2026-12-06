# Android Compute Prototype

A small Python learning project that benchmarks one calculation across a Windows laptop and an Android phone running Termux. It splits a sum-of-squares range between the two devices, measures several split ratios, and verifies the result.

This demonstrates one distributed-computing experiment. It does not speed up games or arbitrary applications; USB and network communication overhead may make a split run slower than a laptop-only calculation.

## How it works

- `main.py` reads the range size and benchmark count, then reports timings.
- `raspredelenie.py` measures phone shares of 0%, 25%, 50%, 75%, and 100%, then chooses the fastest median.
- `client.py` sends the phone its portion of the calculation.
- `protocol.py` exchanges one bounded JSON request and response over TCP.
- `server.py` runs the worker in Termux.
- `zadachi.py` contains the calculation and input validation.
- `config.py` contains the connection and input limits.

## Requirements

- Windows laptop with Python 3 and Android Platform Tools (`adb`).
- Android phone with Termux and Python installed (`pkg install python`).
- USB debugging enabled and the phone's connection accepted on the laptop.

The Python code uses only the standard library.

## Run

1. Transfer this project folder to a location accessible from Termux, then open that folder in Termux.
2. Start the worker on the phone:

   ```sh
   python server.py
   ```

3. Connect the phone to the laptop by USB. In the project folder on Windows, run:

   ```bat
   connect-phone.bat
   ```

   This checks ADB and forwards port 5000 over USB.

4. Start the benchmark on Windows:

   ```bat
   run-laptop.bat --count 2000000 --repeats 3
   ```

   `--start` selects the first number, `--count` sets the number of values, and `--repeats` sets how many timing runs are made for each split. The default range starts at 0 and contains 2,000,000 values.

## Connection and limitations

The worker listens on `127.0.0.1` and is intended to be reached through the USB ADB reverse tunnel. The protocol has no authentication, so keep it on the local USB setup; do not bind it to a public or shared network. The program stores no user data or credentials.

The benchmark covers only a sum of squares. Results depend on both devices and the cost of sending work between them. This is a prototype, not a general-purpose accelerator or a production service.
