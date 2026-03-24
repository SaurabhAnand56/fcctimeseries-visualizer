from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot


if __name__ == '__main__':
    print('Generating line plot...')
    draw_line_plot()
    print('Generating bar plot...')
    draw_bar_plot()
    print('Generating box plot...')
    draw_box_plot()
    print('Done. Output files: line_plot.png, bar_plot.png, box_plot.png')
