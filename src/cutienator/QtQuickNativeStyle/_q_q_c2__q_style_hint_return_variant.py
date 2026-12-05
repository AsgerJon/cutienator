"""
QQC2::QStyleHintReturnVariant binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleHintReturnVariant to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from . import QQC2


class QStyleHintReturnVariant(QQC2.QStyleHintReturn):
  """
  The cute side of Qt's QQC2::QStyleHintReturnVariant: a plain Python object
  standing in front of one C++ QQC2::QStyleHintReturnVariant.

  It is built on the cute 'QQC2::QStyleHintReturn', as Qt's
  QQC2::QStyleHintReturnVariant is built on Qt's QQC2::QStyleHintReturn, and
  has everything that class has.

  C++ hands a QQC2::QStyleHintReturnVariant around as a copy, so every C++
  QQC2::QStyleHintReturnVariant behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleHintReturnVariant yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleHintReturnVariant that Python can read are attributes, 1 in
  all: 'variant'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQC2::QStyleHintReturnVariant::~QStyleHintReturnVariant()': the
    destructor: Python removes its C++ QQC2::QStyleHintReturnVariant by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleHintReturnVariant is created at the first use, not by
    'QQC2::QStyleHintReturnVariant(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleHintReturnVariant back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleHintReturnVariant.
  """

  #  The enums Qt writes inside QQC2::QStyleHintReturnVariant, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleHintReturnVariant::StyleOptionType' of Qt, with the
    1 names Qt gives in it.
    """

    Type = Kee[int](61442)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleHintReturnVariant::StyleOptionVersion' of Qt, with
    the 1 names Qt gives in it.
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
  __qt_class__ = 'QQC2::QStyleHintReturnVariant'

  #  Qt's '~QQC2::QStyleHintReturnVariant()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleHintReturnVariant behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC223QStyleHintReturnVariantD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleHintReturnVariant, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  variant = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @variant.GET
  def _getVariant(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QQC2::QStyleHintReturnVariant::variant'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleHintReturnVariant. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVariant QQC2::QStyleHintReturnVariant::variant
    address = self.uglySide.call(
        'ritual_get_4QQC223QStyleHintReturnVariant7variant',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @variant.SET
  def _setVariant(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QQC2::QStyleHintReturnVariant::variant'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('variant', value, QVariant)
    #  writes the data member QVariant QQC2::QStyleHintReturnVariant::variant
    self.uglySide.call(
        'ritual_set_4QQC223QStyleHintReturnVariant7variant',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleHintReturnVariant:
    """
    Gives a new QQC2::QStyleHintReturnVariant made by Qt's copy constructor:
    a C++ QQC2::QStyleHintReturnVariant of its own, which Python owns,
    holding what this one holds.
    """
    return QStyleHintReturnVariant(self)

  def __deepcopy__(self, memo: dict) -> QStyleHintReturnVariant:
    """As '__copy__': C++ copies a QQC2::QStyleHintReturnVariant whole."""
    return QStyleHintReturnVariant(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleHintReturnVariant::QStyleHintReturnVariant()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstylehintreturnvariant.html
    """
    #  QQC2::QStyleHintReturnVariant::QStyleHintReturnVariant()
    self._noteCreation(QStyleHintReturnVariant, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC223QStyleHintReturnVariantC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleHintReturnVariant) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleHintReturnVariant::QStyleHintReturnVariant(const
    QQC2::QStyleHintReturnVariant &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstylehintreturnvariant.html

    Parameters
    ----------

    other : QStyleHintReturnVariant
      Passed on as a value: Qt reads the C++ QQC2::QStyleHintReturnVariant,
      which stays Python's own.
    """
    #  QQC2::QStyleHintReturnVariant::QStyleHintReturnVariant(const
    #      QQC2::QStyleHintReturnVariant &other)
    self._noteCreation(QStyleHintReturnVariant, lambda: Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC223QStyleHintReturnVariantC1ERKS0_',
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
