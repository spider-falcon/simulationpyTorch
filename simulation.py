import torch
import matplotlib.pyplot as plt

COUNT = 0
MAXLIFE = 20
SHEILD_LIFE = 5

def posion_fun():
    return torch.randint(0, 3, (4, 4), device=device)

def healer_fun():
    return torch.randint(0, 11, (4, 4), device=device)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

life = torch.randint(1, MAXLIFE + 1, (4, 4), device=device)
affect_posion = torch.randint(1, 6, (4, 4), device=device)
healer = torch.randint(0, 5 + SHEILD_LIFE + 1, (4, 4), device=device)

# Graph data
round_history = [0]
alive_history = [torch.count_nonzero(life).item()]

print("Alive at start:", alive_history[0])

while torch.any(life != 0):

    life = torch.clamp(life - affect_posion, min=0)

    gain = torch.minimum(healer, MAXLIFE - life)

    alive_now = life > 0
    gain = torch.where(alive_now, gain, 0)

    life = life + gain
    healer = healer - gain

    affect_posion = torch.clamp(affect_posion - gain, min=0)

    COUNT += 1

    alive = torch.count_nonzero(life).item()

    print("Alive:", alive)

    # Save graph data
    round_history.append(COUNT)
    alive_history.append(alive)

    affect_posion = affect_posion + posion_fun()

    if COUNT % 5 == 0:
        healer = torch.clamp(
            healer + healer_fun(),
            max=SHEILD_LIFE
        )

print("Total rounds:", COUNT)

# Draw graph
plt.figure(figsize=(10, 5))

plt.plot(
    round_history,
    alive_history,
    marker="o",
    label="Alive creatures"
)

plt.title("Creature Survival Simulation")
plt.xlabel("Simulation Round")
plt.ylabel("Number of Alive Creatures")

plt.xticks(rotation=45)
plt.yticks(range(0, 17))
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()