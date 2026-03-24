import os
import pytest
from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot, _load_and_clean_data


def test_load_data_file_exists_or_downloads():
    df = _load_and_clean_data()
    assert not df.empty
    assert 'value' in df.columns


def test_line_plot_created():
    fig = draw_line_plot()
    assert fig is not None
    ax = fig.axes[0]
    assert ax.get_title() == 'Daily freeCodeCamp Forum Page Views 5/2016-12/2019'
    assert ax.get_xlabel() == 'Date'
    assert ax.get_ylabel() == 'Page Views'
    os.path.exists('line_plot.png')


def test_bar_plot_created():
    fig = draw_bar_plot()
    assert fig is not None
    ax = fig.axes[0]
    assert ax.get_title() == 'Monthly freeCodeCamp Forum Page Views'
    assert ax.get_xlabel() == 'Years'
    assert ax.get_ylabel() == 'Average Page Views'
    legend = ax.get_legend()
    assert legend is not None
    assert len(legend.texts) == 12


def test_box_plot_created():
    fig = draw_box_plot()
    assert fig is not None
    assert len(fig.axes) == 2
    titles = [ax.get_title() for ax in fig.axes]
    assert 'Year-wise Box Plot (Trend)' in titles
    assert 'Month-wise Box Plot (Seasonality)' in titles
