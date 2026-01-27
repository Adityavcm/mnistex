# FPGA MNIST Classifier

This project implements a digit classifier (MLP) on an FPGA using a hybrid software-hardware workflow. It includes Python scripts for training and data processing, and Verilog modules for hardware inference.

## Project Structure

*   **`mnist_mlp.v`**: The core Verilog module implementing the Neural Network inference logic (Matrix Multiplication + Activation).
*   **`mnist_mlp_tb.v`**: Verilog testbench for simulating the hardware design.
*   **`train_mnist_mlp.py`**: Python script to train a simple MLP model on the MNIST dataset using TensorFlow/Keras.
*   **`extract_weights.py`**: Extracts trained weights and biases from the Keras model and quantizes them into `.hex` files for the FPGA.
*   **`get_mnist_image.py`**: Selects a test image from the MNIST dataset and converts it into a hex format for the testbench.

## Workflow

1.  **Train Model**: Run `train_mnist_mlp.py` to generate the model.
2.  **Generate Weights**: Run `extract_weights.py` to create `weights.hex` and `biases.hex`.
3.  **Prepare Input**: Run `get_mnist_image.py` to generate `image.hex`.
4.  **Simulate**: Use a Verilog simulator (like Icarus Verilog) to compile and run `mnist_mlp_tb.v` with `mnist_mlp.v`.
