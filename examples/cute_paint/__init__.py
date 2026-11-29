"""
Cute Paint is the example program of cutienator: a small painting
program written in Python on the cute classes of QtCore, QtGui and
QtWidgets.

What it does
------------

- Pictures of layers: new, duplicated, raised, lowered, merged down,
  hidden, renamed, each with its opacity, and flattened.
- Ten tools: move, paintbrush, pencil, eraser, bucket fill, gradient,
  line, rectangle, ellipse and color picker; the size, the opacity and
  the threshold of the bucket are set in the tool options.
- Filters: invert, desaturate, sepia, blur, pixelize and drop shadow.
- Flipping, turning and scaling the whole picture.
- Undo and redo of every step, and zoom.
- Its own files, '.cutepaint', which keep every layer as it is; any
  image file opens as one layer, and the picture exports to PNG or
  JPEG; see 'PaintFile'.

How to run it
-------------

From the root of the repository. The target files of QtCore, QtGui and
QtWidgets must be built on the machine first, once:

  PYTHONPATH=src python bin/check_summon.py report.txt \
      QtCore QtGui QtWidgets
  PYTHONPATH=src python -m examples.cute_paint

What it shows of cutienator
---------------------------

cutienator has no signals yet. So everything the user does reaches
Python through a function Qt calls itself, written anew in a class of
the program, as C++ programs do it: 'paintEvent', 'mousePressEvent',
'wheelEvent' and their kind for the widgets, which draw themselves; and
'QAction.event' and 'QMenu.mouseReleaseEvent' for the menus and their
keys; see 'Command' and 'Menu' of 'cute_kit'. Where Qt objects only
talk to one another, as the buttons of a dialog to the dialog, they are
connected by the names of the signal and the slot, which cutienator
has.

- 'QInputDialog.getInt' and 'QInputDialog.getText' give back what Qt
  wrote into their 'bool *ok' beside the value, as '(value, ok)': see
  'PaintWindow.blurLayer' and 'PaintWindow.renameLayer'.
- 'QImage.bits' gives the bytes of the pixels as a 'memoryview', which
  the bucket fill reads and writes; see 'FloodFill'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from ..cute_kit import Theme
from ._icons import Icons
from ._layer import Layer
from ._paint_file import PaintFile
from ._document import Document
from ._flood_fill import FloodFill
from ._filters import Filters
from ._tool import Tool
from ._stroke_tool import StrokeTool
from ._shape_tool import ShapeTool
from ._brush_tool import BrushTool
from ._pencil_tool import PencilTool
from ._eraser_tool import EraserTool
from ._line_tool import LineTool
from ._rectangle_tool import RectangleTool
from ._ellipse_tool import EllipseTool
from ._gradient_tool import GradientTool
from ._fill_tool import FillTool
from ._picker_tool import PickerTool
from ._move_tool import MoveTool
from ._tool_settings import ToolSettings
from ._size_dialog import SizeDialog
from ._canvas import Canvas
from ._toolbox import Toolbox
from ._tool_options import ToolOptions
from ._layer_list import LayerList
from ._layers_panel import LayersPanel
from ._paint_window import PaintWindow

__all__ = [
    'Icons', 'Layer', 'PaintFile', 'Document', 'FloodFill', 'Filters',
    'Tool', 'StrokeTool', 'ShapeTool', 'BrushTool', 'PencilTool',
    'EraserTool', 'LineTool', 'RectangleTool', 'EllipseTool',
    'GradientTool', 'FillTool', 'PickerTool', 'MoveTool', 'ToolSettings',
    'SizeDialog', 'Canvas', 'Toolbox', 'ToolOptions', 'LayerList',
    'LayersPanel', 'PaintWindow', 'main',
]


def main() -> int:
  """Opens the window of Cute Paint on a white picture, and gives what
  the loop of events of Qt ended with."""
  import sys
  from cutienator.QtWidgets import QApplication
  app = QApplication(sys.argv)
  Theme.apply(app)
  window = PaintWindow()
  window.setDocument(Document.createBlank(*PaintWindow.NEW_SIZE))
  window.setSettings(ToolSettings.createDefault())
  window.build()
  window.show()
  return QApplication.exec()
