"""
QStyleHintReturnVariant binding of the Qt C++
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


class QStyleHintReturnVariant(QStyleHintReturn):
  """
  The cute side of Qt's QStyleHintReturnVariant: a plain Python object
  standing in front of one C++ QStyleHintReturnVariant.

  It is built on the cute 'QStyleHintReturn', as Qt's QStyleHintReturnVariant
  is built on Qt's QStyleHintReturn, and has everything that class has.

  C++ hands a QStyleHintReturnVariant around as a copy, so every C++
  QStyleHintReturnVariant behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleHintReturnVariant yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QStyleHintReturnVariant that Python can read are attributes, 1 in all:
  'variant'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleHintReturnVariant::~QStyleHintReturnVariant()': the
    destructor: Python removes its C++ QStyleHintReturnVariant by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QStyleHintReturnVariant is created by
    'QStyleHintReturnVariant(...)' at once where it is handed a cute object,
    a list, a map or memory, which Qt reads as it is then, as C++ does; else
    at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleHintReturnVariant back gives a copy the ritual
    made for Python, in a new cute QStyleHintReturnVariant.
  """

  #  The enums Qt writes inside QStyleHintReturnVariant, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleHintReturnVariant::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](61442)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleHintReturnVariant::StyleOptionVersion' of Qt, with the 1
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
  __qt_class__ = 'QStyleHintReturnVariant'

  #  Qt's '~QStyleHintReturnVariant()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleHintReturnVariant behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QStyleHintReturnVariantD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleHintReturnVariant, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  variant = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @variant.GET
  def _getVariant(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QStyleHintReturnVariant::variant' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QStyleHintReturnVariant. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant QStyleHintReturnVariant::variant
    address = self.uglySide.call(
        'ritual_get_23QStyleHintReturnVariant7variant',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @variant.SET
  def _setVariant(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QStyleHintReturnVariant::variant'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('variant', value, QVariant)
    #  writes the data member QVariant QStyleHintReturnVariant::variant
    self.uglySide.call(
        'ritual_set_23QStyleHintReturnVariant7variant', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleHintReturnVariant:
    """
    Gives a new QStyleHintReturnVariant made by Qt's copy constructor: a C++
    QStyleHintReturnVariant of its own, which Python owns, holding what this
    one holds.
    """
    return QStyleHintReturnVariant(self)

  def __deepcopy__(self, memo: dict) -> QStyleHintReturnVariant:
    """As '__copy__': C++ copies a QStyleHintReturnVariant whole."""
    return QStyleHintReturnVariant(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleHintReturnVariant::QStyleHintReturnVariant()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylehintreturnvariant.html
    """
    #  QStyleHintReturnVariant::QStyleHintReturnVariant()
    self._noteCreation(QStyleHintReturnVariant, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN23QStyleHintReturnVariantC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleHintReturnVariant) -> None:
    """
    Calls Qt's 'QStyleHintReturnVariant::QStyleHintReturnVariant(const
    QStyleHintReturnVariant &other)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylehintreturnvariant.html

    Parameters
    ----------

    other : QStyleHintReturnVariant
      Passed on as a value: Qt reads the C++ QStyleHintReturnVariant, which
      stays Python's own.
    """
    #  QStyleHintReturnVariant::QStyleHintReturnVariant(const
    #      QStyleHintReturnVariant &other)
    self._noteCreation(QStyleHintReturnVariant, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN23QStyleHintReturnVariantC1ERKS_',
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
