# FPGA MNIST Classifier

This project demonstrates a hybrid software-hardware workflow to implement a digit classifier (Multi-Layer Perceptron) on an FPGA. It involves training a neural network model in Python (TensorFlow/Keras), extracting and quantizing the weights, and then performing the inference logic using Verilog.

## Project Overview

The system consists of two main parts:
1.  **Software (Python):** Handles training the model, quantizing the floating-point weights to fixed-point integers (suitable for FPGA arithmetic), and formatting input images.
2.  **Hardware (Verilog):** A digital logic implementation that reads the quantized parameters and input image, performs the matrix multiplication and activation function, and outputs the predicted digit.

## Requirements

### Software
*   Python 3.x
*   TensorFlow (`pip install tensorflow`)
*   NumPy (`pip install numpy`)

### Hardware Simulation
*   Icarus Verilog (`iverilog`) for compilation.
*   VVP (`vvp`) for simulation.
*   *Alternatively, you can use ModelSim or Intel Quartus Prime.*

## File Structure

| File | Description |
| :--- | :--- |
| **`train_mnist_mlp.py`** | Trains a simple Dense Neural Network on the MNIST dataset and saves the model. |
| **`extract_weights.py`** | Loads the trained model, quantizes weights/biases to 16-bit integers, and exports them to `.hex` files. |
| **`get_mnist_image.py`** | Selects a test image from the MNIST dataset and converts it to a hex format readable by the Verilog testbench. |
| **`mnist_mlp.v`** | The core Verilog module. It implements the Finite State Machine (FSM) to calculate the dot product and find the maximum activation. |
| **`mnist_mlp_tb.v`** | The Verilog testbench. It simulates the clock, reset, and start signals to verify the `mnist_mlp` module. |

## Step-by-Step Execution Guide

Follow these steps in order to run the full pipeline.

### 1. Train the Model
First, train the neural network on the MNIST dataset.
```bash
python3 train_mnist_mlp.py
```
*   **Output:** Generates `mnist_mlp_model.h5` (the trained Keras model).
*   *Note:* The model is a simple 784-input -> 10-output dense layer with Softmax activation.

### 2. Extract and Quantize Weights
Convert the floating-point model parameters into a format the FPGA can understand (16-bit signed integers).
```bash
python3 extract_weights.py
```
*   **Output:** Generates `weights.hex` and `biases.hex`.
*   **Details:** The script scales the weights to maximize dynamic range within 16 bits (-32768 to +32767) to maintain accuracy without floating-point hardware.

### 3. Generate a Test Image
Select an image from the MNIST test set to feed into the hardware simulation.
```bash
python3 get_mnist_image.py
```
*   **Output:** Generates `image.hex`.
*   **Details:** This file contains 784 lines, each representing a pixel value (0-255) in hex.

### 4. Run the Simulation
Compile and run the Verilog simulation using Icarus Verilog. This will simulate the hardware logic processing the `image.hex` using the `weights.hex` and `biases.hex`.

**Compile:**
```bash
iverilog -o mnist_sim mnist_mlp.v mnist_mlp_tb.v
```

**Run:**
```bash
vvp mnist_sim
```

### Expected Output
The simulator will output the state transitions and the final prediction. Look for lines like this:
```text
Starting Testbench...
Reset released.
Flipping start switch ON.
Waiting for completion (LEDR[17] to go high)...
Computation complete!
Predicted digit on LEDR[3:0] is:  3
```
*(The predicted digit depends on the image selected in Step 3).*