"""
HPack::HeaderField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/hpacktable_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means HPack::HeaderField to be private: it declares the class in a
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class HeaderField(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's HPack::HeaderField: a plain Python object standing in
  front of one C++ HPack::HeaderField.

  C++ hands a HPack::HeaderField around as a copy, so every C++
  HPack::HeaderField behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's HPack::HeaderField that has a ritual and that Python
  can call so far, 1 name in all: '__eq__'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's HPack::HeaderField that
  Python can read are attributes, 2 in all: 'name', 'value'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'HPack::HeaderField::~HeaderField()': the destructor: Python removes
    its C++ HPack::HeaderField by it, and has no other use for it.

  What to expect
  --------------

  - The C++ HPack::HeaderField is created at the first use, not by
    'HPack::HeaderField(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a HPack::HeaderField back gives a copy the ritual made
    for Python, in a new cute HPack::HeaderField.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'HPack::HeaderField'

  #  Qt's '~HPack::HeaderField()'. Naming it makes this a value class: Python
  #  owns every C++ HPack::HeaderField behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN5HPack11HeaderFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's HPack::HeaderField, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray HPack::HeaderField::name' in place:
    what it gives stands for the member itself, and a change made through it
    changes this HPack::HeaderField. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray HPack::HeaderField::name
    address = self.uglySide.call('ritual_get_5HPack11HeaderField4name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @value.GET
  def _getValue(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray HPack::HeaderField::value' in place:
    what it gives stands for the member itself, and a change made through it
    changes this HPack::HeaderField. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray HPack::HeaderField::value
    address = self.uglySide.call('ritual_get_5HPack11HeaderField5value')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray HPack::HeaderField::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray HPack::HeaderField::name
    self.uglySide.call(
        'ritual_set_5HPack11HeaderField4name', self._valueOf(value),
    )

  @value.SET
  def _setValue(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray HPack::HeaderField::value'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('value', value, QByteArray)
    #  writes the data member QByteArray HPack::HeaderField::value
    self.uglySide.call(
        'ritual_set_5HPack11HeaderField5value', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> HeaderField:
    """
    Gives a new HPack::HeaderField made by Qt's copy constructor: a C++
    HPack::HeaderField of its own, which Python owns, holding what this one
    holds.
    """
    return HeaderField(self)

  def __deepcopy__(self, memo: dict) -> HeaderField:
    """As '__copy__': C++ copies a HPack::HeaderField whole."""
    return HeaderField(self)

  @overload(THIS)
  def __eq__(self, rhs: HeaderField) -> bool:
    """
    Calls Qt's 'bool HPack::HeaderField::operator==(const HeaderField &rhs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-headerfield.html#operator==

    Parameters
    ----------

    rhs : HeaderField
      Passed on as a value: Qt reads the C++ HPack::HeaderField, which stays
      Python's own.
    """
    #  bool HPack::HeaderField::operator==(const HeaderField &rhs) const
    return self.uglySide.call(
        'ritual_ZNK5HPack11HeaderFieldeqERKS0_', self._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'HPack::HeaderField::HeaderField()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hpack-headerfield.html#HeaderField
    """
    #  HPack::HeaderField::HeaderField()
    self._noteCreation(HeaderField, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5HPack11HeaderFieldC1Ev',
    ))

  @overload(QByteArray, QByteArray)
  def __init__(self, n: QByteArray, v: QByteArray) -> None:
    """
    Notes what was given, for Qt's 'HPack::HeaderField::HeaderField(const
    QByteArray &n, const QByteArray &v)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hpack-headerfield.html#HeaderField

    Parameters
    ----------

    n : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    v : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  HPack::HeaderField::HeaderField(const QByteArray &n, const QByteArray
    #      &v)
    self._noteCreation(HeaderField, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5HPack11HeaderFieldC1ERK10QByteArrayS3_',
        self._valueOf(n), self._valueOf(v),
    ))

  @overload(THIS)
  def __init__(self, other: HeaderField) -> None:
    """
    Notes what was given, for Qt's 'HPack::HeaderField::HeaderField(const
    HPack::HeaderField &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hpack-headerfield.html#HeaderField

    Parameters
    ----------

    other : HeaderField
      Passed on as a value: Qt reads the C++ HPack::HeaderField, which stays
      Python's own.
    """
    #  HPack::HeaderField::HeaderField(const HPack::HeaderField &other)
    self._noteCreation(HeaderField, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5HPack11HeaderFieldC1ERKS0_',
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
