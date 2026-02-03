```
mkdir -p data/raw data/processed
mkdir -p src configs notebooks checkpoints logs
touch src/__init__.py
touch src/model.py src/dataset.py src/train.py src/evaluate.py src/utils.py
touch configs/config.yaml
touch requirements.txt README.md
```



```
ai_project/
│
├── venv/
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── __init__.py
│   ├── model.py
│   ├── dataset.py
│   ├── train.py
│   ├── evaluate.py
│   └── utils.py
│
├── configs/
│   └── config.yaml
│
├── notebooks/
│
├── checkpoints/
│
├── logs/
│
├── requirements.txt
└── README.md
```





Good — now let’s run your project the correct way.

Your structure looks like:

```
tensor/
│
├── src/
│   ├── model.py
│   ├── train.py
│   └── ...
├── checkpoints/
├── data/
├── venv/
└── requirements.txt
```

---

# ✅ Step 1 — Activate Virtual Environment

From inside your project folder:

```bash
cd ~/Documents/tensor
source venv/bin/activate
```

You should see `(venv)` in your terminal.

---

# ✅ Step 2 — Run the Training Script (Correct Way)

Because your code is inside `src/`, run:

```bash
python -m src.train
```

⚠️ Do NOT run:

```bash
python src/train.py
```

Using `-m` prevents import problems.

---

# 🧠 Why `-m` is Important

It tells Python:

> “Run this as a module inside the project package.”

This keeps imports like this working:

```python
from src.model import MyModel
```

---

# ✅ Step 3 — If You Get Import Errors

Make sure:

```
src/__init__.py
```

exists.
If not:

```bash
touch src/__init__.py
```

---

# 🚀 Optional — Make It Even Cleaner

You can add a shortcut script.

Create `run.sh`:

```bash
touch run.sh
```

Put inside:

```bash
#!/bin/bash
source venv/bin/activate
python -m src.train
```

Make executable:

```bash
chmod +x run.sh
```

Now just run:

```bash
./run.sh
```

---

# 🔥 After Running

If your training script saves the model:

```
checkpoints/model.pth
```

That means everything works correctly.

---

If it doesn’t run, paste the exact error message and I’ll fix it.




🥇 Step 1 — Linear Regression (Very Simple Model)

Goal: Understand tensors, loss, optimizer, training loop.

Model type:

nn.Linear()


You’ll learn:

Forward pass

Loss calculation

Backpropagation

Optimizers

This builds your foundation.
