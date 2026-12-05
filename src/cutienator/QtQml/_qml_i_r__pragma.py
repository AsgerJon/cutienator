"""
QmlIR::Pragma binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QmlIR::Pragma to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class Pragma(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QmlIR::Pragma: a plain Python object standing in
  front of one C++ QmlIR::Pragma.

  C++ hands a QmlIR::Pragma around as a copy, so every C++ QmlIR::Pragma
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QmlIR::Pragma yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QmlIR::Pragma that Python
  can read are attributes, 2 in all: 'type', 'location'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QmlIR::Pragma::~Pragma()': the destructor: Python removes its C++
    QmlIR::Pragma by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QmlIR::Pragma is created at the first use, not by
    'QmlIR::Pragma(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QmlIR::Pragma back gives a copy the ritual made for
    Python, in a new cute QmlIR::Pragma.
  """

  #  The enums Qt writes inside QmlIR::Pragma, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ComponentBehaviorValue(CuteNum):
    """
    The enum 'QmlIR::Pragma::ComponentBehaviorValue' of Qt, with the 2 names
    Qt gives in it.
    """

    Unbound = Kee[int](0)
    Bound = Kee[int](1)

  class FunctionSignatureBehaviorValue(CuteNum):
    """
    The enum 'QmlIR::Pragma::FunctionSignatureBehaviorValue' of Qt, with the
    2 names Qt gives in it.
    """

    Ignored = Kee[int](0)
    Enforced = Kee[int](1)

  class ListPropertyAssignBehaviorValue(CuteNum):
    """
    The enum 'QmlIR::Pragma::ListPropertyAssignBehaviorValue' of Qt, with the
    3 names Qt gives in it.
    """

    Append = Kee[int](0)
    Replace = Kee[int](1)
    ReplaceIfNotDefault = Kee[int](2)

  class NativeMethodBehaviorValue(CuteNum):
    """
    The enum 'QmlIR::Pragma::NativeMethodBehaviorValue' of Qt, with the 2
    names Qt gives in it.
    """

    AcceptThisObject = Kee[int](0)
    RejectThisObject = Kee[int](1)

  class PragmaType(CuteNum):
    """
    The enum 'QmlIR::Pragma::PragmaType' of Qt, with the 8 names Qt gives in
    it.
    """

    Singleton = Kee[int](0)
    Strict = Kee[int](1)
    ListPropertyAssignBehavior = Kee[int](2)
    ComponentBehavior = Kee[int](3)
    FunctionSignatureBehavior = Kee[int](4)
    NativeMethodBehavior = Kee[int](5)
    ValueTypeBehavior = Kee[int](6)
    Translator = Kee[int](7)

  class ValueTypeBehaviorValue(CuteFlags):
    """
    The flags enum 'QmlIR::Pragma::ValueTypeBehaviorValue' of Qt, with the 3
    names Qt gives in it. Qt names the type of its combinations
    'QmlIR::Pragma::ValueTypeBehaviorValues'.
    """

    Copy = 0x1
    Addressable = 0x2
    Assertable = 0x4

  ValueTypeBehaviorValues = ValueTypeBehaviorValue

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlIR::Pragma'

  #  Qt's '~QmlIR::Pragma()'. Naming it makes this a value class: Python owns
  #  every C++ QmlIR::Pragma behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN5QmlIR6PragmaD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlIR::Pragma, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  type = Field()
  location = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> PragmaType:
    """
    Reads Qt's data member 'QmlIR::Pragma::PragmaType QmlIR::Pragma::type'.
    """
    #  reads the data member PragmaType QmlIR::Pragma::type
    return Pragma.PragmaType(self.uglySide.call(
        'ritual_get_5QmlIR6Pragma4type',
    ))

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QmlIR::Pragma::location' in place: what it gives stands for the member
    itself, and a change made through it changes this QmlIR::Pragma. It keeps
    this object alive while it is held.
    """
    #  reads the data member QV4::CompiledData::Location
    #      QmlIR::Pragma::location
    address = self.uglySide.call('ritual_get_5QmlIR6Pragma8location')
    return QV4.CompiledData.Location._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: PragmaType) -> None:
    """
    Writes Qt's data member 'QmlIR::Pragma::PragmaType QmlIR::Pragma::type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Pragma.PragmaType):
      raise TypeException('type', value, Pragma.PragmaType)
    #  writes the data member PragmaType QmlIR::Pragma::type
    self.uglySide.call('ritual_set_5QmlIR6Pragma4type', value.value)

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QmlIR::Pragma::location'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member QV4::CompiledData::Location
    #      QmlIR::Pragma::location
    self.uglySide.call(
        'ritual_set_5QmlIR6Pragma8location', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Pragma:
    """
    Gives a new QmlIR::Pragma made by Qt's copy constructor: a C++
    QmlIR::Pragma of its own, which Python owns, holding what this one holds.
    """
    return Pragma(self)

  def __deepcopy__(self, memo: dict) -> Pragma:
    """As '__copy__': C++ copies a QmlIR::Pragma whole."""
    return Pragma(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Pragma::Pragma()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-pragma.html#Pragma
    """
    #  QmlIR::Pragma::Pragma()
    self._noteCreation(Pragma, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR6PragmaC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Pragma) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Pragma::Pragma(const QmlIR::Pragma
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-pragma.html#Pragma

    Parameters
    ----------

    other : Pragma
      Passed on as a value: Qt reads the C++ QmlIR::Pragma, which stays
      Python's own.
    """
    #  QmlIR::Pragma::Pragma(const QmlIR::Pragma &other)
    self._noteCreation(Pragma, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR6PragmaC1ERKS0_', self._valueOf(other),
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


#  Qt's 'QList<QmlIR::Pragma *>': the list of QmlIR::Pragma, which
#  'QList[Pragma]' gives. It is made here, so that there is one as soon as
#  there can be a QmlIR::Pragma.
QList.createSpecialization(
    Pragma, 'address',
    make='ritual_list_make_QmlIR__Pragma_ptr',
    add='ritual_list_add_QmlIR__Pragma_ptr',
    size='ritual_list_size_QmlIR__Pragma_ptr',
    at='ritual_list_at_QmlIR__Pragma_ptr',
    drop='ritual_list_drop_QmlIR__Pragma_ptr',
)
