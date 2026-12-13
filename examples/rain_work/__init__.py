"""
RainWork is the fourth example program of cutienator: a plotter of
mathematics written in Python on the cute classes of QtCore, QtGui and
QtWidgets, with numpy for the numbers. In Danish, 'regn' is both the
rain and the reckoning.

What it does
------------

The panel 'Lines' is one field of text, each line of it one plot,
beside a dot of its color; its form tells which plot, see
'LineReader', and a line starting with '#' is a comment:

- 'y = f(x)' and 'x = g(y)': curves, 'CurvePlot'.
- 'F(x, y) = G(x, y)': the curve where both sides are equal,
  'ImplicitPlot'.
- 'F(x, y) < G(x, y)', and '<=', '>', '>=': regions, 'RegionPlot'.
- '§f(x)dx|x in [a, b]': an area and its integral, 'AreaPlot'.
- 'F(x, y, dy/dx) = 0': a direction field, and solution curves through
  the points clicked, 'SlopePlot'.
- 'z = F(s)': a complex map, colored by the value, 'ComplexPlot'.
- 'z = F(z, s)': an escape-time fractal, as the Mandelbrot set
  'z = z**2 + s', 'FractalPlot'.

Lines are Python by default: '**' is a power and '^' is XOR. The menu
'Syntax' switches a sheet to the syntax of mathematics, where '^' is a
power. A complex map or a fractal has options of its look, as its
scheme of colors or its palette, set in the panel 'Look' under the
lines, see 'LookPanel'.

Any other name in a line is a parameter: it gets a slider in the panel
'Parameters', and can play, so the plots move as an animation.

The plane has options of its look, in the dialog 'Plane Options' of
the menu View: dark or light paper, a title, the grid and its step,
axes through 0 or as a frame, arrow heads, the names of the axes, the
numbers, as plain, scientific or multiples of π, the size of the text,
and a legend in a corner; see 'PlaneLook'.

Emma, the panel of her name under the lines and the parameters,
compiles an animation: every frame of the
parameters playing drawn fine beforehand, at the size of the canvas,
then played at exactly the rate chosen, however heavy each frame is,
and exported as an MP4 video or a GIF; see 'Emma'. ('Emma' is what one
says in Danish for 'Molly'.)

Where torch is installed and finds a graphics card of CUDA, complex
maps and fractals compute on the card, many times faster; the menu
View turns it off. The function 'zeta', Riemann's zeta function, is
RainWork's own, see 'Zeta'.
torch is optional: without it, everything computes with numpy; see
'Gpu'.

Sheets are saved as '.rain' files, see 'RainFile', and the plane can
be exported as a PNG image. The menu 'Examples' holds a sheet of each
kind of plot.

How to run it
-------------

From the root of the repository, with numpy installed, and torch for
the graphics card where wanted. The target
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
  the menus, 'currentIndexChanged' of the lists of the dialog of the
  look, and 'timeout' of the timers that play the parameters and settle
  the canvas.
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
from ._zeta import Zeta
from ._gpu import Gpu
from ._formula import Formula
from ._view import View
from ._plot import Plot
from ._curve_plot import CurvePlot
from ._implicit_plot import ImplicitPlot
from ._region_plot import RegionPlot
from ._area_plot import AreaPlot
from ._slope_plot import SlopePlot
from ._style_option import StyleOption
from ._complex_plot import ComplexPlot
from ._fractal_plot import FractalPlot
from ._line_reader import LineReader
from ._parameter import Parameter
from ._entry import Entry
from ._plane_look import PlaneLook
from ._sheet import Sheet
from ._rain_file import RainFile
from ._samples import Samples
from ._plane_painter import PlanePainter
from ._plot_canvas import PlotCanvas
from ._options_dialog import OptionsDialog
from ._color_gutter import ColorGutter
from ._lines_editor import LinesEditor
from ._lines_panel import LinesPanel
from ._options_form import OptionsForm
from ._look_panel import LookPanel
from ._parameter_row import ParameterRow
from ._parameter_panel import ParameterPanel
from ._player import Player
from ._png_packer import PngPacker
from ._emma import Emma
from ._emma_panel import EmmaPanel
from ._rain_icon import RainIcon
from ._rain_window import RainWindow

__all__ = [
    'FormulaError', 'Zeta', 'Gpu', 'Formula', 'View', 'Plot', 'CurvePlot',
    'ImplicitPlot', 'RegionPlot', 'AreaPlot', 'SlopePlot', 'StyleOption',
    'ComplexPlot', 'FractalPlot', 'LineReader', 'Parameter', 'Entry',
    'PlaneLook', 'Sheet', 'RainFile', 'Samples', 'PlanePainter',
    'PlotCanvas', 'OptionsForm', 'OptionsDialog', 'ColorGutter',
    'LinesEditor', 'LinesPanel', 'LookPanel', 'ParameterRow',
    'ParameterPanel', 'Player', 'PngPacker', 'Emma', 'EmmaPanel',
    'RainIcon', 'RainWindow', 'main',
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
  Gpu.startWarming()
  sheet = Sheet()
  sheet.load(Samples.getData(Samples.getTitles()[0]), None)
  window = RainWindow()
  window.setSheet(sheet)
  window.build()
  if path:
    window.openPath(path)
  window.show()
  return QApplication.exec()
