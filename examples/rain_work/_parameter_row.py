"""ParameterRow is one parameter in the panel of parameters of RainWork:
its slider, its play button, its range and how it plays."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from cutienator.QtWidgets import QCheckBox, QHBoxLayout, QLabel
from cutienator.QtWidgets import QLineEdit, QPushButton, QVBoxLayout
from cutienator.QtWidgets import QWidget

from ..cute_kit import ScaleBar

from ._formula import Formula
from ._formula_error import FormulaError
from ._sheet import Sheet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional

  from ._parameter import Parameter


class ParameterRow(QWidget):
  """
  The row of a parameter. Above: the play button and the slider, a
  'ScaleBar' of 'cute_kit', showing the name and the value. Below: the
  range, from and to, the seconds a sweep takes, and whether it bounces
  at the ends. A number of the range may be written as a formula of
  numbers, as '2*pi'.

  The button, the fields and the box reach the sheet through Qt's
  signals 'clicked' and 'editingFinished'. The box uses 'clicked', not
  'toggled': 'toggled' is sent as well where the row checks the box
  itself to show the sheet, which would tell the sheet again.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def readNumber(text: str) -> float:
    """
    Gives the number a text gives, as '2*pi'.

    Raises
    ------

    FormulaError
      It uses a name, or gives no finite real number.
    """
    formula = Formula.parse(text)
    if formula.getNames():
      raise FormulaError('A number of a range uses no names.')
    value = float(formula.evaluateReal({}))
    if not math.isfinite(value):
      raise FormulaError('A number of a range is finite.')
    return value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  PLAY = '▶'
  PAUSE = '❚❚'

  #  Fallback Variables

  #  Private Variables
  __row_sheet__ = None
  __row_name__ = None
  __play_button__ = None
  __value_bar__ = None
  __low_field__ = None
  __high_field__ = None
  __period_field__ = None
  __bounce_box__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getName(self) -> str:
    """Gives the name of the parameter."""
    return self.__row_name__

  def _getParameter(self) -> Parameter:
    """Gives the parameter."""
    return self.__row_sheet__.getParameter(self.__row_name__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteField(self, field: QLineEdit,
                 apply: Callable[[float], None]) -> None:
    """A field was edited: its number is applied, or the field shows
    what it showed where the number is not allowed."""
    try:
      apply(self.readNumber(field.text()))
    except (FormulaError, ValueError) as error:
      field.setToolTip(str(error))
      self.showRanges()
      return
    field.setToolTip('')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, sheet: Sheet, name: str,
               parent: Optional[QWidget] = None) -> None:
    """
    The row of a parameter of a sheet.

    Raises
    ------

    TypeException
      The sheet is not a 'Sheet'.
    """
    if not isinstance(sheet, Sheet):
      raise TypeException('sheet', sheet, Sheet)
    super().__init__(parent)
    self.__row_sheet__, self.__row_name__ = sheet, name
    play = QPushButton(self.PLAY)
    play.setFixedWidth(34)
    play.setToolTip('Play or pause %s' % name)
    play.clicked.connect(lambda *_: sheet.setPlaying(
        name, not self._getParameter().isPlaying()))
    bar = ScaleBar()
    bar.setName(name)
    bar.setAction(lambda value: sheet.setValue(name, value))
    fields = []
    for tip in ('From', 'To', 'Seconds a sweep takes'):
      field = QLineEdit()
      field.setFixedWidth(64)
      field.setToolTip(tip)
      fields.append(field)
    low, high, period = fields
    low.editingFinished.connect(lambda: self._noteField(
        low, lambda v: sheet.setRange(name, v, self._getParameter()
                                      .getHigh())))
    high.editingFinished.connect(lambda: self._noteField(
        high, lambda v: sheet.setRange(name, self._getParameter()
                                       .getLow(), v)))
    period.editingFinished.connect(lambda: self._noteField(
        period, lambda v: sheet.setPeriod(name, v)))
    bounce = QCheckBox('bounce')
    bounce.setToolTip('Turn at the ends, instead of starting again')
    bounce.clicked.connect(
        lambda *_: sheet.setBouncing(name, bounce.isChecked()))
    top = QHBoxLayout()
    top.setContentsMargins(0, 0, 0, 0)
    top.addWidget(play)
    top.addWidget(bar, 1)
    below = QHBoxLayout()
    below.setContentsMargins(38, 0, 0, 0)
    for widget in (QLabel('from'), low, QLabel('to'), high,
                   QLabel('sweep'), period, QLabel('s'), bounce):
      below.addWidget(widget)
    below.addStretch(1)
    rows = QVBoxLayout(self)
    rows.setContentsMargins(4, 4, 4, 6)
    rows.setSpacing(3)
    rows.addLayout(top)
    rows.addLayout(below)
    self.__play_button__, self.__value_bar__ = play, bar
    self.__low_field__, self.__high_field__ = low, high
    self.__period_field__, self.__bounce_box__ = period, bounce
    self.showRanges()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def showValue(self) -> None:
    """Shows the value on the slider."""
    self.__value_bar__.setValue(self._getParameter().getValue())

  def showRanges(self) -> None:
    """Shows the range, the sweep, the bounce and whether it plays."""
    parameter = self._getParameter()
    low, high = parameter.getLow(), parameter.getHigh()
    span = high - low
    digits = max(2, min(6, 2 - int(math.floor(math.log10(span)))))
    self.__value_bar__.setRange(low, high, digits)
    for field, value in ((self.__low_field__, low),
                         (self.__high_field__, high),
                         (self.__period_field__, parameter.getPeriod())):
      if not field.hasFocus():
        field.setText('%g' % value)
    if self.__bounce_box__.isChecked() != parameter.isBouncing():
      self.__bounce_box__.setChecked(parameter.isBouncing())
    playing = parameter.isPlaying()
    self.__play_button__.setText(self.PAUSE if playing else self.PLAY)
    self.showValue()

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
