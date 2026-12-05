"""
QRhiGles2InitParams binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi_platform.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QRhiInitParams

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QOffscreenSurface, QSurfaceFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSurfaceFormat = WAIT['QSurfaceFormat']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiGles2InitParams(QRhiInitParams):
  """
  The cute side of Qt's QRhiGles2InitParams: a plain Python object standing
  in front of one C++ QRhiGles2InitParams.

  It is built on the cute 'QRhiInitParams', as Qt's QRhiGles2InitParams is
  built on Qt's QRhiInitParams, and has everything that class has.

  C++ hands a QRhiGles2InitParams around as a copy, so every C++
  QRhiGles2InitParams behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRhiGles2InitParams that has a ritual and that
  Python can call so far, 1 name in all: 'newFallbackSurface'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QRhiGles2InitParams that Python can read are attributes, 4 in all:
  'format', 'fallbackSurface', 'window', 'shareContext'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiGles2InitParams::~QRhiGles2InitParams()': the destructor:
    Python removes its C++ QRhiGles2InitParams by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QRhiGles2InitParams is created at the first use, not by
    'QRhiGles2InitParams(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiGles2InitParams back gives a copy the ritual made
    for Python, in a new cute QRhiGles2InitParams.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload()
  @overload(QSurfaceFormat)
  def newFallbackSurface(
      format: Optional[QSurfaceFormat] = None,
  ) -> Optional[QOffscreenSurface]:
    """
    Calls Qt's 'QOffscreenSurface
    *QRhiGles2InitParams::newFallbackSurface(const QSurfaceFormat &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2initparams.html#newFallbackSurface

    Parameters
    ----------

    format : QSurfaceFormat
      Passed on as a value: Qt reads the C++ QSurfaceFormat, which stays
      Python's own. May be left out, as in Qt: what
      'QSurfaceFormat.defaultFormat()' gives is then passed on.

    Returns
    -------

    Optional[QOffscreenSurface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOffscreenSurface *QRhiGles2InitParams::newFallbackSurface(const
    #      QSurfaceFormat &format)
    if format is None:
      from . import QSurfaceFormat
      format = QSurfaceFormat.defaultFormat()
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN19QRhiGles2InitParams18newFallbackSurfaceERK14QSurfaceFor'
        'mat',
        CuteMixin._valueOf(format),
    )
    from . import QOffscreenSurface
    return QOffscreenSurface._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiGles2InitParams'

  #  Qt's '~QRhiGles2InitParams()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiGles2InitParams behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QRhiGles2InitParamsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiGles2InitParams, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  format = Field()
  fallbackSurface = Field()
  window = Field()
  shareContext = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.GET
  def _getFormat(self) -> QSurfaceFormat:
    """
    Reads Qt's data member 'QSurfaceFormat QRhiGles2InitParams::format' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRhiGles2InitParams. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSurfaceFormat QRhiGles2InitParams::format
    address = self.uglySide.call('ritual_get_19QRhiGles2InitParams6format')
    from . import QSurfaceFormat
    return QSurfaceFormat._cuteInside(address, self)

  @fallbackSurface.GET
  def _getFallbackSurface(self) -> Optional[QSurface]:
    """
    Reads Qt's data member 'QSurface * QRhiGles2InitParams::fallbackSurface'.
    """
    #  reads the data member QSurface * QRhiGles2InitParams::fallbackSurface
    address = self.uglySide.call(
        'ritual_get_19QRhiGles2InitParams15fallbackSurface',
    )
    from . import QSurface
    return QSurface._cuteAt(address)

  @window.GET
  def _getWindow(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QWindow * QRhiGles2InitParams::window'.
    """
    #  reads the data member QWindow * QRhiGles2InitParams::window
    address = self.uglySide.call('ritual_get_19QRhiGles2InitParams6window')
    from . import QWindow
    return QWindow._cuteAt(address)

  @shareContext.GET
  def _getShareContext(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext *
    QRhiGles2InitParams::shareContext'.
    """
    #  reads the data member QOpenGLContext *
    #      QRhiGles2InitParams::shareContext
    address = self.uglySide.call(
        'ritual_get_19QRhiGles2InitParams12shareContext',
    )
    from . import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.SET
  def _setFormat(self, value: QSurfaceFormat) -> None:
    """
    Writes Qt's data member 'QSurfaceFormat QRhiGles2InitParams::format'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSurfaceFormat
    if not isinstance(value, QSurfaceFormat):
      raise TypeException('format', value, QSurfaceFormat)
    #  writes the data member QSurfaceFormat QRhiGles2InitParams::format
    self.uglySide.call(
        'ritual_set_19QRhiGles2InitParams6format', self._valueOf(value),
    )

  @fallbackSurface.SET
  def _setFallbackSurface(self, value: QSurface) -> None:
    """
    Writes Qt's data member 'QSurface *
    QRhiGles2InitParams::fallbackSurface'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSurface
    if not isinstance(value, (QSurface, NoneType)):
      raise TypeException('fallbackSurface', value, QSurface, NoneType)
    #  writes the data member QSurface * QRhiGles2InitParams::fallbackSurface
    self.uglySide.call(
        'ritual_set_19QRhiGles2InitParams15fallbackSurface',
        self._addressOf(value, 'QSurface'),
    )

  @window.SET
  def _setWindow(self, value: QWindow) -> None:
    """
    Writes Qt's data member 'QWindow * QRhiGles2InitParams::window'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QWindow
    if not isinstance(value, (QWindow, NoneType)):
      raise TypeException('window', value, QWindow, NoneType)
    #  writes the data member QWindow * QRhiGles2InitParams::window
    self.uglySide.call(
        'ritual_set_19QRhiGles2InitParams6window', self._addressOf(value),
    )

  @shareContext.SET
  def _setShareContext(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext *
    QRhiGles2InitParams::shareContext'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException('shareContext', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext *
    #      QRhiGles2InitParams::shareContext
    self.uglySide.call(
        'ritual_set_19QRhiGles2InitParams12shareContext',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiGles2InitParams:
    """
    Gives a new QRhiGles2InitParams made by Qt's copy constructor: a C++
    QRhiGles2InitParams of its own, which Python owns, holding what this one
    holds.
    """
    return QRhiGles2InitParams(self)

  def __deepcopy__(self, memo: dict) -> QRhiGles2InitParams:
    """As '__copy__': C++ copies a QRhiGles2InitParams whole."""
    return QRhiGles2InitParams(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiGles2InitParams::QRhiGles2InitParams()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2initparams.html#QRhiGles2InitParams
    """
    #  QRhiGles2InitParams::QRhiGles2InitParams()
    self._noteCreation(QRhiGles2InitParams, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QRhiGles2InitParamsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiGles2InitParams) -> None:
    """
    Notes what was given, for Qt's
    'QRhiGles2InitParams::QRhiGles2InitParams(const QRhiGles2InitParams
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2initparams.html#QRhiGles2InitParams

    Parameters
    ----------

    other : QRhiGles2InitParams
      Passed on as a value: Qt reads the C++ QRhiGles2InitParams, which stays
      Python's own.
    """
    #  QRhiGles2InitParams::QRhiGles2InitParams(const QRhiGles2InitParams
    #      &other)
    self._noteCreation(QRhiGles2InitParams, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QRhiGles2InitParamsC1ERKS_',
        self._valueOf(other),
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
