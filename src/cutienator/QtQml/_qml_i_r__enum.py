"""
QmlIR::Enum binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QmlIR::Enum to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Enum(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QmlIR::Enum: a plain Python object standing in front
  of one C++ QmlIR::Enum.

  C++ hands a QmlIR::Enum around as a copy, so every C++ QmlIR::Enum behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QmlIR::Enum that has a ritual and that Python can
  call so far, 1 name in all: 'enumValueCount'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QmlIR::Enum that Python
  can read are attributes, 3 in all: 'nameIndex', 'location', 'next'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QmlIR::Enum::~Enum()': the destructor: Python removes its C++
    QmlIR::Enum by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 2 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QmlIR::Enum is created at the first use, not by
    'QmlIR::Enum(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QmlIR::Enum back gives a copy the ritual made for
    Python, in a new cute QmlIR::Enum.
  - Each name of Qt's QmlIR::Enum that has no cute function yet,
    'enumValuesBegin', 'enumValuesEnd', holds a function that raises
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
  __qt_class__ = 'QmlIR::Enum'

  #  Qt's '~QmlIR::Enum()'. Naming it makes this a value class: Python owns
  #  every C++ QmlIR::Enum behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN5QmlIR4EnumD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlIR::Enum, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  nameIndex = Field()
  location = Field()
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nameIndex.GET
  def _getNameIndex(self) -> int:
    """
    Reads Qt's data member 'int QmlIR::Enum::nameIndex'.
    """
    #  reads the data member int QmlIR::Enum::nameIndex
    return self.uglySide.call('ritual_get_5QmlIR4Enum9nameIndex')

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QmlIR::Enum::location' in place: what it gives stands for the member
    itself, and a change made through it changes this QmlIR::Enum. It keeps
    this object alive while it is held.
    """
    #  reads the data member QV4::CompiledData::Location
    #      QmlIR::Enum::location
    address = self.uglySide.call('ritual_get_5QmlIR4Enum8location')
    return QV4.CompiledData.Location._cuteInside(address, self)

  @next.GET
  def _getNext(self) -> Optional[Enum]:
    """
    Reads Qt's data member 'QmlIR::Enum * QmlIR::Enum::next'.
    """
    #  reads the data member Enum * QmlIR::Enum::next
    address = self.uglySide.call('ritual_get_5QmlIR4Enum4next')
    return Enum._cuteAt(address)

  def enumValueCount(self) -> int:
    """
    Calls Qt's 'int QmlIR::Enum::enumValueCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-enum.html#enumValueCount
    """
    #  int QmlIR::Enum::enumValueCount() const
    return self.uglySide.call('ritual_ZNK5QmlIR4Enum14enumValueCountEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nameIndex.SET
  def _setNameIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QmlIR::Enum::nameIndex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nameIndex', value, int)
    #  writes the data member int QmlIR::Enum::nameIndex
    self.uglySide.call('ritual_set_5QmlIR4Enum9nameIndex', value)

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QmlIR::Enum::location'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member QV4::CompiledData::Location
    #      QmlIR::Enum::location
    self.uglySide.call(
        'ritual_set_5QmlIR4Enum8location', self._valueOf(value),
    )

  @next.SET
  def _setNext(self, value: Enum) -> None:
    """
    Writes Qt's data member 'QmlIR::Enum * QmlIR::Enum::next'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Enum, NoneType)):
      raise TypeException('next', value, Enum, NoneType)
    #  writes the data member Enum * QmlIR::Enum::next
    self.uglySide.call('ritual_set_5QmlIR4Enum4next', self._addressOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Enum:
    """
    Gives a new QmlIR::Enum made by Qt's copy constructor: a C++ QmlIR::Enum
    of its own, which Python owns, holding what this one holds.
    """
    return Enum(self)

  def __deepcopy__(self, memo: dict) -> Enum:
    """As '__copy__': C++ copies a QmlIR::Enum whole."""
    return Enum(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Enum::Enum()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-enum.html#Enum
    """
    #  QmlIR::Enum::Enum()
    self._noteCreation(Enum, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR4EnumC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Enum) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Enum::Enum(const QmlIR::Enum
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-enum.html#Enum

    Parameters
    ----------

    other : Enum
      Passed on as a value: Qt reads the C++ QmlIR::Enum, which stays
      Python's own.
    """
    #  QmlIR::Enum::Enum(const QmlIR::Enum &other)
    self._noteCreation(Enum, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR4EnumC1ERKS0_', self._valueOf(other),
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

  @staticmethod
  def enumValuesBegin(*__, **_) -> Never:
    """
    Qt's 'PoolList<EnumValue>::Iterator QmlIR::Enum::enumValuesBegin()
    const': the compiler refuses its ritual as it would be written here: no
    template named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Enum.enumValuesBegin' has no cute function yet. Qt's "
        "'PoolList<EnumValue>::Iterator QmlIR::Enum::enumValuesBegin() "
        "const': the compiler refuses its ritual as it would be written "
        "here: no template named 'PoolList'; did you mean "
        "'QmlIR::PoolList'?.")

  @staticmethod
  def enumValuesEnd(*__, **_) -> Never:
    """
    Qt's 'PoolList<EnumValue>::Iterator QmlIR::Enum::enumValuesEnd() const':
    the compiler refuses its ritual as it would be written here: no template
    named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Enum.enumValuesEnd' has no cute function yet. Qt's "
        "'PoolList<EnumValue>::Iterator QmlIR::Enum::enumValuesEnd() "
        "const': the compiler refuses its ritual as it would be written "
        "here: no template named 'PoolList'; did you mean "
        "'QmlIR::PoolList'?.")
