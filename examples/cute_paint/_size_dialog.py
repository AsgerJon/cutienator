"""SizeDialog asks the user for the size of a picture, and for a new
picture also what it is filled with."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QObject
from cutienator.QtWidgets import QComboBox, QDialog, QDialogButtonBox
from cutienator.QtWidgets import QFormLayout, QSpinBox, QVBoxLayout
from cutienator.QtWidgets import QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Sequence, Tuple


class SizeDialog(QDialog):
  """
  A dialog asking for a width and a height in pixels and, when it is
  given the choices, what a new picture is filled with. 'askSize' opens
  one and gives what was chosen. Qt's 'QInputDialog.getInt' asks for
  one number at a time; this asks for all of it at once.

  Its buttons reach it as in C++, by the names of the signal and the
  slot: 'accepted()' of the buttons is connected to 'accept()' of the
  dialog, both of Qt.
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
  __width_box__ = None
  __height_box__ = None
  __fill_box__ = None
  __form_layout__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSize(self) -> Tuple[int, int]:
    """Gives the width and the height chosen."""
    return self.__width_box__.value(), self.__height_box__.value()

  def getFill(self) -> int:
    """Gives the index of the fill chosen, or -1 when there was no
    choice."""
    if self.__fill_box__ is None:
      return -1
    return self.__fill_box__.currentIndex()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSize(self, width: int, height: int) -> None:
    """Sets the width and the height to begin with."""
    self.__width_box__.setValue(width)
    self.__height_box__.setValue(height)

  def setFills(self, fills: Sequence[str]) -> None:
    """Offers what a new picture may be filled with, the first chosen."""
    self.__fill_box__ = QComboBox()
    for fill in fills:
      self.__fill_box__.addItem(fill)
    self.__form_layout__.addRow('Fill with', self.__fill_box__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The boxes of the width and the height and the buttons, laid out."""
    super().__init__(parent)
    boxes = []
    for _ in range(2):
      box = QSpinBox()
      box.setRange(1, 8000)
      box.setSuffix(' px')
      box.setMinimumWidth(140)
      boxes.append(box)
    self.__width_box__, self.__height_box__ = boxes
    self.__form_layout__ = QFormLayout()
    self.__form_layout__.addRow('Width', self.__width_box__)
    self.__form_layout__.addRow('Height', self.__height_box__)
    Standard = QDialogButtonBox.StandardButton
    buttons = QDialogButtonBox(Standard.Ok | Standard.Cancel)
    QObject.connect(buttons, '2accepted()', self, '1accept()')
    QObject.connect(buttons, '2rejected()', self, '1reject()')
    layout = QVBoxLayout(self)
    layout.addLayout(self.__form_layout__)
    layout.addWidget(buttons)

  @classmethod
  def askSize(cls, parent: QWidget, title: str, width: int, height: int,
              fills: Sequence[str] = ()) -> Optional[Tuple[int, int, int]]:
    """Asks for a size, beginning with a width and a height, and what to
    fill with when fills are offered. Gives the width, the height and
    the index of the fill chosen, -1 when none were offered, or None
    when the dialog was cancelled."""
    dialog = cls(parent)
    dialog.setWindowTitle(title)
    dialog.setSize(width, height)
    if fills:
      dialog.setFills(fills)
    if dialog.exec() != QDialog.DialogCode.Accepted.value:
      return None
    return (*dialog.getSize(), dialog.getFill())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
