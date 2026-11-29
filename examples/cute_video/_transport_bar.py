"""TransportBar is the row of buttons of Cute Video under the preview,
that plays, pauses and moves the playhead, and the time it is at."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtCore import Qt
from cutienator.QtWidgets import QHBoxLayout, QLabel, QWidget

from ..cute_kit import IconStrip
from ._video_icons import VideoIcons

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from cutienator.QtCore import QRectF
  from cutienator.QtGui import QPainter

  from ._transport import Transport


class TransportBar(QWidget):
  """
  Buttons to go to the start, a frame back, play or pause, a frame on,
  and to the end; and the time of the playhead, of the length of the
  project. The button of playing shows a pause while playing. The
  transport tells the bar when the playhead moves, through a plain
  Python function.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def formatTime(at: float) -> str:
    """Gives a time in milliseconds as minutes, seconds and hundredths,
    as '1:05.40'."""
    hundredths = int(round(at / 10.0))
    minutes, rest = divmod(hundredths, 6000)
    return '%d:%02d.%02d' % (minutes, rest // 100, rest % 100)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __bar_transport__ = None
  __bar_buttons__ = None
  __time_label__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getTransport(self) -> Transport:
    """Gives the transport the buttons work."""
    if self.__bar_transport__ is None:
      raise MissingVariable(self, '__bar_transport__', object)
    return self.__bar_transport__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setTransport(self, transport: Transport) -> None:
    """Works a transport, and is told when it moves."""
    self.__bar_transport__ = transport
    strip = self.__bar_buttons__
    strip.addButton(VideoIcons.drawToStart, 'Go to the start  (Home)',
                    lambda: transport.seek(0))
    strip.addButton(VideoIcons.drawStepBack, 'A frame back  (Left)',
                    lambda: transport.step(-1))
    strip.addButton(self._drawPlayOrPause, 'Play or pause  (Space)',
                    transport.toggle)
    strip.addButton(VideoIcons.drawStepForward, 'A frame on  (Right)',
                    lambda: transport.step(1))
    project = transport.getProject()
    strip.addButton(VideoIcons.drawToEnd, 'Go to the end  (End)',
                    lambda: transport.seek(project.getLength()))
    transport.addListener(self._noteTransport)
    self._noteTransport()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteTransport(self) -> None:
    """The playhead moved: the time follows it."""
    transport = self.getTransport()
    self.__time_label__.setText('%s / %s' % (
        self.formatTime(transport.getPlayhead()),
        self.formatTime(transport.getProject().getLength())))
    self.__bar_buttons__.update()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The buttons and the time, side by side."""
    super().__init__(parent)
    self.__bar_buttons__ = IconStrip()
    self.__time_label__ = QLabel()
    self.__time_label__.setMinimumWidth(150)
    self.__time_label__.setAlignment(Qt.AlignmentFlag.AlignRight
                                     | Qt.AlignmentFlag.AlignVCenter)
    layout = QHBoxLayout(self)
    layout.setContentsMargins(8, 2, 8, 2)
    layout.addStretch()
    layout.addWidget(self.__bar_buttons__)
    layout.addWidget(self.__time_label__)
    layout.addStretch()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _drawPlayOrPause(self, painter: QPainter, rect: QRectF) -> None:
    """Draws a pause while playing, and a play triangle while paused."""
    if self.getTransport().isPlaying():
      VideoIcons.drawPause(painter, rect)
    else:
      VideoIcons.drawPlay(painter, rect)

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
