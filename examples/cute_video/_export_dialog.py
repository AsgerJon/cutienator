"""ExportDialog asks the user for the size and the frames a second of a
video Cute Video exports."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QObject
from cutienator.QtWidgets import QComboBox, QDialog, QDialogButtonBox
from cutienator.QtWidgets import QFormLayout, QVBoxLayout, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple


class ExportDialog(QDialog):
  """
  A dialog asking for the size of the video exported, of 'SIZES', and
  its frames a second, of 'RATES'. 'askExport' opens one and gives what
  was chosen. Its buttons reach it as in C++, by the names of the signal
  and the slot: 'accepted()' of the buttons to 'accept()' of the
  dialog, both of Qt.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  SIZES = ((1920, 1080), (1280, 720), (854, 480), (640, 360))
  RATES = (24, 25, 30, 60)

  #  Fallback Variables

  #  Private Variables
  __size_box__ = None
  __rate_box__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getChoice(self) -> Tuple[Tuple[int, int], int]:
    """Gives the size and the frames a second chosen."""
    size = self.SIZES[self.__size_box__.currentIndex()]
    rate = self.RATES[self.__rate_box__.currentIndex()]
    return size, rate

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    """The two choices and the buttons, laid out."""
    super().__init__(parent)
    self.__size_box__, self.__rate_box__ = QComboBox(), QComboBox()
    for width, height in self.SIZES:
      self.__size_box__.addItem('%d x %d' % (width, height))
    for rate in self.RATES:
      self.__rate_box__.addItem('%d frames a second' % rate)
    self.__size_box__.setCurrentIndex(1)
    self.__rate_box__.setCurrentIndex(2)
    form = QFormLayout()
    form.addRow('Size', self.__size_box__)
    form.addRow('Rate', self.__rate_box__)
    Standard = QDialogButtonBox.StandardButton
    buttons = QDialogButtonBox(Standard.Ok | Standard.Cancel)
    QObject.connect(buttons, '2accepted()', self, '1accept()')
    QObject.connect(buttons, '2rejected()', self, '1reject()')
    layout = QVBoxLayout(self)
    layout.addLayout(form)
    layout.addWidget(buttons)

  @classmethod
  def askExport(cls, parent: QWidget
                ) -> Optional[Tuple[Tuple[int, int], int]]:
    """Asks for the size and the frames a second, and gives them, or
    None when the dialog was cancelled."""
    dialog = cls(parent)
    dialog.setWindowTitle('Export Video')
    if dialog.exec() != QDialog.DialogCode.Accepted.value:
      return None
    return dialog.getChoice()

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
