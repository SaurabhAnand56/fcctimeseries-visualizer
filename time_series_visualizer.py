import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def _load_and_clean_data(csv_path='fcc-forum-pageviews.csv'):
    """Load data from CSV and clean outliers."""
    if not os.path.exists(csv_path):
        url = 'https://raw.githubusercontent.com/freeCodeCamp/boilerplate-page-view-time-series-visualizer/master/fcc-forum-pageviews.csv'
        try:
            import requests
            resp = requests.get(url, timeout=20)
            resp.raise_for_status()
            with open(csv_path, 'w', encoding='utf-8') as f:
                f.write(resp.text)
        except Exception:
            raise FileNotFoundError(
                f"CSV data file '{csv_path}' not found locally and could not be downloaded."
            )

    df = pd.read_csv(csv_path, parse_dates=['date'], index_col='date')

    lower = df['value'].quantile(0.025)
    upper = df['value'].quantile(0.975)
    df = df[(df['value'] >= lower) & (df['value'] <= upper)]

    return df


def draw_line_plot():
    df = _load_and_clean_data()

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(df.index, df['value'], color='red', linewidth=1)

    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    fig.tight_layout()
    fig.savefig('line_plot.png')

    return fig


def draw_bar_plot():
    df = _load_and_clean_data()
    df_bar = df.copy()
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month_name()

    month_order = [
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ]

    df_grouped = (
        df_bar.groupby(['year', 'month'])['value']
        .mean()
        .unstack()
        .reindex(columns=month_order)
    )

    fig = df_grouped.plot.bar(figsize=(12, 8)).figure
    plt.title('Monthly freeCodeCamp Forum Page Views')
    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.legend(title='Months')
    plt.tight_layout()
    fig.savefig('bar_plot.png')

    return fig


def draw_box_plot():
    df = _load_and_clean_data()
    df_box = df.copy().reset_index()
    df_box['year'] = df_box['date'].dt.year
    df_box['month'] = df_box['date'].dt.strftime('%b')
    df_box['month_num'] = df_box['date'].dt.month

    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    fig, axes = plt.subplots(1, 2, figsize=(20, 10))

    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    sns.boxplot(
        x='month', y='value', data=df_box.sort_values('month_num'),
        order=month_order, ax=axes[1]
    )
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    fig.tight_layout()
    fig.savefig('box_plot.png')

    return fig


if __name__ == '__main__':
    draw_line_plot()
    draw_bar_plot()
    draw_box_plot()
