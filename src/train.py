import torch
import torch.nn as nn
import torch.optim as optim

# ----------------------------
# 1. Create Simple Dataset
# y = 2x + 1 + noise
# ----------------------------

torch.manual_seed(42)

X = torch.unsqueeze(torch.linspace(-10, 10, 100), dim=1)
y = 2 * X + 1 + torch.randn(X.size()) * 2


# ----------------------------
# 2. Define Model
# ----------------------------

model = nn.Linear(in_features=1, out_features=1)

# ----------------------------
# 3. Loss & Optimizer
# ----------------------------

criterion = nn.MSELoss()
optimizer = optim.SGD(model.parameters(), lr=0.01)

# ----------------------------
# 4. Training Loop
# ----------------------------

epochs = 100

for epoch in range(epochs):
    
    # Forward pass
    predictions = model(X)
    loss = criterion(predictions, y)
    
    # Backpropagation
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    
    if (epoch + 1) % 10 == 0:
        print(f"Epoch [{epoch+1}/{epochs}], Loss: {loss.item():.4f}")

# ----------------------------
# 5. Show Learned Parameters
# ----------------------------

w = model.weight.item()
b = model.bias.item()

print("\nLearned parameters:")
print(f"Weight: {w:.2f}")
print(f"Bias: {b:.2f}")

# ----------------------------
# 6. Save Model
# ----------------------------

torch.save(model.state_dict(), "checkpoints/linear_regression.pth")
print("\nModel saved to checkpoints/")


import matplotlib.pyplot as plt

# Move tensors to numpy
X_np = X.detach().numpy()
y_np = y.detach().numpy()
pred_np = model(X).detach().numpy()

plt.scatter(X_np, y_np, label="Real Data")
plt.plot(X_np, pred_np, color="red", label="Model Prediction")
plt.legend()
plt.title("Linear Regression Result")
plt.show()
