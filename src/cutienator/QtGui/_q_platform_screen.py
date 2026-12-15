"""
QPlatformScreen binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformScreen in
#  'qpa/qplatformscreen.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

import ctypes
import weakref
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple

  from ..QtCore import QPoint, QRect, QSize, QSizeF
  from . import QColorSpace, QImage, QPixmap, QPlatformCursor, QScreen
  from . import QTransform, QWindow
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QWindow = WAIT['QWindow']


class QPlatformScreen(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformScreen: what the platform of Qt (the part
  of it that talks to X11, Wayland, macOS or Windows) has behind a QScreen:

    screen = QGuiApplication.primaryScreen().handle()
    for mode in screen.modes():
      print(mode.size.width(), mode.size.height(), mode.refreshRate)

  An eldritch class: a program cannot make one, and Qt hands them out, by
  its public 'QScreen.handle()', by 'QPlatformSurface.screen()' and by the
  functions here. Python never removes the C++ QPlatformScreen: it is Qt's
  own, and goes with its screen.

  What exists
  -----------

  Every function Qt's QPlatformScreen offers a program, 35 in all:
  'isPlaceholder', 'grabWindow', 'geometry', 'availableGeometry', 'depth',
  'format', 'colorSpace', 'physicalSize', 'logicalDpi', 'logicalBaseDpi',
  'devicePixelRatio', 'refreshRate', 'nativeOrientation', 'orientation',
  'topLevelAt', 'windows', 'virtualSiblings', 'screenForPosition',
  'screen', 'platformScreenForWindow', 'name', 'manufacturer', 'model',
  'serialNumber', 'cursor', 'subpixelAntialiasingTypeHint', 'powerState',
  'setPowerState', 'modes', 'currentMode', 'preferredMode',
  'angleBetween', 'transformBetween', 'mapBetween' and 'overrideDpi'. The
  enumerating classes 'SubpixelAntialiasingType' and 'PowerState', and the
  struct Qt writes inside QPlatformScreen, 'Mode', a class in here with
  Qt's data members as attributes.

  What to expect
  --------------

  - Geometry here is in the pixels of the screen itself, while QScreen
    counts in pixels that do not depend on the device: they differ by
    'devicePixelRatio' and by the scale Qt draws with.
  - A platform that knows no better gives what Qt's own class gives: a
    color space of sRGB, a refresh rate of 60, one mode, no text for
    'manufacturer', and so on.
  - 'setPowerState' turns a real screen off where the platform of Qt does
    that, which is so with Qt's platform 'eglfs' on Linux. Every other
    platform of Qt does nothing.
  - Qt removes a QPlatformScreen with its QScreen, as when a screen is
    unplugged, and says nothing of it. The cute object holds its QScreen,
    which tells: every call on the cute object, and every use of it as an
    argument, then raises 'RuntimeError', and nothing reaches C++. One with
    no QScreen, as Wayland has where there is no screen, is not watched.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++. None is refused wherever Qt reads an object without
    looking.
  """

  #  The enumerating classes Qt writes inside QPlatformScreen, each a class
  #  in here as in C++.

  class SubpixelAntialiasingType(CuteNum):
    """
    Qt's 'QPlatformScreen::SubpixelAntialiasingType', with the 5 names Qt
    gives in it: how the red, green and blue of one pixel lie on a screen,
    side by side or (with a 'V') one above the other.
    """

    Subpixel_None = Kee[int](0)
    Subpixel_RGB = Kee[int](1)
    Subpixel_BGR = Kee[int](2)
    Subpixel_VRGB = Kee[int](3)
    Subpixel_VBGR = Kee[int](4)

  class PowerState(CuteNum):
    """
    Qt's 'QPlatformScreen::PowerState', with the 4 names Qt gives in it:
    whether a screen is on, and how far off it is.
    """

    PowerStateOn = Kee[int](0)
    PowerStateStandby = Kee[int](1)
    PowerStateSuspend = Kee[int](2)
    PowerStateOff = Kee[int](3)

  #  The struct Qt writes inside QPlatformScreen, a class in here as in C++.

  class Mode(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPlatformScreen::Mode: a size and a refresh rate
    a screen can be set to. 'QPlatformScreen.modes()' gives those a screen
    has.

    A struct of C++ with data members alone, which a program makes,
    'QPlatformScreen.Mode()', and whose attributes it then sets. C++ hands
    one around as a copy, so every C++ object behind a cute one is Python's
    own: it is removed, by the ritual named in '__delete_ritual__', when the
    cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 2 in all, named here
    with what each holds in one just made: 'size' (a QSize that is not
    valid, -1 by -1) and 'refreshRate' (0.0); see the section 'NAMESPACE'.
    It can be made from Python, in 2 ways; see '__init__'.

    What to expect
    --------------

    - 'size' is in the pixels of the screen itself. It is read in place:
      what it gives stands for the member, and a change made through it
      changes this object.
    - 'refreshRate' is in pictures a second.
    - Anything but what the member holds is refused with 'TypeException',
      and never reaches C++.
    - Qt writes no '==' for the struct: two cute objects are equal where
      they are one object, as Python has it.
    - What a screen gives is a copy: changing it changes nothing in the
      screen, and Qt has no function that sets a screen to a mode.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPlatformScreen::Mode'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_platform_screen_mode_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPlatformScreen::Mode, each read and written
    #  by rituals of its own.
    size = Field()
    refreshRate = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.GET
    def _getSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize QPlatformScreen::Mode::size' in place:
      what it gives stands for the member itself, and a change made through
      it changes this object. It keeps this object alive while it is held.
      """
      #  reads the data member QSize QPlatformScreen::Mode::size
      address = self.uglySide.call('ritual_cute_platform_screen_mode_size')
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @refreshRate.GET
    def _getRefreshRate(self) -> float:
      """
      Reads Qt's data member 'qreal QPlatformScreen::Mode::refreshRate'.
      """
      #  reads the data member qreal QPlatformScreen::Mode::refreshRate
      return self.uglySide.call(
          'ritual_cute_platform_screen_mode_refresh_rate')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.SET
    def _setSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize QPlatformScreen::Mode::size'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('size', value, QSize)
      #  writes the data member QSize QPlatformScreen::Mode::size
      self.uglySide.call(
          'ritual_cute_platform_screen_mode_set_size', self._valueOf(value),
      )

    @refreshRate.SET
    def _setRefreshRate(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QPlatformScreen::Mode::refreshRate'.
      Anything but a number is refused with 'TypeException'.
      """
      if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeException('refreshRate', value, float, int)
      #  writes the data member qreal QPlatformScreen::Mode::refreshRate
      self.uglySide.call(
          'ritual_cute_platform_screen_mode_set_refresh_rate', float(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Mode:
      """
      Gives a new Mode made by C++'s copy constructor: a C++ object of its
      own, which Python owns, holding what this one holds.
      """
      return QPlatformScreen.Mode(self)

    def __deepcopy__(self, memo: dict) -> Mode:
      """As '__copy__': C++ copies a Mode whole."""
      return QPlatformScreen.Mode(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QPlatformScreen::Mode::Mode()', which
      is called at the first use: every data member as the docstring of the
      class says it.
      """
      #  QPlatformScreen::Mode::Mode()
      self._noteCreation(
          QPlatformScreen.Mode, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_platform_screen_mode_new',
          ))

    @overload(THIS)
    def __init__(self, other: Mode) -> None:
      """
      Calls Qt's 'QPlatformScreen::Mode::Mode(const QPlatformScreen::Mode
      &other)' at once, as C++ does: Qt reads what it is handed as it is
      now.

      Parameters
      ----------

      other : Mode
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QPlatformScreen::Mode::Mode(const QPlatformScreen::Mode &other)
      self._noteCreation(
          QPlatformScreen.Mode, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_platform_screen_mode_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QPlatformScreen::Mode>': the list of
  #  QPlatformScreen::Mode, which 'QList[Mode]' gives. It is made here, so
  #  that there is one as soon as there can be a QPlatformScreen::Mode.
  QList.createSpecialization(
      Mode, 'value',
      make='ritual_cute_platform_screen_mode_list_make',
      add='ritual_cute_platform_screen_mode_list_add',
      size='ritual_cute_platform_screen_mode_list_size',
      at='ritual_cute_platform_screen_mode_list_at',
      drop='ritual_cute_platform_screen_mode_list_drop',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QWindow)
  def platformScreenForWindow(window: QWindow) -> Optional[QPlatformScreen]:
    """
    Calls Qt's 'QPlatformScreen *QPlatformScreen::platformScreenForWindow(
    const QWindow *window)'.

    Parameters
    ----------

    window : QWindow
      Passed on as the address of the C++ object. None is refused: Qt reads
      the window without looking.

    Returns
    -------

    Optional[QPlatformScreen]
      The cute object standing for what Qt gave back. None where the window
      has no screen, as while one is being unplugged.
    """
    #  QPlatformScreen *QPlatformScreen::platformScreenForWindow(const
    #      QWindow *window)
    return QPlatformScreen._cuteAt(Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_screen_platform_screen_for_window',
        CuteMixin._lentAddressOf(window),
    ))

  @staticmethod
  @overload(Qt.ScreenOrientation, Qt.ScreenOrientation)
  def angleBetween(a: Qt.ScreenOrientation, b: Qt.ScreenOrientation) -> int:
    """
    Calls Qt's 'int QPlatformScreen::angleBetween(Qt::ScreenOrientation a,
    Qt::ScreenOrientation b)': by how many degrees a picture turns from one
    orientation to the other, 0, 90, 180 or 270.

    For 'Qt.ScreenOrientation.PrimaryOrientation', which only a screen can
    say the meaning of, Qt writes a warning and gives 0: that is for
    'QScreen.angleBetween'.

    Parameters
    ----------

    a : Qt.ScreenOrientation
      Passed on as its number.

    b : Qt.ScreenOrientation
      Passed on as its number.
    """
    #  int QPlatformScreen::angleBetween(Qt::ScreenOrientation a,
    #      Qt::ScreenOrientation b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_screen_angle_between',
        a.value, b.value,
    )

  @staticmethod
  @overload(Qt.ScreenOrientation, Qt.ScreenOrientation, QRect)
  def transformBetween(
      a: Qt.ScreenOrientation,
      b: Qt.ScreenOrientation,
      target: QRect,
  ) -> QTransform:
    """
    Calls Qt's 'QTransform QPlatformScreen::transformBetween(
    Qt::ScreenOrientation a, Qt::ScreenOrientation b, const QRect &target)'.

    For 'Qt.ScreenOrientation.PrimaryOrientation' Qt writes a warning and
    gives a transform that changes nothing.

    Parameters
    ----------

    a : Qt.ScreenOrientation
      Passed on as its number.

    b : Qt.ScreenOrientation
      Passed on as its number.

    target : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's
      own.

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QPlatformScreen::transformBetween(Qt::ScreenOrientation a,
    #      Qt::ScreenOrientation b, const QRect &target)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_screen_transform_between',
        a.value, b.value, CuteMixin._valueOf(target),
    )
    from . import QTransform
    return QTransform._cuteOwning(address)

  @staticmethod
  @overload(Qt.ScreenOrientation, Qt.ScreenOrientation, QRect)
  def mapBetween(
      a: Qt.ScreenOrientation,
      b: Qt.ScreenOrientation,
      rect: QRect,
  ) -> QRect:
    """
    Calls Qt's 'QRect QPlatformScreen::mapBetween(Qt::ScreenOrientation a,
    Qt::ScreenOrientation b, const QRect &rect)'.

    For 'Qt.ScreenOrientation.PrimaryOrientation' Qt writes a warning and
    gives 'rect' as it is.

    Parameters
    ----------

    a : Qt.ScreenOrientation
      Passed on as its number.

    b : Qt.ScreenOrientation
      Passed on as its number.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's
      own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QPlatformScreen::mapBetween(Qt::ScreenOrientation a,
    #      Qt::ScreenOrientation b, const QRect &rect)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_screen_map_between',
        a.value, b.value, CuteMixin._valueOf(rect),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @staticmethod
  @overload(tuple)
  def overrideDpi(dpi: Tuple[float, float]) -> Tuple[float, float]:
    """
    Calls Qt's 'QDpi QPlatformScreen::overrideDpi(const QDpi &in)': the
    dots per inch Qt goes by in the place of those of a screen, the number
    in the environment variable 'QT_FONT_DPI', twice, where it holds one
    above 0, else 'dpi' as it is. Qt reads the variable the first time it
    needs it, once in a program.

    Parameters
    ----------

    dpi : Tuple[float, float]
      The dots per inch from side to side and from top to bottom, as
      'logicalDpi' gives them; Qt's 'QDpi' is a pair of two numbers.

    Returns
    -------

    Tuple[float, float]
      The two numbers Qt gave back.

    Raises
    ------

    TypeException
      'dpi' holds something that is no number.

    ValueError
      'dpi' holds more or fewer than two numbers.
    """
    if len(dpi) != 2:
      infoSpec = """'QPlatformScreen.overrideDpi' takes two numbers, from
      side to side and from top to bottom, but was handed %d."""
      raise ValueError(' '.join((infoSpec % len(dpi)).split()))
    for one in dpi:
      if isinstance(one, bool) or not isinstance(one, (int, float)):
        raise TypeException('dpi', one, float, int)
    #  QDpi QPlatformScreen::overrideDpi(const QDpi &in)
    out = (ctypes.c_double * 2)()
    Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_screen_override_dpi',
        float(dpi[0]), float(dpi[1]), ctypes.addressof(out),
    )
    return out[0], out[1]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformScreen'

  #  A program may use a QPlatformScreen and may not make one: Qt's
  #  platform plugin alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isPlaceholder(self) -> bool:
    """
    Calls Qt's 'bool QPlatformScreen::isPlaceholder() const': whether this
    is no screen at all but what Qt puts in the place of one while there is
    none, as when the last screen is unplugged.
    """
    #  bool QPlatformScreen::isPlaceholder() const
    return self.uglySide.call('ritual_cute_platform_screen_is_placeholder')

  def geometry(self) -> QRect:
    """
    Calls Qt's 'QRect QPlatformScreen::geometry() const': where the screen
    is and how large, in its own pixels.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QPlatformScreen::geometry() const
    address = self.uglySide.call('ritual_cute_platform_screen_geometry')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def availableGeometry(self) -> QRect:
    """
    Calls Qt's 'QRect QPlatformScreen::availableGeometry() const': what of
    the screen is left for windows beside task bars and the like, in its
    own pixels.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QPlatformScreen::availableGeometry() const
    address = self.uglySide.call(
        'ritual_cute_platform_screen_available_geometry')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def depth(self) -> int:
    """
    Calls Qt's 'int QPlatformScreen::depth() const': the bits one pixel of
    the screen takes.
    """
    #  int QPlatformScreen::depth() const
    return self.uglySide.call('ritual_cute_platform_screen_depth')

  def format(self) -> QImage.Format:
    """
    Calls Qt's 'QImage::Format QPlatformScreen::format() const': the format
    of a QImage that is as the pixels of the screen are.

    Returns
    -------

    QImage.Format
      The member standing for the number Qt gave back.
    """
    #  QImage::Format QPlatformScreen::format() const
    number = self.uglySide.call('ritual_cute_platform_screen_format')
    from . import QImage
    return QImage.Format(number)

  def colorSpace(self) -> QColorSpace:
    """
    Calls Qt's 'QColorSpace QPlatformScreen::colorSpace() const': the colors
    the screen shows.

    Returns
    -------

    QColorSpace
      A new cute QColorSpace around the copy Qt gave back. Python owns it.
    """
    #  QColorSpace QPlatformScreen::colorSpace() const
    address = self.uglySide.call('ritual_cute_platform_screen_color_space')
    from . import QColorSpace
    return QColorSpace._cuteOwning(address)

  def physicalSize(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QPlatformScreen::physicalSize() const': how large
    the screen is, in millimeters.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QPlatformScreen::physicalSize() const
    address = self.uglySide.call(
        'ritual_cute_platform_screen_physical_size')
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def logicalDpi(self) -> Tuple[float, float]:
    """
    Calls Qt's 'QDpi QPlatformScreen::logicalDpi() const': the dots per
    inch Qt lays out text and windows by on this screen.

    Returns
    -------

    Tuple[float, float]
      The dots per inch from side to side and from top to bottom.
    """
    #  QDpi QPlatformScreen::logicalDpi() const
    out = (ctypes.c_double * 2)()
    self.uglySide.call(
        'ritual_cute_platform_screen_logical_dpi', ctypes.addressof(out))
    return out[0], out[1]

  def logicalBaseDpi(self) -> Tuple[float, float]:
    """
    Calls Qt's 'QDpi QPlatformScreen::logicalBaseDpi() const': what
    'logicalDpi' is on this platform on a screen that is not scaled. Qt
    scales by the one divided by the other.

    Returns
    -------

    Tuple[float, float]
      The dots per inch from side to side and from top to bottom.
    """
    #  QDpi QPlatformScreen::logicalBaseDpi() const
    out = (ctypes.c_double * 2)()
    self.uglySide.call(
        'ritual_cute_platform_screen_logical_base_dpi',
        ctypes.addressof(out),
    )
    return out[0], out[1]

  def devicePixelRatio(self) -> float:
    """
    Calls Qt's 'qreal QPlatformScreen::devicePixelRatio() const': how many
    pixels of the screen one pixel of the platform's windows takes.
    """
    #  qreal QPlatformScreen::devicePixelRatio() const
    return self.uglySide.call(
        'ritual_cute_platform_screen_device_pixel_ratio')

  def refreshRate(self) -> float:
    """
    Calls Qt's 'qreal QPlatformScreen::refreshRate() const': how many
    pictures the screen shows in a second.
    """
    #  qreal QPlatformScreen::refreshRate() const
    return self.uglySide.call('ritual_cute_platform_screen_refresh_rate')

  def nativeOrientation(self) -> Qt.ScreenOrientation:
    """
    Calls Qt's 'Qt::ScreenOrientation QPlatformScreen::nativeOrientation()
    const': the orientation the screen was built for.

    Returns
    -------

    Qt.ScreenOrientation
      The member standing for the number Qt gave back.
    """
    #  Qt::ScreenOrientation QPlatformScreen::nativeOrientation() const
    return Qt.ScreenOrientation(self.uglySide.call(
        'ritual_cute_platform_screen_native_orientation',
    ))

  def orientation(self) -> Qt.ScreenOrientation:
    """
    Calls Qt's 'Qt::ScreenOrientation QPlatformScreen::orientation()
    const': the orientation the screen is in now.

    Returns
    -------

    Qt.ScreenOrientation
      The member standing for the number Qt gave back.
    """
    #  Qt::ScreenOrientation QPlatformScreen::orientation() const
    return Qt.ScreenOrientation(self.uglySide.call(
        'ritual_cute_platform_screen_orientation',
    ))

  def windows(self) -> QList[QWindow]:
    """
    Calls Qt's 'QWindowList QPlatformScreen::windows() const': every window
    of the program on this screen.

    Returns
    -------

    QList[QWindow]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QWindowList QPlatformScreen::windows() const
    address = self.uglySide.call('ritual_cute_platform_screen_windows')
    from . import QWindow
    return QList[QWindow]._cuteOwning(address)

  def virtualSiblings(self) -> QList[QPlatformScreen]:
    """
    Calls Qt's 'QList<QPlatformScreen *> QPlatformScreen::virtualSiblings()
    const': the screens that make one desktop together with this one, this
    one among them.

    Returns
    -------

    QList[QPlatformScreen]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPlatformScreen *> QPlatformScreen::virtualSiblings() const
    address = self.uglySide.call(
        'ritual_cute_platform_screen_virtual_siblings')
    return QList[QPlatformScreen]._cuteOwning(address)

  def screen(self) -> Optional[QScreen]:
    """
    Calls Qt's 'QScreen *QPlatformScreen::screen() const'.

    Returns
    -------

    Optional[QScreen]
      The cute QScreen standing for the screen this is behind, or None.
    """
    #  QScreen *QPlatformScreen::screen() const
    address = self.uglySide.call('ritual_cute_platform_screen_screen')
    from . import QScreen
    return QScreen._cuteAt(address)

  def name(self) -> str:
    """Calls Qt's 'QString QPlatformScreen::name() const'."""
    #  QString QPlatformScreen::name() const
    return self.uglySide.call('ritual_cute_platform_screen_name')

  def manufacturer(self) -> str:
    """Calls Qt's 'QString QPlatformScreen::manufacturer() const'."""
    #  QString QPlatformScreen::manufacturer() const
    return self.uglySide.call('ritual_cute_platform_screen_manufacturer')

  def model(self) -> str:
    """Calls Qt's 'QString QPlatformScreen::model() const'."""
    #  QString QPlatformScreen::model() const
    return self.uglySide.call('ritual_cute_platform_screen_model')

  def serialNumber(self) -> str:
    """Calls Qt's 'QString QPlatformScreen::serialNumber() const'."""
    #  QString QPlatformScreen::serialNumber() const
    return self.uglySide.call('ritual_cute_platform_screen_serial_number')

  def cursor(self) -> Optional[QPlatformCursor]:
    """
    Calls Qt's 'QPlatformCursor *QPlatformScreen::cursor() const'.

    Returns
    -------

    Optional[QPlatformCursor]
      The cute object standing for what the platform has behind the pointer
      of the mouse, or None where the platform has nothing there.
    """
    #  QPlatformCursor *QPlatformScreen::cursor() const
    address = self.uglySide.call('ritual_cute_platform_screen_cursor')
    from . import QPlatformCursor
    found = QPlatformCursor._cuteAt(address)
    if found is None or isinstance(found, QPlatformCursor):
      return found
    #  Qt handed it over before as no more than a QObject, which is all its
    #  meta object says of it.
    return QPlatformCursor._cuteAnew(address)

  def subpixelAntialiasingTypeHint(self) -> SubpixelAntialiasingType:
    """
    Calls Qt's 'QPlatformScreen::SubpixelAntialiasingType
    QPlatformScreen::subpixelAntialiasingTypeHint() const': how the red,
    green and blue of a pixel lie, as far as the platform knows.

    Returns
    -------

    SubpixelAntialiasingType
      The member standing for the number Qt gave back.
    """
    #  QPlatformScreen::SubpixelAntialiasingType
    #      QPlatformScreen::subpixelAntialiasingTypeHint() const
    return QPlatformScreen.SubpixelAntialiasingType(self.uglySide.call(
        'ritual_cute_platform_screen_subpixel_antialiasing_type_hint',
    ))

  def powerState(self) -> PowerState:
    """
    Calls Qt's 'QPlatformScreen::PowerState QPlatformScreen::powerState()
    const'.

    Returns
    -------

    PowerState
      The member standing for the number Qt gave back.
    """
    #  QPlatformScreen::PowerState QPlatformScreen::powerState() const
    return QPlatformScreen.PowerState(self.uglySide.call(
        'ritual_cute_platform_screen_power_state',
    ))

  def modes(self) -> QList[Mode]:
    """
    Calls Qt's 'QList<QPlatformScreen::Mode> QPlatformScreen::modes()
    const': the sizes and refresh rates the screen can be set to.

    Returns
    -------

    QList[Mode]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPlatformScreen::Mode> QPlatformScreen::modes() const
    address = self.uglySide.call('ritual_cute_platform_screen_modes')
    return QList[QPlatformScreen.Mode]._cuteOwning(address)

  def currentMode(self) -> int:
    """
    Calls Qt's 'int QPlatformScreen::currentMode() const': the place in
    'modes()' of the mode the screen is in.
    """
    #  int QPlatformScreen::currentMode() const
    return self.uglySide.call('ritual_cute_platform_screen_current_mode')

  def preferredMode(self) -> int:
    """
    Calls Qt's 'int QPlatformScreen::preferredMode() const': the place in
    'modes()' of the mode the screen is best in.
    """
    #  int QPlatformScreen::preferredMode() const
    return self.uglySide.call('ritual_cute_platform_screen_preferred_mode')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(PowerState)
  def setPowerState(self, state: PowerState) -> None:
    """
    Calls Qt's 'void QPlatformScreen::setPowerState(PowerState state)'. With
    Qt's platform 'eglfs' on Linux this turns the real screen off, until it
    is called again with 'PowerState.PowerStateOn'; every other platform of
    Qt does nothing.

    Parameters
    ----------

    state : PowerState
      Passed on as its number.
    """
    #  void QPlatformScreen::setPowerState(PowerState state)
    self.uglySide.call(
        'ritual_cute_platform_screen_set_power_state', state.value)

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

  @classmethod
  def _cuteAt(cls, address: Optional[int]) -> Optional[QPlatformScreen]:
    """
    Gives the cute object standing for the C++ object at an address that a
    ritual gave back, as 'CuteMixin._cuteAt'. It is found by its QScreen,
    which notes the one made for it, and never by its address alone: Qt says
    nothing when it removes one, and may have another object at the same
    address soon after.

    Parameters
    ----------

    address : Optional[int]
      What the ritual gave back: an address, or None.

    Returns
    -------

    Optional[QPlatformScreen]
      The cute object, which holds its QScreen, or None.
    """
    if address is None:
      return None
    from . import QScreen
    #  QScreen *QPlatformScreen::screen() const
    screen = QScreen._cuteAt(Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_screen_screen', address))
    if screen is None:
      return super()._cuteAt(address)
    noted = screen.__platform_side__
    cuteSide = None if noted is None else noted()
    if cuteSide is None:
      cuteSide = cls._cuteInside(address, screen)
      screen.__platform_side__ = weakref.ref(cuteSide)
    return cuteSide

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'CuteMixin._getUglySide', which every call and every
    use as an argument asks for, once the QScreen has said that it is still
    there: Qt removes the two together, and reading this one then ends the
    program.

    Raises
    ------

    RuntimeError
      Qt has removed the C++ object, as the screen was unplugged.
    """
    screen = self.__held_inside__
    if screen is not None and screen.__ugly_side__.isGone():
      infoSpec = """Qt has removed the QPlatformScreen this stood for: its
      screen was unplugged or turned off. 'QGuiApplication.screens()' gives
      those there are now, and 'handle()' of one what is behind it."""
      raise RuntimeError(' '.join(infoSpec.split()))
    return super()._getUglySide(**kwargs)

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

  @overload(int, int, int, int, int)
  def grabWindow(
      self,
      window: int,
      x: int,
      y: int,
      width: int,
      height: int,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QPlatformScreen::grabWindow(WId window, int x, int
    y, int width, int height) const': a picture of a part of a window, or of
    the screen, in the pixels of the screen. 'QScreen.grabWindow' is the
    same in the pixels a program counts in.

    Parameters
    ----------

    window : int
      The number the platform knows the window by, as 'QWindow.winId()'
      gives it, or 0 for the screen. Passed on as it is.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is; -1 is for the rest of the window or screen.

    height : int
      Passed on as it is; -1 is for the rest of the window or screen.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it. It
      is empty where the platform gives no picture, as Wayland does not.
    """
    #  QPixmap QPlatformScreen::grabWindow(WId window, int x, int y, int
    #      width, int height) const
    address = self.uglySide.call(
        'ritual_cute_platform_screen_grab_window',
        window, x, y, width, height,
    )
    from . import QPixmap
    return QPixmap._cuteOwning(address)

  @overload(QPoint)
  def topLevelAt(self, point: QPoint) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QPlatformScreen::topLevelAt(const QPoint &point)
    const': the window of the program at a place, in the pixels of the
    screen.

    Parameters
    ----------

    point : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    Optional[QWindow]
      The cute QWindow standing for the window Qt gave, or None where no
      window of the program is there.
    """
    #  QWindow *QPlatformScreen::topLevelAt(const QPoint &point) const
    address = self.uglySide.call(
        'ritual_cute_platform_screen_top_level_at', self._valueOf(point))
    from . import QWindow
    return QWindow._cuteAt(address)

  @overload(QPoint)
  def screenForPosition(self, point: QPoint) -> QPlatformScreen:
    """
    Calls Qt's 'const QPlatformScreen *QPlatformScreen::screenForPosition(
    const QPoint &point) const'.

    Parameters
    ----------

    point : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own. It is in the pixels of the screens.

    Returns
    -------

    QPlatformScreen
      The one of 'virtualSiblings()' that 'point' is on, or this one where
      it is on none.
    """
    #  const QPlatformScreen *QPlatformScreen::screenForPosition(const
    #      QPoint &point) const
    return QPlatformScreen._cuteAt(self.uglySide.call(
        'ritual_cute_platform_screen_screen_for_position',
        self._valueOf(point),
    ))


#  Qt's 'QList<QPlatformScreen *>': the list of QPlatformScreen, which
#  'QList[QPlatformScreen]' gives. It is made here, so that there is one as
#  soon as there can be a QPlatformScreen.
QList.createSpecialization(
    QPlatformScreen, 'address',
    make='ritual_cute_platform_screen_list_make',
    add='ritual_cute_platform_screen_list_add',
    size='ritual_cute_platform_screen_list_size',
    at='ritual_cute_platform_screen_list_at',
    drop='ritual_cute_platform_screen_list_drop',
)
