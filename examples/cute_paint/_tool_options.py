"""ToolOptions is the panel of Cute Paint under the toolbox: the name of
the tool, how it is used, and the bars of size, opacity and threshold."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtWidgets import QLabel, QVBoxLayout, QWidget

from ..cute_kit import ScaleBar

from ._tool_settings import ToolSettings

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class ToolOptions(QWidget):
  """
  The options of the tools: the name of the tool chosen and how it is
  used, and a 'ScaleBar' each for the size of the brush, the opacity,
  and the threshold of the bucket. The bars set the settings, and follow
  them when something else changes them, as the keys [ and ].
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
  __options_settings__ = None
  __tool_title__ = None
  __tool_hint__ = None
  __size_bar__ = None
  __opacity_bar__ = None
  __threshold_bar__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSettings(self) -> ToolSettings:
    """
    Gives the settings the bars set.

    Raises
    ------

    MissingVariable
      'setSettings' has not been called.
    """
    if self.__options_settings__ is None:
      raise MissingVariable(self, '__options_settings__', ToolSettings)
    return self.__options_settings__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSettings(self, settings: ToolSettings) -> None:
    """
    Sets the settings the bars set, and is told when they change.

    Raises
    ------

    TypeException
      They are not 'ToolSettings'.
    """
    if not isinstance(settings, ToolSettings):
      raise TypeException('settings', settings, ToolSettings)
    self.__options_settings__ = settings
    self.__size_bar__.setAction(settings.setSize)
    self.__opacity_bar__.setAction(
        lambda value: settings.setOpacity(value / 100.0))
    self.__threshold_bar__.setAction(settings.setThreshold)
    settings.addListener(self._noteSettings)
    self._noteSettings()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteSettings(self) -> None:
    """Shows the tool chosen and the values of the settings."""
    settings = self.getSettings()
    tool = settings.getTool()
    self.__tool_title__.setText(
        '<b>%s</b> &nbsp; <span style="color: gray">%s</span>' % (
            tool.getName(), tool.getKey()))
    self.__tool_hint__.setText(tool.getHint())
    self.__size_bar__.setValue(settings.getSize())
    self.__opacity_bar__.setValue(settings.getOpacity() * 100.0)
    self.__threshold_bar__.setValue(settings.getThreshold())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The panel, its labels and bars laid out; 'setSettings' gives them
    their values."""
    super().__init__(parent)
    layout = QVBoxLayout(self)
    layout.setContentsMargins(8, 6, 8, 8)
    layout.setSpacing(6)
    self.__tool_title__ = QLabel()
    self.__tool_hint__ = QLabel()
    self.__tool_hint__.setWordWrap(True)
    layout.addWidget(self.__tool_title__)
    layout.addWidget(self.__tool_hint__)
    bars = []
    for name, low, high, digits, unit in (
        ('Size', 1.0, 400.0, 1, ' px'),
        ('Opacity', 0.0, 100.0, 1, ' %'),
        ('Threshold', 0.0, 255.0, 0, '')):
      bar = ScaleBar()
      bar.setName(name)
      bar.setRange(low, high, digits, unit)
      layout.addWidget(bar)
      bars.append(bar)
    self.__size_bar__, self.__opacity_bar__, self.__threshold_bar__ = bars
    layout.addStretch()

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
