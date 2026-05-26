import unittest
from time_series_visualizer import draw_line_plot
from time_series_visualizer import draw_bar_plot
from time_series_visualizer import draw_box_plot

import matplotlib as mpl


class LinePlotTestCase(unittest.TestCase):
    def setUp(self):
        self.fig = draw_line_plot()
        self.ax = self.fig.axes[0]

    def test_line_plot_title(self):
        actual = self.ax.get_title()
        expected = 'Daily freeCodeCamp Forum Page Views 5/2016-12/2019'
        self.assertEqual(actual, expected)

    def test_line_plot_labels(self):
        actual = self.ax.get_xlabel()
        expected = 'Date'
        self.assertEqual(actual, expected)

        actual = self.ax.get_ylabel()
        expected = 'Page Views'
        self.assertEqual(actual, expected)


class BarPlotTestCase(unittest.TestCase):
    def setUp(self):
        self.fig = draw_bar_plot()
        self.ax = self.fig.axes[0]

    def test_bar_plot_labels(self):
        actual = self.ax.get_xlabel()
        expected = 'Years'
        self.assertEqual(actual, expected)

        actual = self.ax.get_ylabel()
        expected = 'Average Page Views'
        self.assertEqual(actual, expected)

    def test_bar_plot_legend(self):
        actual = self.ax.get_legend().get_title().get_text()
        expected = 'Months'
        self.assertEqual(actual, expected)


class BoxPlotTestCase(unittest.TestCase):
    def setUp(self):
        self.fig = draw_box_plot()
        self.ax1 = self.fig.axes[0]
        self.ax2 = self.fig.axes[1]

    def test_box_plot_titles(self):
        actual = self.ax1.get_title()
        expected = 'Year-wise Box Plot (Trend)'
        self.assertEqual(actual, expected)

        actual = self.ax2.get_title()
        expected = 'Month-wise Box Plot (Seasonality)'
        self.assertEqual(actual, expected)

    def test_box_plot_labels(self):
        actual = self.ax1.get_xlabel()
        expected = 'Year'
        self.assertEqual(actual, expected)

        actual = self.ax1.get_ylabel()
        expected = 'Page Views'
        self.assertEqual(actual, expected)

        actual = self.ax2.get_xlabel()
        expected = 'Month'
        self.assertEqual(actual, expected)

        actual = self.ax2.get_ylabel()
        expected = 'Page Views'
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()