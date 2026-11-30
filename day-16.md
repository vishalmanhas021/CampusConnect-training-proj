# Day 16: Thursday, 16 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 4  |  **Module:** Generative AI and Advanced Deep Learning

## Topics covered

- Prompt engineering fundamentals
- Large Language Models (LLMs) and transformer architecture
- Attention and embeddings
- OpenAI APIs and AI tools
- AI ethics and responsible AI

## Work done

This session introduced generative AI. I learnt how a transformer uses attention to relate every word of a text to every other word, how text is turned into embeddings, and how a large language model predicts the next token. I tried different prompts and saw how a clearer instruction, an example or a stated format changes the answer.

We also looked at how a language model is called through an API and at the ethical side of AI: bias in data, privacy, wrong answers presented with confidence, and the need for human review. I noted these points because they apply to my own project, where a person always makes the final decision.

## Concepts in detail

A large language model is a transformer trained to predict the next token in a text. The key idea of the transformer is attention, which lets each word look at all the other words of the sentence and decide which ones matter for its meaning. Text is first split into tokens, and every token becomes a vector called an embedding. Texts with similar meaning get embeddings that point in similar directions.

Prompt engineering is the skill of asking clearly. A good prompt states the role, the task, the format of the answer and, where useful, an example. Through an API a program can send a prompt and receive the generated text. We also discussed responsible AI. Models can repeat the bias of their training data, can state wrong things with confidence, and can expose private information if it is placed in a prompt. Human review is therefore necessary.

## Practical exercises

1. Rewrite a vague prompt into one with a role, task, format and example.
2. Compare the answers to two versions of a prompt.
3. Calculate the cosine similarity of two small vectors by hand and in NumPy.
4. List three risks of using AI output without checking it.

## Sample code

```python
import numpy as np

def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

print(cosine(np.array([1, 2, 3]), np.array([2, 4, 6.5])))   # close to 1: similar direction
```

## Key terms

| Term | Meaning |
|---|---|
| Token | A small piece of text that a model reads. |
| Embedding | A vector that represents the meaning of a token or text. |
| Attention | A mechanism that weighs how relevant other words are. |
| Prompt | The instruction given to a language model. |
| Bias | Unfair patterns that a model learns from its data. |

## Tools and libraries used

Python, an LLM tool and API documentation

## What I learnt

Embeddings give a way to compare the meaning of texts, and responsible use means checking the output and protecting personal data.

## Difficulty faced and how I handled it

Answers from the model sounded sure even when they were wrong, so I learnt to verify every important claim.

## Plan for the next day

Choose the final project and plan it.
