import pandas as pd
import matplotlib.pyplot as plt

class PlayerStats:

    def __init__(self):
        self.df = None

    def read_data(self):
        # Read CSV file
        self.df = pd.read_csv("iplBatters.csv")

        # Clean player names (remove team names if present)
        self.df['Player'] = self.df['Player'].str.split("\n").str[0]


    def calculate_stats(self):

        # Avoid division by zero
        self.df['Average'] = self.df['Runs'] / (self.df['Inns'] - self.df['NO']).replace(0, 1)

        # Strike Rate
        self.df['Strike Rate'] = (self.df['Runs'] / self.df['BF']) * 100


    # Most Runs - Horizontal Bar Chart
    def most_runs_chart(self):

        top_runs = self.df.sort_values(by='Runs', ascending=False).head(10)

        plt.figure(figsize=(10,6))

        plt.barh(top_runs['Player'], top_runs['Runs'])

        plt.title("Top 10 Players with Most Runs")
        plt.xlabel("Runs")
        plt.ylabel("Players")

        plt.gca().invert_yaxis()
        plt.tight_layout()

        plt.show()


    # Best Average - Pie Chart
    def best_average_chart(self):

        top_avg = self.df.sort_values(by='Average', ascending=False).head(5)

        players = top_avg['Player']
        avg = top_avg['Average']

        labels = [f"{p} ({a:.2f})" for p, a in zip(players, avg)]

        plt.figure(figsize=(7,7))

        plt.pie(avg, labels=labels, autopct="%1.1f%%", startangle=140)

        plt.title("Top 5 Players with Best Batting Average")

        plt.tight_layout()

        plt.show()


    # Highest Strike Rate - Horizontal Bar Chart (better than line chart for names)
    def highest_strike_rate_chart(self):

        top_sr = self.df.sort_values(by='Strike Rate', ascending=False).head(10)

        players = top_sr['Player']
        strike_rates = top_sr['Strike Rate']

        plt.figure(figsize=(14,6))

        plt.plot(players, strike_rates, marker='o', linewidth=2)

        plt.title("Top 10 Players with Highest Strike Rate")
        plt.xlabel("Players")
        plt.ylabel("Strike Rate")

        # Rotate names so they don't overlap
        plt.xticks(rotation=60, ha='right')

        # Add strike rate values near points
        for i, value in enumerate(strike_rates):
            plt.text(i, value+1, f"{value:.1f}", ha='center')

        plt.tight_layout()
        plt.show()


# Create object
obj = PlayerStats()

obj.read_data()
obj.calculate_stats()

obj.most_runs_chart()
obj.best_average_chart()
obj.highest_strike_rate_chart()