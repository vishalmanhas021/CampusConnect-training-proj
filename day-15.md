# Day 15: Wednesday, 15 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 3  |  **Module:** Generative AI and Advanced Deep Learning

## Topics covered

- Convolutional Neural Networks (CNN): convolution, pooling, flattening
- Images as arrays
- Image handling with OpenCV and Pillow
- Classical image features such as colour histograms and edges

## Work done

The day covered how a CNN reads an image through filters, pooling layers and a final classifier. I trained a small CNN on an image dataset in Keras and looked at how the accuracy changed with more layers and with data augmentation.

Because I planned to use image similarity in my project, I also practised reading images with OpenCV, converting them to HSV, building colour histograms and detecting edges. These classical features are quick to compute and need no training, which is why they suited a small project better than a full CNN.

## Concepts in detail

A convolutional layer slides small filters over an image and records where patterns such as edges or corners appear. Pooling layers shrink the result so that the model keeps the strongest responses, and after several such layers a Dense classifier makes the decision. Because the same filter is used over the whole image, a CNN needs far fewer weights than a fully connected network on the same pixels.

An image is just an array of numbers: height by width by three colour channels. OpenCV reads colours in BGR order, and the HSV model, which separates the colour (hue) from its strength and brightness, is more stable when the lighting changes. A colour histogram counts how many pixels fall in each colour range, and the Canny detector marks edges. I tried these on a few photos, since the same ideas could rank similar items in my project without training a network.

## Practical exercises

1. Train a small CNN with two convolution layers and compare it with a Dense network.
2. Add data augmentation with random flips.
3. Read an image with OpenCV and convert BGR to RGB for plotting.
4. Build an HSV colour histogram and an edge map for two photos and compare them with cosine similarity.

## Sample code

```python
import cv2

img = cv2.resize(cv2.imread("photo.jpg"), (128, 128))
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
hist = cv2.calcHist([hsv], [0, 1, 2], None, [8, 4, 4], [0, 180, 0, 256, 0, 256]).flatten()
hist = hist / hist.sum()
edges = cv2.Canny(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 80, 160)
print(hist.shape, edges.mean())
```

## Key terms

| Term | Meaning |
|---|---|
| Convolution | Sliding a small filter over an image to detect patterns. |
| Pooling | Reducing the size of a feature map. |
| HSV | Hue, saturation and value colour model. |
| Histogram | Counts of values in ranges. |
| Data augmentation | Creating varied copies of images to give the model more examples. |

## Tools and libraries used

TensorFlow, Keras, OpenCV, Pillow, NumPy

## What I learnt

Deep models are powerful but need data and time. A simple descriptor is often enough when the aim is only to rank candidates.

## Difficulty faced and how I handled it

OpenCV loads colours in BGR order, not RGB, so my first plots had the wrong colours until I converted them.

## Plan for the next day

Generative AI, LLMs and AI ethics.
