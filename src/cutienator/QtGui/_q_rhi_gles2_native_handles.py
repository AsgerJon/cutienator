"""
QRhiGles2NativeHandles binding of the Qt C++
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

from ..occult import Rituals
from . import QRhiNativeHandles

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiGles2NativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiGles2NativeHandles: a plain Python object
  standing in front of one C++ QRhiGles2NativeHandles.

  It is built on the cute 'QRhiNativeHandles', as Qt's QRhiGles2NativeHandles
  is built on Qt's QRhiNativeHandles, and has everything that class has.

  C++ hands a QRhiGles2NativeHandles around as a copy, so every C++
  QRhiGles2NativeHandles behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRhiGles2NativeHandles yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QRhiGles2NativeHandles
  that Python can read are attributes, 1 in all: 'context'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiGles2NativeHandles::~QRhiGles2NativeHandles()': the destructor:
    Python removes its C++ QRhiGles2NativeHandles by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QRhiGles2NativeHandles is created at the first use, not by
    'QRhiGles2NativeHandles(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiGles2NativeHandles back gives a copy the ritual
    made for Python, in a new cute QRhiGles2NativeHandles.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiGles2NativeHandles'

  #  Qt's '~QRhiGles2NativeHandles()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiGles2NativeHandles behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QRhiGles2NativeHandlesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiGles2NativeHandles, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  context = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.GET
  def _getContext(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext *
    QRhiGles2NativeHandles::context'.
    """
    #  reads the data member QOpenGLContext * QRhiGles2NativeHandles::context
    address = self.uglySide.call(
        'ritual_get_22QRhiGles2NativeHandles7context',
    )
    from . import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.SET
  def _setContext(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext *
    QRhiGles2NativeHandles::context'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException('context', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext *
    #      QRhiGles2NativeHandles::context
    self.uglySide.call(
        'ritual_set_22QRhiGles2NativeHandles7context',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiGles2NativeHandles:
    """
    Gives a new QRhiGles2NativeHandles made by Qt's copy constructor: a C++
    QRhiGles2NativeHandles of its own, which Python owns, holding what this
    one holds.
    """
    return QRhiGles2NativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiGles2NativeHandles:
    """As '__copy__': C++ copies a QRhiGles2NativeHandles whole."""
    return QRhiGles2NativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiGles2NativeHandles::QRhiGles2NativeHandles()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2nativehandles.html#QRhiGles2NativeHandles
    """
    #  QRhiGles2NativeHandles::QRhiGles2NativeHandles()
    self._noteCreation(QRhiGles2NativeHandles, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QRhiGles2NativeHandlesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiGles2NativeHandles) -> None:
    """
    Notes what was given, for Qt's
    'QRhiGles2NativeHandles::QRhiGles2NativeHandles(const
    QRhiGles2NativeHandles &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2nativehandles.html#QRhiGles2NativeHandles

    Parameters
    ----------

    other : QRhiGles2NativeHandles
      Passed on as a value: Qt reads the C++ QRhiGles2NativeHandles, which
      stays Python's own.
    """
    #  QRhiGles2NativeHandles::QRhiGles2NativeHandles(const
    #      QRhiGles2NativeHandles &other)
    self._noteCreation(QRhiGles2NativeHandles, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QRhiGles2NativeHandlesC1ERKS_',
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
