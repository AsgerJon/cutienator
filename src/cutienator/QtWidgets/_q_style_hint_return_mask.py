"""
QStyleHintReturnMask binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from . import QStyleHintReturn


class QStyleHintReturnMask(QStyleHintReturn):
  """
  The cute side of Qt's QStyleHintReturnMask: a plain Python object standing
  in front of one C++ QStyleHintReturnMask.

  It is built on the cute 'QStyleHintReturn', as Qt's QStyleHintReturnMask is
  built on Qt's QStyleHintReturn, and has everything that class has.

  C++ hands a QStyleHintReturnMask around as a copy, so every C++
  QStyleHintReturnMask behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleHintReturnMask yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QStyleHintReturnMask
  that Python can read are attributes, 1 in all: 'region'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleHintReturnMask::~QStyleHintReturnMask()': the destructor:
    Python removes its C++ QStyleHintReturnMask by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStyleHintReturnMask is created by 'QStyleHintReturnMask(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleHintReturnMask back gives a copy the ritual
    made for Python, in a new cute QStyleHintReturnMask.
  """

  #  The enums Qt writes inside QStyleHintReturnMask, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleHintReturnMask::StyleOptionType' of Qt, with the 1 names
    Qt gives in it.
    """

    Type = Kee[int](61441)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleHintReturnMask::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
    """

    Version = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStyleHintReturnMask'

  #  Qt's '~QStyleHintReturnMask()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleHintReturnMask behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QStyleHintReturnMaskD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleHintReturnMask, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  region = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @region.GET
  def _getRegion(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QStyleHintReturnMask::region' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QStyleHintReturnMask. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRegion QStyleHintReturnMask::region
    address = self.uglySide.call('ritual_get_20QStyleHintReturnMask6region')
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @region.SET
  def _setRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QStyleHintReturnMask::region'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('region', value, QRegion)
    #  writes the data member QRegion QStyleHintReturnMask::region
    self.uglySide.call(
        'ritual_set_20QStyleHintReturnMask6region', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleHintReturnMask:
    """
    Gives a new QStyleHintReturnMask made by Qt's copy constructor: a C++
    QStyleHintReturnMask of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleHintReturnMask(self)

  def __deepcopy__(self, memo: dict) -> QStyleHintReturnMask:
    """As '__copy__': C++ copies a QStyleHintReturnMask whole."""
    return QStyleHintReturnMask(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleHintReturnMask::QStyleHintReturnMask()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylehintreturnmask.html#QStyleHintReturnMask
    """
    #  QStyleHintReturnMask::QStyleHintReturnMask()
    self._noteCreation(QStyleHintReturnMask, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleHintReturnMaskC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleHintReturnMask) -> None:
    """
    Calls Qt's 'QStyleHintReturnMask::QStyleHintReturnMask(const
    QStyleHintReturnMask &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylehintreturnmask.html#QStyleHintReturnMask

    Parameters
    ----------

    other : QStyleHintReturnMask
      Passed on as a value: Qt reads the C++ QStyleHintReturnMask, which
      stays Python's own.
    """
    #  QStyleHintReturnMask::QStyleHintReturnMask(const QStyleHintReturnMask
    #      &other)
    self._noteCreation(QStyleHintReturnMask, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleHintReturnMaskC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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
