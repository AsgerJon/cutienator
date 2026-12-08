"""
QV4::ScopedProperty binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4scopedvalue_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::ScopedProperty to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScopedProperty(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::ScopedProperty: a plain Python object standing
  in front of one C++ QV4::ScopedProperty.

  C++ hands a QV4::ScopedProperty around as a copy, so every C++
  QV4::ScopedProperty behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::ScopedProperty yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QV4::ScopedProperty that
  Python can read are attributes, 1 in all: 'property'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Property *QV4::ScopedProperty::operator->()': an operator Python
    has no name for.
  - Qt's 'const Property *QV4::ScopedProperty::operator const QV4::Property
    *() const': an operator Python has no name for.
  - Qt's 'Property *QV4::ScopedProperty::operator QV4::Property *()': an
    operator Python has no name for.
  - Qt's 'QV4::ScopedProperty::~ScopedProperty()': the destructor: Python
    removes its C++ QV4::ScopedProperty by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::ScopedProperty is created at the first use, not by
    'QV4::ScopedProperty(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::ScopedProperty back gives a copy the ritual made
    for Python, in a new cute QV4::ScopedProperty.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::ScopedProperty'

  #  What C++ makes a QV4::ScopedProperty of, unasked, where a
  #  QV4::ScopedProperty is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QV4::ScopedProperty is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QV4.Scope',)

  #  Qt's '~QV4::ScopedProperty()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::ScopedProperty behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV414ScopedPropertyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::ScopedProperty, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  property = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @property.GET
  def _getProperty(self) -> Optional[QV4.Property]:
    """
    Reads Qt's data member 'QV4::Property * QV4::ScopedProperty::property'.
    """
    #  reads the data member Property * QV4::ScopedProperty::property
    address = self.uglySide.call('ritual_get_3QV414ScopedProperty8property')
    return QV4.Property._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @property.SET
  def _setProperty(self, value: QV4.Property) -> None:
    """
    Writes Qt's data member 'QV4::Property * QV4::ScopedProperty::property'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Property, NoneType)):
      raise TypeException('property', value, QV4.Property, NoneType)
    #  writes the data member Property * QV4::ScopedProperty::property
    self.uglySide.call(
        'ritual_set_3QV414ScopedProperty8property', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ScopedProperty:
    """
    Gives a new QV4::ScopedProperty made by Qt's copy constructor: a C++
    QV4::ScopedProperty of its own, which Python owns, holding what this one
    holds.
    """
    return ScopedProperty(self)

  def __deepcopy__(self, memo: dict) -> ScopedProperty:
    """As '__copy__': C++ copies a QV4::ScopedProperty whole."""
    return ScopedProperty(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.Scope'])
  def __init__(self, scope: QV4.Scope) -> None:
    """
    Notes what was given, for Qt's 'QV4::ScopedProperty::ScopedProperty(Scope
    &scope)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-scopedproperty.html#ScopedProperty

    Parameters
    ----------

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QV4::ScopedProperty::ScopedProperty(Scope &scope)
    self._noteCreation(ScopedProperty, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV414ScopedPropertyC1ERNS_5ScopeE',
        self._addressOf(scope),
    ))

  @overload(THIS)
  def __init__(self, other: ScopedProperty) -> None:
    """
    Notes what was given, for Qt's 'QV4::ScopedProperty::ScopedProperty(const
    QV4::ScopedProperty &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-scopedproperty.html#ScopedProperty

    Parameters
    ----------

    other : ScopedProperty
      Passed on as a value: Qt reads the C++ QV4::ScopedProperty, which stays
      Python's own.
    """
    #  QV4::ScopedProperty::ScopedProperty(const QV4::ScopedProperty &other)
    self._noteCreation(ScopedProperty, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV414ScopedPropertyC1ERKS0_',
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
