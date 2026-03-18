import matplotlib.pyplot as plt
import seaborn as sns

def save_plots(df, target_col, output_path):
    """Generates and saves a sales trend plot."""
    plt.figure(figsize=(10, 6))
    sns.histplot(df[target_col], kde=True, color='blue')
    plt.title('Sales Distribution')
    plt.savefig(f"{output_path}/sales_dist.png")
    plt.close()