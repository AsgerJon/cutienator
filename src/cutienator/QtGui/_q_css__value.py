"""
QCss::Value binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::Value to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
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


class Value(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::Value: a plain Python object standing in front
  of one C++ QCss::Value.

  C++ hands a QCss::Value around as a copy, so every C++ QCss::Value behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCss::Value that has a ritual and that Python can
  call so far, 1 name in all: 'toString'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCss::Value that Python can
  read are attributes, 2 in all: 'type', 'variant'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::Value::~Value()': the destructor: Python removes its C++
    QCss::Value by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::Value is created at the first use, not by
    'QCss::Value(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::Value back gives a copy the ritual made for
    Python, in a new cute QCss::Value.
  """

  #  The enums Qt writes inside QCss::Value, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QCss::Value::Type' of Qt, with the 12 names Qt gives in it.
    """

    Unknown = Kee[int](0)
    Number = Kee[int](1)
    Percentage = Kee[int](2)
    Length = Kee[int](3)
    String = Kee[int](4)
    Identifier = Kee[int](5)
    KnownIdentifier = Kee[int](6)
    Uri = Kee[int](7)
    Color = Kee[int](8)
    Function = Kee[int](9)
    TermOperatorSlash = Kee[int](10)
    TermOperatorComma = Kee[int](11)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::Value'

  #  Qt's '~QCss::Value()'. Naming it makes this a value class: Python owns
  #  every C++ QCss::Value behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QCss5ValueD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::Value, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  type = Field()
  variant = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'QCss::Value::Type QCss::Value::type'.
    """
    #  reads the data member Type QCss::Value::type
    return Value.Type(self.uglySide.call('ritual_get_4QCss5Value4type'))

  @variant.GET
  def _getVariant(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QCss::Value::variant' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCss::Value. It keeps this object alive while it is held.
    """
    #  reads the data member QVariant QCss::Value::variant
    address = self.uglySide.call('ritual_get_4QCss5Value7variant')
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  def toString(self) -> str:
    """
    Calls Qt's 'QString QCss::Value::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-value.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCss::Value::toString() const
    return self.uglySide.call('ritual_ZNK4QCss5Value8toStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: Type) -> None:
    """
    Writes Qt's data member 'QCss::Value::Type QCss::Value::type'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Value.Type):
      raise TypeException('type', value, Value.Type)
    #  writes the data member Type QCss::Value::type
    self.uglySide.call('ritual_set_4QCss5Value4type', value.value)

  @variant.SET
  def _setVariant(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QCss::Value::variant'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('variant', value, QVariant)
    #  writes the data member QVariant QCss::Value::variant
    self.uglySide.call(
        'ritual_set_4QCss5Value7variant', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Value:
    """
    Gives a new QCss::Value made by Qt's copy constructor: a C++ QCss::Value
    of its own, which Python owns, holding what this one holds.
    """
    return Value(self)

  def __deepcopy__(self, memo: dict) -> Value:
    """As '__copy__': C++ copies a QCss::Value whole."""
    return Value(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::Value::Value()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-value.html#Value
    """
    #  QCss::Value::Value()
    self._noteCreation(Value, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss5ValueC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Value) -> None:
    """
    Notes what was given, for Qt's 'QCss::Value::Value(const QCss::Value
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-value.html#Value

    Parameters
    ----------

    other : Value
      Passed on as a value: Qt reads the C++ QCss::Value, which stays
      Python's own.
    """
    #  QCss::Value::Value(const QCss::Value &other)
    self._noteCreation(Value, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss5ValueC1ERKS0_', self._valueOf(other),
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


#  Qt's 'QList<QCss::Value>': the list of QCss::Value, which 'QList[Value]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QCss::Value.
QList.createSpecialization(
    Value, 'value',
    make='ritual_list_make_QCss__Value',
    add='ritual_list_add_QCss__Value',
    size='ritual_list_size_QCss__Value',
    at='ritual_list_at_QCss__Value',
    drop='ritual_list_drop_QCss__Value',
)
