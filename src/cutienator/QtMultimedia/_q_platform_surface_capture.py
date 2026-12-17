"""
QPlatformSurfaceCapture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformSurfaceCapture in
#  'QtMultimedia/private/qplatformsurfacecapture_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from . import QPlatformVideoSource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Union

  from ..QtGui import QScreen
  from . import QCapturableWindow
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QCapturableWindow = WAIT['QCapturableWindow']
  QScreen = WAIT['QScreen']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformSurfaceCapture(QPlatformVideoSource):
  """
  The cute side of Qt's QPlatformSurfaceCapture: what Qt has behind a
  QScreenCapture or a QWindowCapture, made by the plugin of Qt that records
  on the system. 'screenCapture()' and 'windowCapture()' of
  QPlatformMediaCaptureSession give it. What only this has is every picture
  as it comes, 'newVideoFrame', how the pictures are made, 'frameFormat', and
  pictures without the pointer of the mouse:

    session.setScreenCapture(capture)
    source = session.platformSession().screenCapture()
    source.setIgnoreCursor(True)
    source.newVideoFrame.connect(self.look)
    capture.start()

  It is built on the cute 'QPlatformVideoSource', as Qt's
  QPlatformSurfaceCapture is built on Qt's QPlatformVideoSource, and has
  everything that class has.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  'QPlatformMediaCaptureSession.screenCapture()' and 'windowCapture()'.

  What exists
  -----------

  The functions Qt's QPlatformSurfaceCapture offers a program, beside those
  of QPlatformVideoSource: 'source', 'setSource', 'error', 'frameRate',
  'setFrameRate', 'ignoreCursor', 'setIgnoreCursor', 'ignoreDropShadow',
  'setIgnoreDropShadow', the signal 'errorOccurred' and the enumerating class
  'Error'.

  What is left out, and why
  -------------------------

  - 'updateError': the plugin calls it to tell of an error. A program listens
    to 'errorOccurred'.
  - the signals 'sourceChanged' and 'frameRateChanged': they hand over a
    'QPointer<QScreen>' and a 'std::optional<qreal>', which no signal hands
    Python. 'QScreenCapture.screenChanged', 'QWindowCapture.windowChanged'
    and 'maximumFrameRateChanged' of both are sent with them.

  What to expect
  --------------

  - Qt removes it together with its QScreenCapture or QWindowCapture. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++. A program does not remove it:
    'deleteLater' raises 'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  #  The enum Qt writes inside QPlatformSurfaceCapture, a class in here as in
  #  C++.


  class Error(CuteNum):
    """
    The enum 'QPlatformSurfaceCapture::Error' of Qt, with the 5 names Qt
    gives in it.
    """

    NoError = Kee[int](0)
    InternalError = Kee[int](1)
    CapturingNotSupported = Kee[int](2)
    CaptureFailed = Kee[int](4)
    NotFound = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformSurfaceCapture'
  #  The signals Qt declares in QPlatformSurfaceCapture, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('errorOccurred',)

  #  A program may use a QPlatformSurfaceCapture and may not make one: a
  #  QScreenCapture or a QWindowCapture alone makes them. So calling the
  #  class raises 'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'its QScreenCapture or QWindowCapture'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def error(self) -> Error:
    """
    Calls Qt's 'QPlatformSurfaceCapture::Error
    QPlatformSurfaceCapture::error() const', as 'QScreenCapture.error' and
    'QWindowCapture.error' give it.
    """
    #  QPlatformSurfaceCapture::Error QPlatformSurfaceCapture::error() const
    return QPlatformSurfaceCapture.Error(self.uglySide.call(
        'ritual_cute_platform_surface_capture_error'))

  def ignoreCursor(self) -> bool:
    """
    Calls Qt's 'bool QPlatformSurfaceCapture::ignoreCursor() const': whether
    the pictures are without the pointer of the mouse. Qt's plugin for macOS
    alone heeds it; on the other systems it changes nothing.
    """
    #  bool QPlatformSurfaceCapture::ignoreCursor() const
    return self.uglySide.call(
        'ritual_cute_platform_surface_capture_ignore_cursor')

  def ignoreDropShadow(self) -> bool:
    """
    Calls Qt's 'bool QPlatformSurfaceCapture::ignoreDropShadow() const':
    whether the pictures of a window are without its shadow. Qt's plugin for
    macOS alone heeds it; on the other systems it changes nothing.
    """
    #  bool QPlatformSurfaceCapture::ignoreDropShadow() const
    return self.uglySide.call(
        'ritual_cute_platform_surface_capture_ignore_drop_shadow')

  def source(self) -> Union[QScreen, QCapturableWindow, None]:
    """
    Calls Qt's 'QPlatformSurfaceCapture::Source
    QPlatformSurfaceCapture::source() const': what is captured.

    Returns
    -------

    Union[QScreen, QCapturableWindow, None]
      Behind a QScreenCapture the cute object standing for the screen, or
      None where none is set: the first screen is captured then. Behind a
      QWindowCapture a new cute QCapturableWindow, which Python owns, not
      valid where none is set.
    """
    #  QPlatformSurfaceCapture::Source QPlatformSurfaceCapture::source()
    #      const
    if self._takesWindow():
      address = self.uglySide.call(
          'ritual_cute_platform_surface_capture_window')
      from . import QCapturableWindow
      return QCapturableWindow._cuteOwning(address)
    address = self.uglySide.call(
        'ritual_cute_platform_surface_capture_screen')
    from ..QtGui import QScreen
    return QScreen._cuteAt(address)

  def frameRate(self) -> Optional[float]:
    """
    Calls Qt's 'std::optional<qreal> QPlatformSurfaceCapture::frameRate()
    const': how many pictures a second it gives at most, as
    'QScreenCapture.maximumFrameRate' gives it.

    Returns
    -------

    Optional[float]
      None where none is set: the plugin then follows the screen.
    """
    #  std::optional<qreal> QPlatformSurfaceCapture::frameRate() const
    place = ctypes.c_double()
    found = self.uglySide.call(
        'ritual_cute_platform_surface_capture_frame_rate',
        ctypes.addressof(place),
    )
    return place.value if found else None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setIgnoreCursor(self, ignore: bool) -> None:
    """
    Calls Qt's 'void QPlatformSurfaceCapture::setIgnoreCursor(bool ignore)':
    whether the pictures are to be without the pointer of the mouse, from the
    next start on. Qt's plugin for macOS alone heeds it; on the other systems
    it changes nothing.

    Parameters
    ----------

    ignore : bool
      Passed on as it is.
    """
    #  void QPlatformSurfaceCapture::setIgnoreCursor(bool ignore)
    self.uglySide.call(
        'ritual_cute_platform_surface_capture_set_ignore_cursor',
        ignore,
    )

  @overload(bool)
  def setIgnoreDropShadow(self, ignore: bool) -> None:
    """
    Calls Qt's 'void QPlatformSurfaceCapture::setIgnoreDropShadow(bool
    ignore)': whether the pictures of a window are to be without its shadow,
    from the next start on. Qt's plugin for macOS alone heeds it; on the
    other systems it changes nothing.

    Parameters
    ----------

    ignore : bool
      Passed on as it is.
    """
    #  void QPlatformSurfaceCapture::setIgnoreDropShadow(bool ignore)
    self.uglySide.call(
        'ritual_cute_platform_surface_capture_set_ignore_drop_shadow',
        ignore,
    )

  @overload(QScreen)
  @overload(QCapturableWindow)
  @overload(NoneType)
  def setSource(
      self,
      source: Union[QScreen, QCapturableWindow, None],
  ) -> None:
    """
    Calls Qt's 'void
    QPlatformSurfaceCapture::setSource(QPlatformSurfaceCapture::Source
    source)', as 'QScreenCapture.setScreen' and 'QWindowCapture.setWindow'
    do: what is captured. One that gives pictures goes on with the new one at
    once.

    Parameters
    ----------

    source : Union[QScreen, QCapturableWindow, None]
      Behind a QScreenCapture a QScreen, whose address is passed on and which
      Qt watches, or None for the first screen. Behind a QWindowCapture a
      QCapturableWindow, passed on as a value.

    Raises
    ------

    TypeException
      For a window behind a QScreenCapture, and a screen or None behind a
      QWindowCapture: Qt takes it, and 'QScreenCapture.screen()' then ended
      the program.
    """
    #  void QPlatformSurfaceCapture::setSource(
    #      QPlatformSurfaceCapture::Source source)
    from . import QCapturableWindow
    if isinstance(source, QCapturableWindow):
      if not self._takesWindow():
        from ..QtGui import QScreen
        raise TypeException('source', source, QScreen, NoneType)
      self.uglySide.call(
          'ritual_cute_platform_surface_capture_set_window',
          self._valueOf(source),
      )
      return
    if self._takesWindow():
      raise TypeException('source', source, QCapturableWindow)
    self.uglySide.call(
        'ritual_cute_platform_surface_capture_set_screen',
        self._lentAddressOf(source),
    )

  @overload(float)
  @overload(NoneType)
  def setFrameRate(self, frameRate: Optional[float]) -> None:
    """
    Calls Qt's 'void QPlatformSurfaceCapture::setFrameRate(
    std::optional<qreal> frameRate)': how many pictures a second to give at
    most, from the next start on, as 'QScreenCapture.setMaximumFrameRate'
    does. A QWindowCapture is set by 'setMaximumFrameRate' as well.

    Parameters
    ----------

    frameRate : Optional[float]
      Passed on as it is. None leaves it to the plugin. With Qt's plugin for
      FFmpeg, 0 and less give one picture and no more.
    """
    #  void QPlatformSurfaceCapture::setFrameRate(std::optional<qreal>
    #      frameRate)
    place = None if frameRate is None else ctypes.c_double(frameRate)
    self.uglySide.call(
        'ritual_cute_platform_surface_capture_set_frame_rate',
        None if place is None else ctypes.addressof(place),
    )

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

  def _takesWindow(self) -> bool:
    """
    Tells whether this stands behind a QWindowCapture, and not behind a
    QScreenCapture. Qt never changes it.
    """
    return self.uglySide.call(
        'ritual_cute_platform_surface_capture_takes_window')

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

  @overload(Error, str)
  def errorOccurred(self, error: Error, errorString: str) -> None:
    """
    Calls Qt's 'void
    QPlatformSurfaceCapture::errorOccurred(QPlatformSurfaceCapture::Error
    error, QString errorString)': the signal sent as an error is told.

    Parameters
    ----------

    error : Error
      Passed on as its number.

    errorString : str
      Passed on as it is.
    """
    #  void QPlatformSurfaceCapture::errorOccurred(
    #      QPlatformSurfaceCapture::Error error, QString errorString)
    self.uglySide.call(
        'ritual_cute_platform_surface_capture_error_occurred',
        error.value, errorString,
    )
