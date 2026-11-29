"""FrameSource gives the frames of one video file of Cute Video, sought
or played, and plays its sound."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtCore import QUrl
from cutienator.QtMultimedia import QAudioOutput, QMediaPlayer, QVideoSink

from ._pump import Pump

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from cutienator.QtGui import QImage

  from ._media_item import MediaItem


class FrameSource:
  """
  The frames of one video file: a 'QMediaPlayer' showing into a
  'QVideoSink', and, for the preview, playing its sound to a
  'QAudioOutput'.

  Asking, not being told
  ----------------------

  cutienator has no signals yet, so no frame is announced. Whoever wants
  one asks: 'seek' sets the paused player to a time, and 'isShowing'
  says when the sink shows the frame of that time; 'takeImage' gives
  the frame the sink shows, as a 'QImage', made once for each frame.
  The 'Transport' asks at each tick of its timer; the 'Exporter' waits
  for each frame with 'frameAt'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  How long to wait for Qt to load a file, or show a frame.
  WAIT_SECONDS = 10.0

  #  Fallback Variables

  #  Private Variables
  __source_item__ = None
  __source_player__ = None
  __source_sink__ = None
  __source_output__ = None
  #  The time last sought, so a seek to it again does nothing.
  __asked_time__ = None
  #  The frame last made into an image, by its start, and the image.
  __image_start__ = None
  __source_image__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getItem(self) -> MediaItem:
    """Gives the file whose frames these are."""
    if self.__source_item__ is None:
      raise MissingVariable(self, '__source_item__', object)
    return self.__source_item__

  def getPosition(self) -> int:
    """Gives where the player is, in milliseconds."""
    return self.__source_player__.position()

  def isPlaying(self) -> bool:
    """Says whether the player plays."""
    return self.__source_player__.isPlaying()

  def isShowing(self, at: float) -> bool:
    """Says whether the sink shows the frame of a time of the file, in
    milliseconds."""
    frame = self.__source_sink__.videoFrame()
    if not frame.isValid():
      return False
    start, end, wanted = frame.startTime(), frame.endTime(), at * 1000.0
    if end <= start:
      end = start + 40000
    return start - 1000 <= wanted < end + 1000

  def takeImage(self) -> Optional[QImage]:
    """Gives the frame the sink shows, or None while it shows none. A
    frame is made into a 'QImage' once, and kept until the next."""
    frame = self.__source_sink__.videoFrame()
    if not frame.isValid():
      return None
    if frame.startTime() != self.__image_start__:
      self.__source_image__ = frame.toImage()
      self.__image_start__ = frame.startTime()
    return self.__source_image__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setItem(self, item: MediaItem, sound: bool) -> None:
    """Opens a video file, with its sound played when asked for, and
    waits until it is loaded."""
    Status = QMediaPlayer.MediaStatus
    self.__source_item__ = item
    self.__source_player__ = QMediaPlayer()
    self.__source_sink__ = QVideoSink()
    self.__source_player__.setVideoSink(self.__source_sink__)
    if sound:
      self.__source_output__ = QAudioOutput()
      self.__source_player__.setAudioOutput(self.__source_output__)
    self.__source_player__.setSource(QUrl.fromLocalFile(item.getPath()))
    Pump.until(lambda: self.__source_player__.mediaStatus() in (
        Status.LoadedMedia, Status.BufferedMedia, Status.InvalidMedia),
               self.WAIT_SECONDS)
    self.__source_player__.pause()

  def setMuted(self, muted: bool) -> None:
    """Mutes the sound played, or not."""
    if self.__source_output__ is not None:
      self.__source_output__.setMuted(muted)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def seek(self, at: float) -> None:
    """Pauses the player at a time of the file, in milliseconds, unless
    it is there already; the sink then shows its frame, soon."""
    player = self.__source_player__
    if player.isPlaying():
      player.pause()
    if self.__asked_time__ == int(at) or self.isShowing(at):
      return
    self.__asked_time__ = int(at)
    player.setPosition(int(at))

  def play(self, at: float) -> None:
    """Plays from a time of the file, in milliseconds."""
    self.__asked_time__ = None
    self.__source_player__.setPosition(int(at))
    self.__source_player__.play()

  def pause(self) -> None:
    """Pauses the player where it is."""
    self.__asked_time__ = None
    self.__source_player__.pause()

  def frameAt(self, at: float) -> Optional[QImage]:
    """Gives the frame of a time of the file, waiting for it, or None
    when the file shows none there, as past its end."""
    self.seek(at)
    Pump.until(lambda: self.isShowing(at), self.WAIT_SECONDS)
    return self.takeImage()

  def close(self) -> None:
    """Stops the player and lets Qt remove it."""
    self.__source_player__.stop()
    self.__source_player__.deleteLater()
    self.__source_sink__.deleteLater()
    if self.__source_output__ is not None:
      self.__source_output__.deleteLater()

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
