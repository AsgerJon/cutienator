"""
QOffscreenSurfacePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qoffscreensurface_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QOffscreenSurfacePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QSurface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QOffscreenSurface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOffscreenSurface = WAIT['QOffscreenSurface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOffscreenSurfacePrivate(QObjectPrivate):
  """
  The cute side of Qt's QOffscreenSurfacePrivate: a plain Python object
  standing in front of one C++ QOffscreenSurfacePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QOffscreenSurfacePrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOffscreenSurfacePrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'get'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QOffscreenSurfacePrivate that Python can read are attributes, 6 in all:
  'surfaceType', 'platformOffscreenSurface', 'offscreenWindow',
  'requestedFormat', 'screen', 'size'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOffscreenSurface *QOffscreenSurfacePrivate::q_func() const':
    takes in Python what 'QOffscreenSurface
    *QOffscreenSurfacePrivate::q_func()' takes.
  - Qt's 'QOffscreenSurfacePrivate::~QOffscreenSurfacePrivate()': the
    destructor: Python never removes a C++ QOffscreenSurfacePrivate.

  What to expect
  --------------

  - The C++ QOffscreenSurfacePrivate is created at the first use, not by
    'QOffscreenSurfacePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOffscreenSurfacePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QOffscreenSurface)
  @overload(NoneType)
  def get(
      surface: Optional[QOffscreenSurface],
  ) -> Optional[QOffscreenSurfacePrivate]:
    """
    Calls Qt's 'QOffscreenSurfacePrivate
    *QOffscreenSurfacePrivate::get(QOffscreenSurface *surface)'.

    Qt's own words: https://doc.qt.io/qt-6/qoffscreensurfaceprivate.html#get

    Parameters
    ----------

    surface : Optional[QOffscreenSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QOffscreenSurfacePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOffscreenSurfacePrivate
    #      *QOffscreenSurfacePrivate::get(QOffscreenSurface *surface)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN24QOffscreenSurfacePrivate3getEP17QOffscreenSurface',
        CuteMixin._addressOf(surface),
    )
    return QOffscreenSurfacePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOffscreenSurfacePrivate'

  #  A C++ QOffscreenSurfacePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOffscreenSurfacePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOffscreenSurfacePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  surfaceType = Field()
  platformOffscreenSurface = Field()
  offscreenWindow = Field()
  requestedFormat = Field()
  screen = Field()
  size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @surfaceType.GET
  def _getSurfaceType(self) -> QSurface.SurfaceType:
    """
    Reads Qt's data member 'QSurface::SurfaceType
    QOffscreenSurfacePrivate::surfaceType'.
    """
    #  reads the data member QSurface::SurfaceType
    #      QOffscreenSurfacePrivate::surfaceType
    return QSurface.SurfaceType(self.uglySide.call(
        'ritual_get_24QOffscreenSurfacePrivate11surfaceType',
    ))

  @platformOffscreenSurface.GET
  def _getPlatformOffscreenSurface(
      self,
  ) -> Optional[QPlatformOffscreenSurface]:
    """
    Reads Qt's data member 'QPlatformOffscreenSurface *
    QOffscreenSurfacePrivate::platformOffscreenSurface'.
    """
    #  reads the data member QPlatformOffscreenSurface *
    #      QOffscreenSurfacePrivate::platformOffscreenSurface
    address = self.uglySide.call(
        'ritual_get_24QOffscreenSurfacePrivate24platformOffscreenSurface',
    )
    from . import QPlatformOffscreenSurface
    return QPlatformOffscreenSurface._cuteAt(address)

  @offscreenWindow.GET
  def _getOffscreenWindow(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QWindow *
    QOffscreenSurfacePrivate::offscreenWindow'.
    """
    #  reads the data member QWindow *
    #      QOffscreenSurfacePrivate::offscreenWindow
    address = self.uglySide.call(
        'ritual_get_24QOffscreenSurfacePrivate15offscreenWindow',
    )
    from . import QWindow
    return QWindow._cuteAt(address)

  @requestedFormat.GET
  def _getRequestedFormat(self) -> QSurfaceFormat:
    """
    Reads Qt's data member 'QSurfaceFormat
    QOffscreenSurfacePrivate::requestedFormat' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QOffscreenSurfacePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSurfaceFormat
    #      QOffscreenSurfacePrivate::requestedFormat
    address = self.uglySide.call(
        'ritual_get_24QOffscreenSurfacePrivate15requestedFormat',
    )
    from . import QSurfaceFormat
    return QSurfaceFormat._cuteInside(address, self)

  @screen.GET
  def _getScreen(self) -> Optional[QScreen]:
    """
    Reads Qt's data member 'QScreen * QOffscreenSurfacePrivate::screen'.
    """
    #  reads the data member QScreen * QOffscreenSurfacePrivate::screen
    address = self.uglySide.call(
        'ritual_get_24QOffscreenSurfacePrivate6screen',
    )
    from . import QScreen
    return QScreen._cuteAt(address)

  @size.GET
  def _getSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QOffscreenSurfacePrivate::size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QOffscreenSurfacePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize QOffscreenSurfacePrivate::size
    address = self.uglySide.call(
        'ritual_get_24QOffscreenSurfacePrivate4size',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @surfaceType.SET
  def _setSurfaceType(self, value: QSurface.SurfaceType) -> None:
    """
    Writes Qt's data member 'QSurface::SurfaceType
    QOffscreenSurfacePrivate::surfaceType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSurface.SurfaceType):
      raise TypeException('surfaceType', value, QSurface.SurfaceType)
    #  writes the data member QSurface::SurfaceType
    #      QOffscreenSurfacePrivate::surfaceType
    self.uglySide.call(
        'ritual_set_24QOffscreenSurfacePrivate11surfaceType', value.value,
    )

  @platformOffscreenSurface.SET
  def _setPlatformOffscreenSurface(
      self,
      value: QPlatformOffscreenSurface,
  ) -> None:
    """
    Writes Qt's data member 'QPlatformOffscreenSurface *
    QOffscreenSurfacePrivate::platformOffscreenSurface'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QPlatformOffscreenSurface
    if not isinstance(value, (QPlatformOffscreenSurface, NoneType)):
      raise TypeException(
          'platformOffscreenSurface', value, QPlatformOffscreenSurface, NoneType)
    #  writes the data member QPlatformOffscreenSurface *
    #      QOffscreenSurfacePrivate::platformOffscreenSurface
    self.uglySide.call(
        'ritual_set_24QOffscreenSurfacePrivate24platformOffscreenSurface',
        self._addressOf(value),
    )

  @offscreenWindow.SET
  def _setOffscreenWindow(self, value: QWindow) -> None:
    """
    Writes Qt's data member 'QWindow *
    QOffscreenSurfacePrivate::offscreenWindow'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QWindow
    if not isinstance(value, (QWindow, NoneType)):
      raise TypeException('offscreenWindow', value, QWindow, NoneType)
    #  writes the data member QWindow *
    #      QOffscreenSurfacePrivate::offscreenWindow
    self.uglySide.call(
        'ritual_set_24QOffscreenSurfacePrivate15offscreenWindow',
        self._addressOf(value),
    )

  @requestedFormat.SET
  def _setRequestedFormat(self, value: QSurfaceFormat) -> None:
    """
    Writes Qt's data member 'QSurfaceFormat
    QOffscreenSurfacePrivate::requestedFormat'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSurfaceFormat
    if not isinstance(value, QSurfaceFormat):
      raise TypeException('requestedFormat', value, QSurfaceFormat)
    #  writes the data member QSurfaceFormat
    #      QOffscreenSurfacePrivate::requestedFormat
    self.uglySide.call(
        'ritual_set_24QOffscreenSurfacePrivate15requestedFormat',
        self._valueOf(value),
    )

  @screen.SET
  def _setScreen(self, value: QScreen) -> None:
    """
    Writes Qt's data member 'QScreen * QOffscreenSurfacePrivate::screen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QScreen
    if not isinstance(value, (QScreen, NoneType)):
      raise TypeException('screen', value, QScreen, NoneType)
    #  writes the data member QScreen * QOffscreenSurfacePrivate::screen
    self.uglySide.call(
        'ritual_set_24QOffscreenSurfacePrivate6screen',
        self._addressOf(value),
    )

  @size.SET
  def _setSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QOffscreenSurfacePrivate::size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('size', value, QSize)
    #  writes the data member QSize QOffscreenSurfacePrivate::size
    self.uglySide.call(
        'ritual_set_24QOffscreenSurfacePrivate4size', self._valueOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOffscreenSurfacePrivate::QOffscreenSurfacePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qoffscreensurfaceprivate.html
    """
    #  QOffscreenSurfacePrivate::QOffscreenSurfacePrivate()
    self._noteCreation(QOffscreenSurfacePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN24QOffscreenSurfacePrivateC1Ev',
    ))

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

  def q_func(self) -> Optional[QOffscreenSurface]:
    """
    Calls Qt's 'QOffscreenSurface *QOffscreenSurfacePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoffscreensurfaceprivate.html#q_func

    Returns
    -------

    Optional[QOffscreenSurface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOffscreenSurface *QOffscreenSurfacePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QOffscreenSurfacePrivate6q_funcEv',
    )
    from . import QOffscreenSurface
    return QOffscreenSurface._cuteAt(address)
