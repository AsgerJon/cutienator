"""
QRhiMetalNativeHandles binding of the Qt C++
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

from ..occult import Rituals
from . import QRhiNativeHandles

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QRhiMetalNativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiMetalNativeHandles: a plain Python object
  standing in front of one C++ QRhiMetalNativeHandles.

  It is built on the cute 'QRhiNativeHandles', as Qt's QRhiMetalNativeHandles
  is built on Qt's QRhiNativeHandles, and has everything that class has.

  C++ hands a QRhiMetalNativeHandles around as a copy, so every C++
  QRhiMetalNativeHandles behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRhiMetalNativeHandles yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QRhiMetalNativeHandles
  that Python can read are attributes, 2 in all: 'dev', 'cmdQueue'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiMetalNativeHandles::~QRhiMetalNativeHandles()': the destructor:
    Python removes its C++ QRhiMetalNativeHandles by it, and has no other use
    for it.
  - Qt's 'writes the data member MTLDevice * QRhiMetalNativeHandles::dev': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member MTLCommandQueue *
    QRhiMetalNativeHandles::cmdQueue': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QRhiMetalNativeHandles is created at the first use, not by
    'QRhiMetalNativeHandles(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiMetalNativeHandles back gives a copy the ritual
    made for Python, in a new cute QRhiMetalNativeHandles.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiMetalNativeHandles'

  #  Qt's '~QRhiMetalNativeHandles()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiMetalNativeHandles behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QRhiMetalNativeHandlesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiMetalNativeHandles, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  dev = Field()
  cmdQueue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dev.GET
  def _getDev(self) -> Optional[int]:
    """
    Reads Qt's data member 'MTLDevice * QRhiMetalNativeHandles::dev'.
    """
    #  reads the data member MTLDevice * QRhiMetalNativeHandles::dev
    return self.uglySide.call('ritual_get_22QRhiMetalNativeHandles3dev')

  @cmdQueue.GET
  def _getCmdQueue(self) -> Optional[int]:
    """
    Reads Qt's data member 'MTLCommandQueue *
    QRhiMetalNativeHandles::cmdQueue'.
    """
    #  reads the data member MTLCommandQueue *
    #      QRhiMetalNativeHandles::cmdQueue
    return self.uglySide.call('ritual_get_22QRhiMetalNativeHandles8cmdQueue')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiMetalNativeHandles:
    """
    Gives a new QRhiMetalNativeHandles made by Qt's copy constructor: a C++
    QRhiMetalNativeHandles of its own, which Python owns, holding what this
    one holds.
    """
    return QRhiMetalNativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiMetalNativeHandles:
    """As '__copy__': C++ copies a QRhiMetalNativeHandles whole."""
    return QRhiMetalNativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiMetalNativeHandles::QRhiMetalNativeHandles()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhimetalnativehandles.html#QRhiMetalNativeHandles
    """
    #  QRhiMetalNativeHandles::QRhiMetalNativeHandles()
    self._noteCreation(QRhiMetalNativeHandles, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QRhiMetalNativeHandlesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiMetalNativeHandles) -> None:
    """
    Notes what was given, for Qt's
    'QRhiMetalNativeHandles::QRhiMetalNativeHandles(const
    QRhiMetalNativeHandles &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhimetalnativehandles.html#QRhiMetalNativeHandles

    Parameters
    ----------

    other : QRhiMetalNativeHandles
      Passed on as a value: Qt reads the C++ QRhiMetalNativeHandles, which
      stays Python's own.
    """
    #  QRhiMetalNativeHandles::QRhiMetalNativeHandles(const
    #      QRhiMetalNativeHandles &other)
    self._noteCreation(QRhiMetalNativeHandles, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QRhiMetalNativeHandlesC1ERKS_',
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
