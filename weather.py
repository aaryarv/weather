import requests
import seaborn as sns
import matplotlib.pyplot as plt

API_key = "b58cfce045ba3c6694037b9b4ccfef5a"
cities = ["Agra", "Delhi", "Mumbai", "Chennai", "Kolkata"]
data = []
for city_name in cities:
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_key}&units=metric"

    response = requests.get(url)
    
    if response.status_code == 200:
        result = response.json()
        weather = {
            "City": city_name,"Temperature (°C)": result["main"]["temp"],"Humidity (%)": result["main"]["humidity"],
            "Weather": result["weather"][0]["main"]
        }
        data.append(weather)
    else:
        print(f"Failed to fetch data for {city_name} → {response.status_code} | {response.text}")

cities = [d["City"] for d in data]

temps = [d["Temperature (°C)"] for d in data]

humidity = [d["Humidity (%)"] for d in data]

sns.set(style="whitegrid")


plt.figure(figsize=(10, 5))
sns.barplot(x=cities, y=temps, palette="coolwarm")
plt.title(" Temperature Comparison between Cities")
plt.xlabel("City")
plt.ylabel("Temperature (°C)")
plt.tight_layout()
plt.show()


plt.figure(figsize=(10, 5))
sns.barplot(x=cities, y=humidity, palette="Blues")
plt.title("Humidity Levels in Different Cities")
plt.xlabel("City")
plt.ylabel("Humidity (%)")
plt.tight_layout()
plt.show()


conditions = {}

for d in data:
    cond = d["Weather"]
    conditions[cond] = conditions.get(cond, 0) + 1

plt.figure(figsize=(6, 6))
plt.pie(conditions.values(), labels=conditions.keys(), autopct="%1.1f%%", startangle=90)
plt.title("Weather Conditions Distribution ")
plt.show()

