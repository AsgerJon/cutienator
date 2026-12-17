"""
QPlatformVideoSource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformVideoSource in
#  'QtMultimedia/private/qplatformvideosource_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QVideoFrame, QVideoFrameFormat
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QVideoFrame = WAIT['QVideoFrame']


class QPlatformVideoSource(QObject):
  """
  The cute side of Qt's QPlatformVideoSource: something that gives pictures
  to a QMediaCaptureSession. It is the class QPlatformCamera,
  QPlatformSurfaceCapture and QPlatformVideoFrameInput are built on, and has
  what those three have in common, 'newVideoFrame' first of all:

    for source in session.platformSession().activeVideoSources():
      source.newVideoFrame.connect(self.look)

  It is built on the cute 'QObject', as Qt's QPlatformVideoSource is built on
  Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  'QPlatformMediaCaptureSession.activeVideoSources()', each as one of those
  three.

  What exists
  -----------

  9 names: 'setActive', 'isActive', 'frameFormat', 'ffmpegHWPixelFormat',
  'errorString', 'hasError' and the signals 'newVideoFrame', 'activeChanged'
  and 'errorChanged'.

  What is left out, and why
  -------------------------

  - 'setCaptureSession': Qt's own wiring, which tells the source whose it is.
    'QMediaCaptureSession.setCamera' and the others call it.

  What to expect
  --------------

  - Qt makes the pictures of a screen on a thread of its own. A function
    connected to 'newVideoFrame' runs on the thread of the program all the
    same, as Qt's loop comes to it, so it may touch a widget. With
    'Qt.ConnectionType.DirectConnection' it runs on Qt's.
  - Each frame is the program's own, and Qt shares the pixels.
  - Qt removes it together with the object it stands behind. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++. A program does not remove it:
    'deleteLater' raises 'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformVideoSource'
  #  The signals Qt declares in QPlatformVideoSource, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('newVideoFrame', 'activeChanged', 'errorChanged')

  #  A program may use a QPlatformVideoSource and may not make one: Qt's
  #  plugin for recording alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'the object it stands behind'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QPlatformVideoSource::isActive() const': whether it
    gives pictures now.
    """
    #  bool QPlatformVideoSource::isActive() const
    return self.uglySide.call('ritual_cute_platform_video_source_is_active')

  def frameFormat(self) -> QVideoFrameFormat:
    """
    Calls Qt's 'QVideoFrameFormat QPlatformVideoSource::frameFormat() const':
    the size and the format of the pictures it gives.

    Returns
    -------

    QVideoFrameFormat
      A new cute object around the copy Qt gave back. Python owns it. Not
      valid where no picture is expected. With Qt's plugin for FFmpeg, that
      of a screen waits for the first picture after a start.
    """
    #  QVideoFrameFormat QPlatformVideoSource::frameFormat() const
    address = self.uglySide.call(
        'ritual_cute_platform_video_source_frame_format')
    from . import QVideoFrameFormat
    return QVideoFrameFormat._cuteOwning(address)

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QPlatformVideoSource::errorString() const': the error
    in words, an empty text where there is none.
    """
    #  QString QPlatformVideoSource::errorString() const
    return self.uglySide.call(
        'ritual_cute_platform_video_source_error_string')

  def hasError(self) -> bool:
    """
    Calls Qt's 'bool QPlatformVideoSource::hasError() const': whether there
    is an error, so whether 'errorString' has a text.
    """
    #  bool QPlatformVideoSource::hasError() const
    return self.uglySide.call('ritual_cute_platform_video_source_has_error')

  def ffmpegHWPixelFormat(self) -> Optional[int]:
    """
    Calls Qt's 'std::optional<int>
    QPlatformVideoSource::ffmpegHWPixelFormat() const': where the pictures
    are in the memory of a graphics card, the number FFmpeg has for their
    format, one of its 'AVPixelFormat'.

    Returns
    -------

    Optional[int]
      None where Qt gave back none, as for pictures in plain memory.
    """
    #  std::optional<int> QPlatformVideoSource::ffmpegHWPixelFormat() const
    place = ctypes.c_int()
    found = self.uglySide.call(
        'ritual_cute_platform_video_source_ffmpeg_hw_pixel_format',
        ctypes.addressof(place),
    )
    return place.value if found else None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setActive(self, active: bool) -> None:
    """
    Calls Qt's 'void QPlatformVideoSource::setActive(bool active)': has it
    begin or end to give pictures, as 'start' and 'stop' of the QCamera, the
    QScreenCapture or the QWindowCapture do, which then says so too.

    Parameters
    ----------

    active : bool
      Passed on as it is. One that is active still as Python ends is stopped
      then.
    """
    #  void QPlatformVideoSource::setActive(bool active)
    self.uglySide.call(
        'ritual_cute_platform_video_source_set_active', active)
    if active:
      #  It goes on by itself, whether or not the program holds this.
      self.uglySide.keepCuteSide()
      from ._running_captures import RunningCaptures
      RunningCaptures.note(
          self, lambda one: QPlatformVideoSource.setActive(one, False))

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

  @overload(QVideoFrame)
  def newVideoFrame(self, frame: QVideoFrame) -> None:
    """
    Calls Qt's 'void QPlatformVideoSource::newVideoFrame(const QVideoFrame
    &frame)': the signal sent with each picture, as it comes; see above.

    Parameters
    ----------

    frame : QVideoFrame
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  void QPlatformVideoSource::newVideoFrame(const QVideoFrame &frame)
    self.uglySide.call(
        'ritual_cute_platform_video_source_new_video_frame',
        self._valueOf(frame),
    )

  @overload(bool)
  def activeChanged(self, active: bool) -> None:
    """
    Calls Qt's 'void QPlatformVideoSource::activeChanged(bool active)': the
    signal sent as it begins or ends to give pictures.

    Parameters
    ----------

    active : bool
      Passed on as it is.
    """
    #  void QPlatformVideoSource::activeChanged(bool active)
    self.uglySide.call(
        'ritual_cute_platform_video_source_active_changed',
        active,
    )

  def errorChanged(self) -> None:
    """
    Calls Qt's 'void QPlatformVideoSource::errorChanged()': the signal sent
    as the error is another one, or is over.
    """
    #  void QPlatformVideoSource::errorChanged()
    self.uglySide.call('ritual_cute_platform_video_source_error_changed')
