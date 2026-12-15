"""
QPlatformCursor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformCursor in
#  'qpa/qplatformcursor.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteFlags, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPoint, QSize
  from . import QCursor, QMouseEvent, QWindow
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QCursor = WAIT['QCursor']
  QMouseEvent = WAIT['QMouseEvent']
  QPoint = WAIT['QPoint']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QPlatformCursor(QObject):
  """
  The cute side of Qt's QPlatformCursor: the pointer of the mouse, as the
  platform of Qt (the part of it that talks to X11, Wayland, macOS or
  Windows) has it. 'QPlatformScreen.cursor()' gives the one of a screen.

  It is built on the cute 'QObject', as Qt's QPlatformCursor is built on
  Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one, and Qt hands them out.
  Python never removes the C++ QPlatformCursor: it is Qt's own.

  What exists
  -----------

  Every function Qt's QPlatformCursor offers a program, 10 in all:
  'pointerEvent', 'changeCursor', 'setOverrideCursor',
  'clearOverrideCursor', 'pos', 'setPos', 'size', 'capabilities',
  'setCapabilities' and 'setCapability', and the flags class 'Capability'.

  What to expect
  --------------

  - 'pos' and 'setPos' count in the pixels of the screen itself.
    'QCursor.pos()' and 'QCursor.setPos' are the same in the pixels a
    program counts in, and 'QWindow.setCursor' and
    'QGuiApplication.setOverrideCursor' set how the pointer looks: those
    are what a program uses day to day. Qt calls the functions here itself
    for them.
  - 'setPos' moves the real pointer of the mouse. Where a platform cannot,
    Qt writes a warning and tells the program alone of a move.
  - Qt tells when it has removed the C++ QPlatformCursor. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++. A program does not remove it:
    'deleteLater' raises 'RuntimeError'.
  - 'metaObject()' says 'QObject', or the name of the class the platform
    built on this one: Qt writes no meta object for QPlatformCursor itself.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  class Capability(CuteFlags, number='unsigned int'):
    """
    Qt's 'QPlatformCursor::Capability', with the one name Qt gives in it:
    'OverrideCursor', the platform takes a cursor for the whole program at
    once, as Windows does, in the place of one for each window. Qt names the
    type of its combinations 'QPlatformCursor::Capabilities'.
    """

    OverrideCursor = 0x1

  Capabilities = Capability

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def capabilities() -> Capabilities:
    """
    Calls Qt's 'QPlatformCursor::Capabilities
    QPlatformCursor::capabilities()': what the platform can do, the same for
    every screen.

    Returns
    -------

    Capabilities
      The flags standing for the number Qt gave back.
    """
    #  QPlatformCursor::Capabilities QPlatformCursor::capabilities()
    return QPlatformCursor.Capabilities(Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_cursor_capabilities',
    ))

  @staticmethod
  @overload(Capabilities)
  def setCapabilities(c: Capabilities) -> None:
    """
    Calls Qt's 'void QPlatformCursor::setCapabilities(Capabilities c)'. Qt's
    platform says here what it can do; Qt goes by it from then on.

    Parameters
    ----------

    c : Capabilities
      Passed on as its number.
    """
    #  void QPlatformCursor::setCapabilities(Capabilities c)
    Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_cursor_set_capabilities', c.value)

  @staticmethod
  @overload(Capability)
  def setCapability(c: Capability) -> None:
    """
    Calls Qt's 'void QPlatformCursor::setCapability(Capability c)': adds one
    to what the platform can do.

    Parameters
    ----------

    c : Capability
      Passed on as its number.
    """
    #  void QPlatformCursor::setCapability(Capability c)
    Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_cursor_set_capability', c.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformCursor'

  #  A program may use a QPlatformCursor and may not make one: Qt's
  #  platform plugin alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'its screen'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def pos(self) -> QPoint:
    """
    Calls Qt's 'QPoint QPlatformCursor::pos() const': where the pointer of
    the mouse is, in the pixels of the screen.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QPlatformCursor::pos() const
    address = self.uglySide.call('ritual_cute_platform_cursor_pos')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QPlatformCursor::size() const': how large the pointer
    of the mouse is drawn, in the pixels of the screen.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QPlatformCursor::size() const
    address = self.uglySide.call('ritual_cute_platform_cursor_size')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPoint)
  def setPos(self, pos: QPoint) -> None:
    """
    Calls Qt's 'void QPlatformCursor::setPos(const QPoint &pos)': moves the
    pointer of the mouse, on the real screen.

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own. It is in the pixels of the screen.
    """
    #  void QPlatformCursor::setPos(const QPoint &pos)
    self.uglySide.call(
        'ritual_cute_platform_cursor_set_pos', self._valueOf(pos))

  @overload(QCursor)
  def setOverrideCursor(self, cursor: QCursor) -> None:
    """
    Calls Qt's 'void QPlatformCursor::setOverrideCursor(const QCursor &)':
    how the pointer looks over every window of the program, where
    'capabilities()' has 'Capability.OverrideCursor'; nothing happens
    elsewhere.

    Parameters
    ----------

    cursor : QCursor
      Passed on as a value: Qt reads the C++ QCursor, which stays Python's
      own.
    """
    #  void QPlatformCursor::setOverrideCursor(const QCursor &)
    self.uglySide.call(
        'ritual_cute_platform_cursor_set_override_cursor',
        self._valueOf(cursor),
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

  @overload(QMouseEvent)
  def pointerEvent(self, event: QMouseEvent) -> None:
    """
    Calls Qt's 'void QPlatformCursor::pointerEvent(const QMouseEvent
    &event)', which Qt calls itself for every move of the mouse, so that a
    platform that draws the pointer by itself moves it.

    Parameters
    ----------

    event : QMouseEvent
      Passed on as a value: Qt reads the C++ QMouseEvent, which stays
      whose it was.
    """
    #  void QPlatformCursor::pointerEvent(const QMouseEvent &event)
    self.uglySide.call(
        'ritual_cute_platform_cursor_pointer_event', self._valueOf(event))

  @overload(QCursor, QWindow)
  @overload(NoneType, QWindow)
  def changeCursor(
      self,
      windowCursor: Optional[QCursor],
      window: QWindow,
  ) -> None:
    """
    Calls Qt's 'void QPlatformCursor::changeCursor(QCursor *windowCursor,
    QWindow *window)': how the pointer looks over a window, until Qt sets it
    anew, as 'QWindow.setCursor' makes it.

    Parameters
    ----------

    windowCursor : Optional[QCursor]
      Passed on as the address of the C++ object, which Qt reads and does
      not keep: it stays Python's own. None is for the plain arrow.

    window : QWindow
      Passed on as the address of the C++ object. None is refused: on macOS
      Qt reads the window without looking.
    """
    #  void QPlatformCursor::changeCursor(QCursor *windowCursor, QWindow
    #      *window)
    self.uglySide.call(
        'ritual_cute_platform_cursor_change_cursor',
        self._lentAddressOf(windowCursor), self._lentAddressOf(window),
    )

  def clearOverrideCursor(self) -> None:
    """
    Calls Qt's 'void QPlatformCursor::clearOverrideCursor()': ends what
    'setOverrideCursor' began.
    """
    #  void QPlatformCursor::clearOverrideCursor()
    self.uglySide.call('ritual_cute_platform_cursor_clear_override_cursor')
