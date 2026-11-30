# Day 13: Monday, 13 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 3  |  **Module:** Deep Learning with Python

## Topics covered

- Biological and artificial neurons
- Artificial Neural Networks (ANN) and Multi-Layer Perceptron (MLP)
- Forward and backward propagation
- Activation functions: sigmoid, tanh, ReLU, softmax

## Work done

Today we moved to deep learning. I learnt how one artificial neuron takes weighted inputs, adds a bias and applies an activation function, and how many neurons in layers form a multi-layer perceptron. The idea of forward propagation, where the input flows to the output, and backpropagation, where the error flows back to correct the weights, was explained with a small worked example.

I wrote a very small network with NumPy to see the weights change step by step, and then compared the activation functions by plotting them. I noted why ReLU is common in hidden layers and softmax in the output layer of a classifier.

## Concepts in detail

An artificial neuron multiplies each input by a weight, adds a bias and passes the sum through an activation function. Without an activation function a network of many layers would still behave like one linear model. Sigmoid and tanh squash values into a small range, ReLU keeps positive values and sets negative ones to zero, and softmax turns the last layer's outputs into probabilities that add up to one.

Training has two directions. Forward propagation calculates the output from the input. The loss compares the output with the target. Backpropagation then uses the chain rule to find how much each weight contributed to the error, and gradient descent moves each weight a small step against its gradient. The size of that step is the learning rate.

## Practical exercises

1. Plot sigmoid, tanh and ReLU.
2. Calculate one forward and backward step by hand for a single neuron.
3. Repeat the same calculation in NumPy and compare.
4. Explain why the learning rate must not be too large or too small.

## Sample code

```python
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

x = np.array([0.5, 0.2]); w = np.array([0.4, -0.6]); b = 0.1
y = sigmoid(np.dot(w, x) + b)          # forward pass
target = 1.0
grad = (y - target) * y * (1 - y)      # gradient of 0.5*(y-target)**2 w.r.t. z
w = w - 0.1 * grad * x                 # update with learning rate 0.1
b = b - 0.1 * grad
```

## Key terms

| Term | Meaning |
|---|---|
| Neuron | A unit that computes a weighted sum and applies an activation. |
| Activation function | A non-linear function applied to a neuron's output. |
| Backpropagation | Calculating gradients layer by layer from the output backwards. |
| Gradient descent | Repeated small steps that reduce the loss. |
| Learning rate | The size of each step in gradient descent. |

## Tools and libraries used

NumPy, Matplotlib

## What I learnt

A neural network is a stack of simple calculations whose weights are learnt by gradually reducing an error.

## Difficulty faced and how I handled it

Backpropagation was hard to follow in the abstract. Working through one update by hand on paper made it clear.

## Plan for the next day

TensorFlow and Keras.
