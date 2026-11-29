"""WaveformBank keeps the outline of the sound of each file of Cute
Video, and grows them while the program goes on."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QObject

from ._waveform import Waveform

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List, Optional

  from cutienator.QtCore import QTimerEvent

  from ._media_item import MediaItem

  Listener = Callable[[], None]


class WaveformBank(QObject):
  """
  One 'Waveform' for each file with sound, begun the first time it is
  asked for. 'timerEvent', a function Qt calls itself, written anew
  here, polls the outlines not yet done, and tells the listeners when
  one grew, so the timeline draws it as it grows.

  The decoder of Qt holds only a few buffers ahead, and decodes the
  next when one is read; so while an outline is not done, the timer
  ticks whenever Qt has nothing else to do, a timer of 0 milliseconds,
  and the file is decoded about as fast as the machine can. When every
  outline is done, the timer is stopped, and costs nothing.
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
  __bank_waves__ = None
  __bank_listeners__ = None
  #  The id of the timer, while an outline is not done.
  __bank_timer__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def addListener(self, listener: Listener) -> None:
    """Has a function called whenever an outline grows."""
    self.__bank_listeners__.append(listener)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QObject] = None) -> None:
    """An empty bank, ticking."""
    super().__init__(parent)
    self.__bank_waves__ = {}  # type: Dict[str, Waveform]
    self.__bank_listeners__ = []  # type: List[Listener]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def get(self, item: MediaItem) -> Waveform:
    """Gives the outline of the sound of a file, begun the first time."""
    wave = self.__bank_waves__.get(item.getPath())
    if wave is None:
      wave = Waveform()
      wave.setItem(item)
      self.__bank_waves__[item.getPath()] = wave
      if self.__bank_timer__ is None:
        self.__bank_timer__ = self.startTimer(0)
    return wave

  def poll(self) -> None:
    """Grows every outline not done, and tells the listeners if one
    grew."""
    grew = False
    for wave in self.__bank_waves__.values():
      grew = wave.poll() or grew
    if all(wave.isDone() for wave in self.__bank_waves__.values()):
      if self.__bank_timer__ is not None:
        self.killTimer(self.__bank_timer__)
        self.__bank_timer__ = None
    if grew:
      for listener in self.__bank_listeners__:
        listener()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def timerEvent(self, event: QTimerEvent) -> None:
    """Qt's timer ticked."""
    self.poll()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
