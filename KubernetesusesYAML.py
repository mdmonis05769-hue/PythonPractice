import yaml

with open("pod.yaml") as file:

    data=yaml.safe_load(file)

print(data)
