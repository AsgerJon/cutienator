"""
RainWork is the fourth example program of cutienator: a plotter of
mathematics written in Python on the cute classes of QtCore, QtGui and
QtWidgets, with numpy for the numbers. In Danish, 'regn' is both the
rain and the reckoning.

What it does
------------

Each line of the panel 'Lines' is one plot; its form tells which, see
'LineReader':

- 'y = f(x)' and 'x = g(y)': curves, 'CurvePlot'.
- 'F(x, y) = G(x, y)': the curve where both sides are equal,
  'ImplicitPlot'.
- 'F(x, y) < G(x, y)', and '<=', '>', '>=': regions, 'RegionPlot'.
- '§f(x)dx|x in [a, b]': an area and its integral, 'AreaPlot'.
- 'F(x, y, dy/dx) = 0': a direction field, and solution curves through
  the points clicked, 'SlopePlot'.
- 'z = F(s)': a complex map, colored by the value, 'ComplexPlot'.

Any other name in a line is a parameter: it gets a slider in the panel
'Parameters', and can play, so the plots move as an animation.

Sheets are saved as '.rain' files, see 'RainFile', and the plane can
be exported as a PNG image. The menu 'Examples' holds a sheet of each
kind of plot.

How to run it
-------------

From the root of the repository, with numpy installed. The target
files of QtCore, QtGui and QtWidgets must be built on the machine
first, once:

  PYTHONPATH=src python bin/check_summon.py report.txt \\
      QtCore QtGui QtWidgets
  PYTHONPATH=src python -m examples.rain_work [FILE.rain]

What it shows of cutienator
---------------------------

- Qt's signals reaching Python: 'textChanged' and 'returnPressed' of
  the fields of the lines, 'clicked' of buttons and check boxes,
  'editingFinished' of the fields of the ranges, 'triggered' of
  the menus, and 'timeout' of the timers that play the parameters and
  settle the canvas.
- Functions Qt calls itself, written anew in Python: 'paintEvent' and
  the events of the mouse of the canvas, 'focusInEvent' and
  'keyPressEvent' of the fields.
- 'QImage.bits' as a 'memoryview' numpy writes into: the colors of
  complex maps and the shading of regions are computed by numpy right
  into the pixels of the image; see 'Plot.createImage'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from ._formula_error import FormulaError
from ._formula import Formula
from ._view import View
from ._plot import Plot
from ._curve_plot import CurvePlot
from ._implicit_plot import ImplicitPlot
from ._region_plot import RegionPlot
from ._area_plot import AreaPlot
from ._slope_plot import SlopePlot
from ._complex_plot import ComplexPlot
from ._line_reader import LineReader
from ._parameter import Parameter
from ._entry import Entry
from ._sheet import Sheet
from ._rain_file import RainFile
from ._samples import Samples
from ._plot_canvas import PlotCanvas
from ._formula_field import FormulaField
from ._swatch import Swatch
from ._entry_row import EntryRow
from ._entry_panel import EntryPanel
from ._parameter_row import ParameterRow
from ._parameter_panel import ParameterPanel
from ._player import Player
from ._rain_icon import RainIcon
from ._rain_window import RainWindow

__all__ = [
    'FormulaError', 'Formula', 'View', 'Plot', 'CurvePlot',
    'ImplicitPlot', 'RegionPlot', 'AreaPlot', 'SlopePlot', 'ComplexPlot',
    'LineReader', 'Parameter', 'Entry', 'Sheet', 'RainFile', 'Samples',
    'PlotCanvas', 'FormulaField', 'Swatch', 'EntryRow', 'EntryPanel',
    'ParameterRow', 'ParameterPanel', 'Player', 'RainIcon', 'RainWindow',
    'main',
]


def main(path: str = '') -> int:
  """Opens the window of RainWork on a sheet of a file, or on the first
  example where none is given, and gives what the loop of events of Qt
  ended with."""
  import sys
  from cutienator.QtWidgets import QApplication
  from ..cute_kit import Theme
  app = QApplication(sys.argv)
  Theme.apply(app)
  sheet = Sheet()
  sheet.load(Samples.getData(Samples.getTitles()[0]), None)
  window = RainWindow()
  window.setSheet(sheet)
  window.build()
  if path:
    window.openPath(path)
  window.show()
  return QApplication.exec()
