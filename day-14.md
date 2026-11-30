# Day 14: Tuesday, 14 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 3  |  **Module:** Deep Learning with Python

## Topics covered

- TensorFlow and Keras frameworks
- Building a model with the Sequential API
- Loss functions and optimizers (SGD, Adam)
- Epochs, batch size and the deep learning workflow

## Work done

I built my first network in Keras. The model had an input layer, two hidden layers with ReLU and a softmax output, and I compiled it with a loss function and the Adam optimizer, then trained it for several epochs on a practice dataset.

I plotted the training and validation loss against the epochs and saw how the gap between them grows when the model starts to overfit. I tried a dropout layer and early stopping to reduce this. The usual workflow became clear: prepare the data, build, compile, fit, evaluate and then adjust.

## Concepts in detail

Keras is the high-level interface of TensorFlow. A Sequential model is a plain stack of layers, and a Dense layer connects every input to every neuron. Before training, compile attaches the optimizer, the loss and the metrics. For a classifier with integer labels and several classes, sparse categorical cross-entropy is the usual loss, and Adam is a popular optimizer because it adapts the step size for each weight.

An epoch is one pass over the training data, and the batch size is the number of examples used for each weight update. The validation loss is the signal to watch. When it starts to rise while the training loss keeps falling, the model is overfitting. Dropout switches off random neurons during training and EarlyStopping ends training when the validation loss stops improving.

## Practical exercises

1. Build and train a three-layer network on a practice dataset.
2. Plot training and validation loss per epoch.
3. Add a dropout layer and compare the curves.
4. Use EarlyStopping and restore the best weights.
5. Set a random seed and repeat the run.

## Sample code

```python
from tensorflow import keras

model = keras.Sequential([
    keras.layers.Dense(32, activation="relu", input_shape=(X_train.shape[1],)),
    keras.layers.Dropout(0.2),
    keras.layers.Dense(16, activation="relu"),
    keras.layers.Dense(3, activation="softmax"),
])
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
stop = keras.callbacks.EarlyStopping(patience=5, restore_best_weights=True)
history = model.fit(X_train, y_train, validation_split=0.2,
                    epochs=50, batch_size=32, callbacks=[stop])
```

## Key terms

| Term | Meaning |
|---|---|
| Epoch | One full pass through the training data. |
| Batch size | Number of examples per weight update. |
| Loss function | The value that training tries to reduce. |
| Dropout | Randomly switching off neurons to reduce overfitting. |
| Early stopping | Stopping when validation performance stops improving. |

## Tools and libraries used

TensorFlow, Keras, Matplotlib

## What I learnt

The choice of loss function must match the task, and watching the validation curve is the simplest way to catch overfitting.

## Difficulty faced and how I handled it

Training results changed from run to run. Fixing the random seed made my experiments comparable.

## Plan for the next day

Convolutional neural networks and image data.
