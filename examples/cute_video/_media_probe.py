"""MediaProbe reads what Cute Video needs of a file of media: its kind,
length, size, sound and a small picture."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cutienator.QtCore import QUrl, Qt
from cutienator.QtGui import QImage
from cutienator.QtMultimedia import QMediaPlayer, QVideoSink

from ._media_item import MediaItem
from ._pump import Pump

if TYPE_CHECKING:  # pragma: no cover, no mutate
  pass


class MediaProbe:
  """
  Reads a file of media into a 'MediaItem'. A still image Qt reads as a
  'QImage'. A video Qt opens with a 'QMediaPlayer' showing into a
  'QVideoSink': the player says the length and whether there is sound,
  and the frame a second in is the small picture. With no signal to say
  when the file is loaded or the frame is shown, 'Pump' waits for both.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def createThumbnail(image: QImage) -> QImage:
    """Gives a picture shrunk to fit 'THUMBNAIL_SIZE'."""
    width, height = MediaProbe.THUMBNAIL_SIZE
    return image.scaled(width, height, Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation)

  @classmethod
  def _probeImage(cls, path: str) -> MediaItem:
    """Reads a still image."""
    image = QImage(path)
    if image.isNull():
      infoSpec = """Qt cannot read '%s' as an image."""
      raise OSError(infoSpec % path)
    item = MediaItem()
    item.setFile(path, 'image')
    item.setFacts(cls.STILL_LENGTH, (image.width(), image.height()), False)
    item.setImage(image)
    item.setThumbnail(cls.createThumbnail(image))
    return item

  @classmethod
  def _probeVideo(cls, path: str) -> MediaItem:
    """Reads a video, with a player showing into a sink."""
    Status = QMediaPlayer.MediaStatus
    player, sink = QMediaPlayer(), QVideoSink()
    player.setVideoSink(sink)
    player.setSource(QUrl.fromLocalFile(path))
    Pump.until(lambda: player.mediaStatus() in (
        Status.LoadedMedia, Status.BufferedMedia, Status.InvalidMedia),
               cls.WAIT_SECONDS)
    try:
      if player.mediaStatus() not in (Status.LoadedMedia,
                                      Status.BufferedMedia):
        infoSpec = """Qt cannot play '%s': %s"""
        raise OSError(infoSpec % (path, player.errorString() or 'no answer'))
      if not player.hasVideo():
        infoSpec = """'%s' has no picture, and a clip of sound alone is
        not one Cute Video makes yet."""
        raise ValueError(' '.join((infoSpec % path).split()))
      length = player.duration()
      player.setPosition(min(1000, length // 3))
      player.pause()
      Pump.until(lambda: sink.videoFrame().isValid(), cls.WAIT_SECONDS)
      image = sink.videoFrame().toImage()
      item = MediaItem()
      item.setFile(path, 'video')
      item.setFacts(length, (image.width(), image.height()),
                    player.hasAudio())
      if not image.isNull():
        item.setThumbnail(cls.createThumbnail(image))
      return item
    finally:
      player.stop()
      player.deleteLater()
      sink.deleteLater()

  @classmethod
  def probe(cls, path: str) -> MediaItem:
    """
    Reads a file of media: a still image by the end of its name, as
    '.png', any other file as a video.

    Raises
    ------

    OSError
      Qt cannot read or play the file.

    ValueError
      The file has sound and no picture.
    """
    if os.path.splitext(path)[1].lower() in cls.IMAGE_SUFFIXES:
      return cls._probeImage(path)
    return cls._probeVideo(path)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  IMAGE_SUFFIXES = ('.png', '.jpg', '.jpeg', '.bmp', '.gif', '.webp')
  #  How long a clip of a still image is at first.
  STILL_LENGTH = 5000
  THUMBNAIL_SIZE = (160, 90)
  #  How long to wait for Qt to load a file, or show a frame.
  WAIT_SECONDS = 10.0

  #  Fallback Variables

  #  Private Variables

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
