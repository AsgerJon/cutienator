"""
QBinaryJsonArray binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qbinaryjsonarray_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QBinaryJsonArray to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBinaryJsonArray(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBinaryJsonArray: a plain Python object standing in
  front of one C++ QBinaryJsonArray.

  What exists
  -----------

  Every function of Qt's QBinaryJsonArray that has a ritual and that Python
  can call so far, 3 names in all: 'takeRawData', 'compact', 'detach'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QBinaryJsonArray that Python can read are attributes, 2 in all: 'd', 'a';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBinaryJsonArray::~QBinaryJsonArray()': the destructor: Python
    never removes a C++ QBinaryJsonArray.
  - Qt's 'QBinaryJsonArray::QBinaryJsonArray(QBinaryJsonArray &&other)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QBinaryJsonArray &QBinaryJsonArray::operator=(QBinaryJsonArray
    &&other)': assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 2 forbidden; 2 leans on
  'QBinaryJsonPrivate.

  What to expect
  --------------

  - The C++ QBinaryJsonArray is created at the first use, not by
    'QBinaryJsonArray(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBinaryJsonArray.
  - Each name of Qt's QBinaryJsonArray that has no cute function yet,
    'append', 'fromJsonArray', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBinaryJsonArray'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBinaryJsonArray, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()
  a = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QBinaryJsonPrivate.MutableData]:
    """
    Reads Qt's data member 'QBinaryJsonPrivate::MutableData *
    QBinaryJsonArray::d'.
    """
    #  reads the data member QBinaryJsonPrivate::MutableData *
    #      QBinaryJsonArray::d
    address = self.uglySide.call('ritual_get_16QBinaryJsonArray1d')
    return QBinaryJsonPrivate.MutableData._cuteAt(address)

  @a.GET
  def _getA(self) -> Optional[QBinaryJsonPrivate.Array]:
    """
    Reads Qt's data member 'QBinaryJsonPrivate::Array * QBinaryJsonArray::a'.
    """
    #  reads the data member QBinaryJsonPrivate::Array * QBinaryJsonArray::a
    address = self.uglySide.call('ritual_get_16QBinaryJsonArray1a')
    return QBinaryJsonPrivate.Array._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QBinaryJsonPrivate.MutableData) -> None:
    """
    Writes Qt's data member 'QBinaryJsonPrivate::MutableData *
    QBinaryJsonArray::d'. Anything but what the member holds is refused with
    'TypeException'.
    """
    if not isinstance(value, (QBinaryJsonPrivate.MutableData, NoneType)):
      raise TypeException(
          'd', value, QBinaryJsonPrivate.MutableData, NoneType)
    #  writes the data member QBinaryJsonPrivate::MutableData *
    #      QBinaryJsonArray::d
    self.uglySide.call(
        'ritual_set_16QBinaryJsonArray1d', self._addressOf(value),
    )

  @a.SET
  def _setA(self, value: QBinaryJsonPrivate.Array) -> None:
    """
    Writes Qt's data member 'QBinaryJsonPrivate::Array *
    QBinaryJsonArray::a'. Anything but what the member holds is refused with
    'TypeException'.
    """
    if not isinstance(value, (QBinaryJsonPrivate.Array, NoneType)):
      raise TypeException('a', value, QBinaryJsonPrivate.Array, NoneType)
    #  writes the data member QBinaryJsonPrivate::Array * QBinaryJsonArray::a
    self.uglySide.call(
        'ritual_set_16QBinaryJsonArray1a', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QBinaryJsonArray::QBinaryJsonArray()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonarray.html#QBinaryJsonArray
    """
    #  QBinaryJsonArray::QBinaryJsonArray()
    self._noteCreation(QBinaryJsonArray, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN16QBinaryJsonArrayC1Ev',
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

  def takeRawData(self) -> Tuple[Optional[int], int]:
    """
    Calls Qt's 'char *QBinaryJsonArray::takeRawData(uint *size)'.

    Qt's own words: https://doc.qt.io/qt-6/qbinaryjsonarray.html#takeRawData

    Returns
    -------

    Tuple[Optional[int], int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address. Then what Qt left in 'size'.
    """
    #  char *QBinaryJsonArray::takeRawData(uint *size)
    size = ctypes.c_uint()
    given = self.uglySide.call(
        'ritual_ZN16QBinaryJsonArray11takeRawDataEPj',
        ctypes.addressof(size),
    )
    return given, size.value

  def compact(self) -> None:
    """
    Calls Qt's 'void QBinaryJsonArray::compact()'.

    Qt's own words: https://doc.qt.io/qt-6/qbinaryjsonarray.html#compact
    """
    #  void QBinaryJsonArray::compact()
    self.uglySide.call('ritual_ZN16QBinaryJsonArray7compactEv')

  @overload()
  @overload(int)
  def detach(self, reserve: int = 0) -> bool:
    """
    Calls Qt's 'bool QBinaryJsonArray::detach(uint reserve)'.

    Qt's own words: https://doc.qt.io/qt-6/qbinaryjsonarray.html#detach

    Parameters
    ----------

    reserve : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  bool QBinaryJsonArray::detach(uint reserve)
    return self.uglySide.call(
        'ritual_ZN16QBinaryJsonArray6detachEj', reserve,
    )

  @staticmethod
  def append(*__, **_) -> Never:
    """
    Qt's 'void QBinaryJsonArray::append(const QBinaryJsonValue &value)':
    leans on 'QBinaryJsonPrivate::Value::copyData(QBinaryJsonValue const&,
    char*, bool)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBinaryJsonArray.append' has no cute function yet. Qt's 'void "
        "QBinaryJsonArray::append(const QBinaryJsonValue &value)': leans on "
        "'QBinaryJsonPrivate::Value::copyData(QBinaryJsonValue const&, "
        "char*, bool)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def fromJsonArray(*__, **_) -> Never:
    """
    Qt's 'QBinaryJsonArray QBinaryJsonArray::fromJsonArray(const QJsonArray
    &array)': leans on 'QBinaryJsonPrivate::Value::copyData(QBinaryJsonValue
    const&, char*, bool)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBinaryJsonArray.fromJsonArray' has no cute function yet. Qt's "
        "'QBinaryJsonArray QBinaryJsonArray::fromJsonArray(const QJsonArray "
        "&array)': leans on "
        "'QBinaryJsonPrivate::Value::copyData(QBinaryJsonValue const&, "
        "char*, bool)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")
