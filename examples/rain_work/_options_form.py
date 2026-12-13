"""OptionsForm is a form of options of RainWork: a widget for each option,
as the scheme of colors of a complex map, or the axes and the legend of
the plane."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtWidgets import QCheckBox, QComboBox
from cutienator.QtWidgets import QGridLayout, QHBoxLayout, QLabel
from cutienator.QtWidgets import QLineEdit, QPushButton, QVBoxLayout
from cutienator.QtWidgets import QWidget

from ..cute_kit import ScaleBar, Theme

from ._formula_error import FormulaError

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Optional, Tuple

  from ._style_option import StyleOption

  OptionsSource = Callable[[], Tuple[StyleOption, ...]]
  ValuesSource = Callable[[], Dict[str, Any]]
  ValueAction = Callable[[str, Any], None]


class OptionsForm(QWidget):
  """
  Options, each changing what they belong to at once. The form asks
  three functions: which options there are, the values set, and what
  sets one; so it serves the look of a line, see 'LookPanel', and the
  look of the plane, see 'PlaneLook' and 'OptionsDialog', alike.

  The widgets
  -----------

  - A choice: a 'QComboBox', whose signal 'currentIndexChanged' sets
    it.
  - A number: a 'ScaleBar' of 'cute_kit'.
  - A text: a 'QLineEdit', whose signal 'editingFinished' sets it.
    Where the text is refused, the form says why under the options,
    and the field shows the text set before.
  - A flag: a 'QCheckBox', whose signal 'clicked' sets it.

  'Defaults' sets every option to its default. 'showOptions' makes the
  widgets anew, as the options may be others since they were last
  shown.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __options_source__ = None
  __values_source__ = None
  __value_action__ = None
  __reset_action__ = None
  #  What the form says where there are no options.
  __empty_text__ = 'There are no options here.'
  __option_holder__ = None
  __holder_column__ = None
  __problem_label__ = None
  #  Whether the widgets are being set, so their signals set nothing.
  __form_showing__ = False

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setEmptyText(self, text: str) -> None:
    """Sets what the form says where there are no options."""
    self.__empty_text__ = text

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteValue(self, option: StyleOption, value: Any) -> None:
    """A widget set a value: it is set, unless the widgets are being
    set; where it is refused, the form says why, and shows again."""
    if self.__form_showing__:
      return
    try:
      self.__value_action__(option.getKey(), value)
    except FormulaError as error:
      self.__problem_label__.setText(str(error))
      self.__problem_label__.show()
      self.showOptions(keepProblem=True)
      return
    self.__problem_label__.hide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, options: OptionsSource, values: ValuesSource,
               action: ValueAction,
               parent: Optional[QWidget] = None,
               reset: Optional[Callable[[], None]] = None) -> None:
    """A form of the options a function gives, showing the values
    another gives, and setting each through a third. 'Defaults' runs
    'reset' where it is given, as dropping every value set, so the
    defaults show as they are where they depend on more; otherwise it
    sets each option to its default."""
    super().__init__(parent)
    self.__options_source__ = options
    self.__values_source__ = values
    self.__value_action__ = action
    self.__reset_action__ = reset
    column = QVBoxLayout(self)
    problem = QLabel()
    problem.setWordWrap(True)
    problem.setStyleSheet('color: %s;' % Theme.getColor('red').name())
    problem.hide()
    buttons = QHBoxLayout()
    buttons.addStretch(1)
    for text, run in (('Defaults', self.resetOptions),):
      button = QPushButton(text)
      button.clicked.connect(lambda *_, job=run: job())
      buttons.addWidget(button)
    column.addWidget(problem)
    column.addLayout(buttons)
    self.__holder_column__ = column
    self.__problem_label__ = problem

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _createWidget(self, option: StyleOption, value: Any) -> QWidget:
    """Gives the widget of an option, showing a value."""
    kind = option.getKind()
    if kind == 'choice':
      box = QComboBox()
      choices = option.getChoices()
      for choice in choices:
        box.addItem(choice)
      box.setCurrentIndex(choices.index(value))
      box.currentIndexChanged.connect(
          lambda index: self._noteValue(option, choices[index]))
      return box
    if kind == 'text':
      field = QLineEdit(value)
      field.editingFinished.connect(
          lambda: self._noteValue(option, field.text()))
      return field
    if kind == 'flag':
      check = QCheckBox()
      check.setChecked(value)
      check.clicked.connect(
          lambda *_: self._noteValue(option, check.isChecked()))
      return check
    bar = ScaleBar()
    low, high = option.getRange()
    bar.setRange(low, high, option.getDigits())
    bar.setValue(value)
    bar.setAction(lambda number: self._noteValue(option, number))
    return bar

  def showOptions(self, keepProblem: bool = False) -> None:
    """Makes the widgets of the options there are now, each showing the
    value set, or the default."""
    options = self.__options_source__()
    values = self.__values_source__()
    if not keepProblem:
      self.__problem_label__.hide()
    if self.__option_holder__ is not None:
      self.__holder_column__.removeWidget(self.__option_holder__)
      self.__option_holder__.hide()
      self.__option_holder__.deleteLater()
    holder = QWidget()
    grid = QGridLayout(holder)
    self.__form_showing__ = True
    try:
      for row, option in enumerate(options):
        value = values.get(option.getKey(), option.getDefault())
        grid.addWidget(QLabel(option.getLabel()), row, 0)
        grid.addWidget(self._createWidget(option, value), row, 1)
    finally:
      self.__form_showing__ = False
    if not options:
      grid.addWidget(QLabel(self.__empty_text__), 0, 0)
    self.__holder_column__.insertWidget(0, holder)
    self.__option_holder__ = holder

  def resetOptions(self) -> None:
    """Sets every option to its default, and shows them."""
    if self.__reset_action__ is not None:
      self.__reset_action__()
    else:
      for option in self.__options_source__():
        self.__value_action__(option.getKey(), option.getDefault())
    self.showOptions()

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
