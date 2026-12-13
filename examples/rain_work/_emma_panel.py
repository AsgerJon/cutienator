"""EmmaPanel is the panel of Emma in RainWork, under the lines and the
parameters: what she compiles, and the buttons compiling, playing,
exporting and dropping it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtWidgets import QCheckBox, QComboBox, QGridLayout
from cutienator.QtWidgets import QHBoxLayout, QLabel, QLineEdit
from cutienator.QtWidgets import QPushButton, QVBoxLayout, QWidget

from ._emma import Emma
from ._formula import Formula
from ._formula_error import FormulaError
from ._sheet import Sheet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List, Optional, Tuple

  Choice = Tuple[List[str], float, int, Tuple[int, int]]
  SizeSource = Callable[[], Tuple[int, int]]


class EmmaPanel(QWidget):
  """
  The panel of Emma. Above, what she compiles: a box to check for each
  parameter that moves, the seconds the animation runs, which may be a
  formula of numbers, the frames a second, the size of the frames, and
  how many frames that is, with a guess of the memory they take,
  warning where it is much.
  Below, the buttons: 'Compile', 'Play' or 'Stop', 'MP4', 'GIF' and
  'Drop', and what is compiled.

  The boxes
  ---------

  The boxes follow the parameters of the sheet; a parameter new to the
  panel is checked. The seconds follow the boxes, as a loop without a
  seam, see 'Emma.findLoopSeconds', until the user types seconds of
  their own; 'One Loop' sets them so again.

  The buttons run the functions of 'setActions', which the window
  gives; 'showState' shows which can run, as after compiling.

  The size
  --------

  A frame shows what the canvas shows, its text and lines as large, in
  more pixels or fewer: as many as the canvas has, a share of them, or
  a height in pixels, the width following the shape of the canvas; see
  'SIZES'. 'Custom size' shows a field for the width and one for the
  height, filled the first time with the size chosen before. A frame
  of another shape than the canvas shows all the canvas shows, and
  more of the plane at the sides, or above and below; see
  'PlotCanvas.renderFrame'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  DEFAULT_RATE = 30
  #  The bytes a pixel of a frame takes packed, about, for the guess of
  #  the memory; a frame of fine detail takes more, a smooth one less.
  BYTES_A_PIXEL = 1.0
  #  The memory above which the panel warns, in bytes.
  MUCH_MEMORY = 1.5e9
  #  The sizes of the frames offered: a text, and a share of the size of
  #  the canvas ('share'), a height in pixels ('high'), or the width and
  #  the height typed in the fields under ('custom').
  SIZES = (('As the canvas', 'share', 1.0),
           ('Half the canvas', 'share', 0.5),
           ('Twice the canvas', 'share', 2.0),
           ('720 high (HD)', 'high', 720),
           ('1080 high (Full HD)', 'high', 1080),
           ('1440 high', 'high', 1440),
           ('2160 high (4K)', 'high', 2160),
           ('Custom size', 'custom', None))
  #  The fewest and the most pixels across or down 'Custom size' allows.
  SIDE_RANGE = (16, 8640)
  #  The texts and the tips of the buttons, by key.
  BUTTON_TEXTS = {'compile': 'Compile', 'play': 'Play', 'mp4': 'MP4',
                  'gif': 'GIF', 'drop': 'Drop'}
  BUTTON_TIPS = {
      'compile': 'Draw every frame fine, then play them (Ctrl+E)',
      'play': 'Play the frames compiled, or stop (Shift+Ctrl+E)',
      'mp4': 'Export the frames as an MP4 video',
      'gif': 'Export the frames as a GIF that loops',
      'drop': 'Drop the frames compiled',
  }

  #  Fallback Variables

  #  Private Variables
  __panel_sheet__ = None
  __size_source__ = None
  #  The boxes of the parameters, by name, and whether the user chose
  #  each, kept while a parameter is away.
  __name_boxes__ = None
  __name_checks__ = None
  __box_column__ = None
  __empty_label__ = None
  __seconds_field__ = None
  #  Whether the user typed seconds of their own.
  __seconds_typed__ = False
  __rate_box__ = None
  __size_box__ = None
  #  The fields of 'Custom size', what holds them, and whether they were
  #  filled.
  __width_field__ = None
  __height_field__ = None
  __custom_row__ = None
  __custom_filled__ = False
  #  The size the last choice other than 'Custom size' gave.
  __last_size__ = None
  __count_label__ = None
  __state_label__ = None
  __panel_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSheet(self) -> Sheet:
    """
    Gives the sheet shown.

    Raises
    ------

    MissingVariable
      'setSheet' has not been called.
    """
    if self.__panel_sheet__ is None:
      raise MissingVariable(self, '__panel_sheet__', Sheet)
    return self.__panel_sheet__

  def getNames(self) -> List[str]:
    """Gives the names of the parameters checked."""
    return [name for name, box in self.__name_boxes__.items()
            if box.isChecked()]

  def getRate(self) -> int:
    """Gives the frames a second chosen."""
    return Emma.RATES[self.__rate_box__.currentIndex()]

  def readSide(self, text: str) -> Optional[int]:
    """Gives the whole number of pixels a field of 'Custom size' holds,
    or None where it holds none within 'SIDE_RANGE'."""
    try:
      side = int(text.strip())
    except ValueError:
      return None
    low, high = self.SIDE_RANGE
    return side if low <= side <= high else None

  def getFrameSize(self) -> Optional[Tuple[int, int]]:
    """Gives the width and the height of the frames chosen: as typed
    for 'Custom size', None where a field holds no size it allows;
    else of the shape of the canvas, even numbers where they are not
    the canvas's own; 0 x 0 with no canvas to tell its size."""
    _, kind, value = self.SIZES[self.__size_box__.currentIndex()]
    if kind == 'custom':
      wide = self.readSide(self.__width_field__.text())
      high = self.readSide(self.__height_field__.text())
      if wide is None or high is None:
        return None
      return wide, high
    width, height = (self.__size_source__() if self.__size_source__
                     else (0, 0))
    if width < 1 or height < 1:
      return 0, 0
    if kind == 'share' and value == 1.0:
      return width, height
    high = height * value if kind == 'share' else float(value)
    high = max(2, int(round(high / 2.0)) * 2)
    wide = max(2, int(round(width * high / float(height) / 2.0)) * 2)
    return wide, high

  def getSeconds(self) -> Optional[float]:
    """Gives the seconds typed, or None where they are no positive
    number."""
    try:
      formula = Formula.parse(self.__seconds_field__.text())
      if formula.getNames():
        return None
      seconds = float(formula.evaluateReal({}))
    except (FormulaError, TypeError, ValueError):
      return None
    if not (math.isfinite(seconds) and seconds > 0.0):
      return None
    return seconds

  def getProblem(self) -> Optional[str]:
    """Says what keeps Emma from compiling, or gives None: seconds that
    are no positive number, or a custom size not allowed."""
    if self.getSeconds() is None:
      return 'Write a positive number of seconds.'
    if self.getFrameSize() is None:
      return ('Write a width and a height of %d to %d pixels.'
              % self.SIDE_RANGE)
    return None

  def getChoice(self) -> Optional[Choice]:
    """Gives the names checked, the seconds, the rate and the size of
    the frames; None where 'getProblem' tells a problem."""
    if self.getProblem() is not None:
      return None
    return (self.getNames(), self.getSeconds(), self.getRate(),
            self.getFrameSize())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSheet(self, sheet: Sheet) -> None:
    """
    Shows the parameters of a sheet, and is told when they change.

    Raises
    ------

    TypeException
      It is not a 'Sheet'.
    """
    if not isinstance(sheet, Sheet):
      raise TypeException('sheet', sheet, Sheet)
    self.__panel_sheet__ = sheet
    sheet.addListener(self._noteSheet)
    self._syncBoxes()

  def setSizeSource(self, source: SizeSource) -> None:
    """Has a function give the size of the canvas, which the size of
    the frames follows; see 'getFrameSize'."""
    self.__size_source__ = source

  def setActions(self, actions: Dict[str, Callable[[], None]]) -> None:
    """Has each button run a function, by its key: 'compile', 'play',
    'mp4', 'gif' and 'drop'."""
    for key, action in actions.items():
      self.__panel_buttons__[key].clicked.connect(
          lambda *_, run=action: run())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteSheet(self, change: str) -> None:
    """The parameters changed: the boxes follow."""
    if change == 'ranges':
      self._syncBoxes()

  def _noteBox(self) -> None:
    """A box was checked or not: the seconds follow, unless typed."""
    for name, box in self.__name_boxes__.items():
      self.__name_checks__[name] = box.isChecked()
    if not self.__seconds_typed__:
      self.setLoopSeconds()
    self._noteChange()

  def _noteChange(self) -> None:
    """Something changed: the count of frames and the guess of memory
    follow, and 'Compile' is allowed only where there is no problem,
    see 'getProblem'."""
    problem = self.getProblem()
    compiling = self.__panel_buttons__['compile']
    if problem is not None:
      self.__count_label__.setText(problem)
      compiling.setEnabled(False)
      return
    seconds = self.getSeconds()
    frames = max(1, int(round(seconds * self.getRate())))
    width, height = self.getFrameSize()
    if self.SIZES[self.__size_box__.currentIndex()][1] != 'custom':
      self.__last_size__ = (width, height)
    memory = frames * width * height * self.BYTES_A_PIXEL
    text = '%d frames of %d x %d, about %.0f MB' % (
        frames, width, height, memory / 1.0e6)
    if memory > self.MUCH_MEMORY:
      text += ('<br><span style="color: #eca256;">That is much memory: '
               'fewer seconds, fewer frames a second or smaller frames '
               'keep it smaller.</span>')
    self.__count_label__.setText(text)
    compiling.setEnabled(True)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """An empty panel: its fields, its buttons, and no parameters."""
    super().__init__(parent)
    self.__name_boxes__, self.__name_checks__ = {}, {}
    grid = QGridLayout()
    grid.addWidget(QLabel('Moving'), 0, 0)
    boxes = QVBoxLayout()
    empty = QLabel('The lines have no parameters.')
    boxes.addWidget(empty)
    grid.addLayout(boxes, 0, 1)
    seconds = QLineEdit('5')
    seconds.textEdited.connect(lambda *_: self._noteTyped())
    loop = QPushButton('One Loop')
    loop.setToolTip('The seconds after which the parameters checked '
                    'are back where they began')
    loop.clicked.connect(lambda *_: self._loopAgain())
    timing = QHBoxLayout()
    timing.addWidget(seconds, 1)
    timing.addWidget(loop)
    grid.addWidget(QLabel('Seconds'), 1, 0)
    grid.addLayout(timing, 1, 1)
    rate = QComboBox()
    for value in Emma.RATES:
      rate.addItem('%d frames a second' % value)
    rate.setCurrentIndex(Emma.RATES.index(self.DEFAULT_RATE))
    rate.currentIndexChanged.connect(lambda *_: self._noteChange())
    grid.addWidget(QLabel('Rate'), 2, 0)
    grid.addWidget(rate, 2, 1)
    size = QComboBox()
    for text, _, __ in self.SIZES:
      size.addItem(text)
    size.setToolTip('The frames show what the canvas shows, in more '
                    'pixels or fewer; text and lines stay as large')
    size.currentIndexChanged.connect(lambda *_: self._noteSize())
    grid.addWidget(QLabel('Size'), 3, 0)
    grid.addWidget(size, 3, 1)
    custom = QWidget()
    sides = QHBoxLayout(custom)
    sides.setContentsMargins(0, 0, 0, 0)
    fields = []
    for tip in ('The width of the frames, in pixels',
                'The height of the frames, in pixels'):
      field = QLineEdit()
      field.setToolTip(tip)
      field.textEdited.connect(lambda *_: self._noteChange())
      fields.append(field)
    sides.addWidget(fields[0], 1)
    sides.addWidget(QLabel('x'))
    sides.addWidget(fields[1], 1)
    sides.addWidget(QLabel('pixels'))
    custom.setVisible(False)
    grid.addWidget(custom, 4, 1)
    count = QLabel()
    count.setWordWrap(True)
    grid.addWidget(count, 5, 1)
    buttons = {}
    rows = QVBoxLayout(self)
    rows.setContentsMargins(6, 6, 6, 6)
    rows.addLayout(grid)
    for keys in (('compile', 'play'), ('mp4', 'gif', 'drop')):
      row = QHBoxLayout()
      for key in keys:
        button = QPushButton(self.BUTTON_TEXTS[key])
        button.setToolTip(self.BUTTON_TIPS[key])
        buttons[key] = button
        row.addWidget(button)
      rows.addLayout(row)
    state = QLabel()
    state.setWordWrap(True)
    rows.addWidget(state)
    rows.addStretch(1)
    self.__box_column__, self.__empty_label__ = boxes, empty
    self.__seconds_field__, self.__rate_box__ = seconds, rate
    self.__size_box__, self.__custom_row__ = size, custom
    self.__width_field__, self.__height_field__ = fields
    self.__count_label__, self.__state_label__ = count, state
    self.__panel_buttons__ = buttons
    self._noteChange()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteSize(self) -> None:
    """A size was chosen: the fields of the width and the height show
    for 'Custom size' only, filled the first time with the size chosen
    before."""
    kind = self.SIZES[self.__size_box__.currentIndex()][1]
    custom = kind == 'custom'
    if custom and not self.__custom_filled__:
      self.__custom_filled__ = True
      width, height = self.__last_size__ or (1920, 1080)
      self.__width_field__.setText(str(width))
      self.__height_field__.setText(str(height))
    self.__custom_row__.setVisible(custom)
    self._noteChange()

  def _noteTyped(self) -> None:
    """The user typed seconds: they no longer follow the boxes."""
    self.__seconds_typed__ = True
    self._noteChange()

  def _loopAgain(self) -> None:
    """The seconds become a loop again, and follow the boxes."""
    self.__seconds_typed__ = False
    self.setLoopSeconds()
    self._noteChange()

  def setLoopSeconds(self) -> None:
    """Sets the seconds to a loop without a seam of the parameters
    checked."""
    sheet = self.__panel_sheet__
    if sheet is not None:
      self.__seconds_field__.setText('%g' % Emma.findLoopSeconds(
          sheet, self.getNames()))

  def _syncBoxes(self) -> None:
    """Makes a box for each parameter of the sheet, as checked as the
    user left it, or checked where it is new, and drops the boxes of
    parameters gone."""
    names = [p.getName() for p in self.getSheet().getParameters()]
    boxes, column = self.__name_boxes__, self.__box_column__
    if list(boxes) == names:
      return
    for box in boxes.values():
      column.removeWidget(box)
      box.hide()
      box.deleteLater()
    boxes.clear()
    for name in names:
      box = QCheckBox(name)
      box.setChecked(self.__name_checks__.get(name, True))
      box.clicked.connect(lambda *_: self._noteBox())
      column.addWidget(box)
      boxes[name] = box
    self.__empty_label__.setVisible(not names)
    if not self.__seconds_typed__:
      self.setLoopSeconds()
    self._noteChange()

  def showState(self, emma: Emma) -> None:
    """Shows what Emma compiled, and lets the buttons run that can: all
    but 'Compile' need frames."""
    filled = not emma.isEmpty()
    buttons = self.__panel_buttons__
    buttons['play'].setText('Stop' if emma.isPlaying() else 'Play')
    for key in ('play', 'mp4', 'gif', 'drop'):
      buttons[key].setEnabled(filled)
    self.__state_label__.setText(emma.describe())
    self._noteChange()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
