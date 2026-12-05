"""
QCss::AttributeSelector binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::AttributeSelector to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class AttributeSelector(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::AttributeSelector: a plain Python object
  standing in front of one C++ QCss::AttributeSelector.

  C++ hands a QCss::AttributeSelector around as a copy, so every C++
  QCss::AttributeSelector behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCss::AttributeSelector yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QCss::AttributeSelector that Python can read are attributes, 3 in all:
  'name', 'value', 'valueMatchCriterium'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::AttributeSelector::~AttributeSelector()': the destructor:
    Python removes its C++ QCss::AttributeSelector by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QCss::AttributeSelector is created at the first use, not by
    'QCss::AttributeSelector(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::AttributeSelector back gives a copy the ritual
    made for Python, in a new cute QCss::AttributeSelector.
  """

  #  The enums Qt writes inside QCss::AttributeSelector, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class ValueMatchType(CuteNum):
    """
    The enum 'QCss::AttributeSelector::ValueMatchType' of Qt, with the 7
    names Qt gives in it.
    """

    NoMatch = Kee[int](0)
    MatchEqual = Kee[int](1)
    MatchIncludes = Kee[int](2)
    MatchDashMatch = Kee[int](3)
    MatchBeginsWith = Kee[int](4)
    MatchEndsWith = Kee[int](5)
    MatchContains = Kee[int](6)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::AttributeSelector'

  #  Qt's '~QCss::AttributeSelector()'. Naming it makes this a value class:
  #  Python owns every C++ QCss::AttributeSelector behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QCss17AttributeSelectorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::AttributeSelector, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  value = Field()
  valueMatchCriterium = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QCss::AttributeSelector::name'.
    """
    #  reads the data member QString QCss::AttributeSelector::name
    return self.uglySide.call('ritual_get_4QCss17AttributeSelector4name')

  @value.GET
  def _getValue(self) -> str:
    """
    Reads Qt's data member 'QString QCss::AttributeSelector::value'.
    """
    #  reads the data member QString QCss::AttributeSelector::value
    return self.uglySide.call('ritual_get_4QCss17AttributeSelector5value')

  @valueMatchCriterium.GET
  def _getValueMatchCriterium(self) -> ValueMatchType:
    """
    Reads Qt's data member 'QCss::AttributeSelector::ValueMatchType
    QCss::AttributeSelector::valueMatchCriterium'.
    """
    #  reads the data member ValueMatchType
    #      QCss::AttributeSelector::valueMatchCriterium
    return AttributeSelector.ValueMatchType(self.uglySide.call(
        'ritual_get_4QCss17AttributeSelector19valueMatchCriterium',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCss::AttributeSelector::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QCss::AttributeSelector::name
    self.uglySide.call('ritual_set_4QCss17AttributeSelector4name', value)

  @value.SET
  def _setValue(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCss::AttributeSelector::value'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('value', value, str)
    #  writes the data member QString QCss::AttributeSelector::value
    self.uglySide.call('ritual_set_4QCss17AttributeSelector5value', value)

  @valueMatchCriterium.SET
  def _setValueMatchCriterium(self, value: ValueMatchType) -> None:
    """
    Writes Qt's data member 'QCss::AttributeSelector::ValueMatchType
    QCss::AttributeSelector::valueMatchCriterium'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, AttributeSelector.ValueMatchType):
      raise TypeException(
          'valueMatchCriterium', value, AttributeSelector.ValueMatchType)
    #  writes the data member ValueMatchType
    #      QCss::AttributeSelector::valueMatchCriterium
    self.uglySide.call(
        'ritual_set_4QCss17AttributeSelector19valueMatchCriterium',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AttributeSelector:
    """
    Gives a new QCss::AttributeSelector made by Qt's copy constructor: a C++
    QCss::AttributeSelector of its own, which Python owns, holding what this
    one holds.
    """
    return AttributeSelector(self)

  def __deepcopy__(self, memo: dict) -> AttributeSelector:
    """As '__copy__': C++ copies a QCss::AttributeSelector whole."""
    return AttributeSelector(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCss::AttributeSelector::AttributeSelector()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-attributeselector.html#AttributeSelector
    """
    #  QCss::AttributeSelector::AttributeSelector()
    self._noteCreation(AttributeSelector, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss17AttributeSelectorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AttributeSelector) -> None:
    """
    Notes what was given, for Qt's
    'QCss::AttributeSelector::AttributeSelector(const QCss::AttributeSelector
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-attributeselector.html#AttributeSelector

    Parameters
    ----------

    other : AttributeSelector
      Passed on as a value: Qt reads the C++ QCss::AttributeSelector, which
      stays Python's own.
    """
    #  QCss::AttributeSelector::AttributeSelector(const
    #      QCss::AttributeSelector &other)
    self._noteCreation(AttributeSelector, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss17AttributeSelectorC1ERKS0_',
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


#  Qt's 'QList<QCss::AttributeSelector>': the list of
#  QCss::AttributeSelector, which 'QList[AttributeSelector]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QCss::AttributeSelector.
QList.createSpecialization(
    AttributeSelector, 'value',
    make='ritual_list_make_QCss__AttributeSelector',
    add='ritual_list_add_QCss__AttributeSelector',
    size='ritual_list_size_QCss__AttributeSelector',
    at='ritual_list_at_QCss__AttributeSelector',
    drop='ritual_list_drop_QCss__AttributeSelector',
)
