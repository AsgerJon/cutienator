"""
QV4::CompiledData::Binding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::CompiledData::Binding to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals


class Binding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompiledData::Binding: a plain Python object
  standing in front of one C++ QV4::CompiledData::Binding.

  C++ hands a QV4::CompiledData::Binding around as a copy, so every C++
  QV4::CompiledData::Binding behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QV4::CompiledData::Binding that has a ritual and
  that Python can call so far, 19 names in all: 'clearFlags', 'setFlag',
  'hasFlag', 'flags', 'setType', 'type', 'hasSignalHandlerBindingFlag',
  'isValueBinding', 'isValueBindingNoAlias', 'isValueBindingToAlias',
  'isSignalHandler', 'isAttachedProperty', 'isGroupProperty',
  'isFunctionExpression', 'escapedString', 'isTranslationBinding',
  'evaluatesToString', 'isNumberBinding', 'valueAsBoolean'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::CompiledData::Binding that Python can read are attributes, 2 in all:
  'location', 'valueLocation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CompiledData::Binding::~Binding()': the destructor: Python
    removes its C++ QV4::CompiledData::Binding by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QV4::CompiledData::Binding is created at the first use, not by
    'QV4::CompiledData::Binding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompiledData::Binding back gives a copy the
    ritual made for Python, in a new cute QV4::CompiledData::Binding.
  """

  #  The enums Qt writes inside QV4::CompiledData::Binding, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Flag(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QV4::CompiledData::Binding::Flag' of Qt, with the 11
    names Qt gives in it. Qt names the type of its combinations
    'QV4::CompiledData::Binding::Flags'.
    """

    IsSignalHandlerExpression = 0x1
    IsSignalHandlerObject = 0x2
    IsOnAssignment = 0x4
    InitializerForReadOnlyDeclaration = 0x8
    IsResolvedEnum = 0x10
    IsListItem = 0x20
    IsBindingToAlias = 0x40
    IsDeferredBinding = 0x80
    IsCustomParserBinding = 0x100
    IsFunctionExpression = 0x200
    IsPropertyObserver = 0x400

  Flags = Flag

  class Type(CuteNum):
    """
    The enum 'QV4::CompiledData::Binding::Type' of Qt, with the 11 names Qt
    gives in it.
    """

    Type_Invalid = Kee[int](0)
    Type_Boolean = Kee[int](1)
    Type_Number = Kee[int](2)
    Type_String = Kee[int](3)
    Type_Null = Kee[int](4)
    Type_Translation = Kee[int](5)
    Type_TranslationById = Kee[int](6)
    Type_Script = Kee[int](7)
    Type_Object = Kee[int](8)
    Type_AttachedProperty = Kee[int](9)
    Type_GroupProperty = Kee[int](10)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def escapedString(string: str) -> str:
    """
    Calls Qt's 'QString QV4::CompiledData::Binding::escapedString(const
    QString &string)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#escapedString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::CompiledData::Binding::escapedString(const QString
    #      &string)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV412CompiledData7Binding13escapedStringERK7QString',
        string,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompiledData::Binding'

  #  Qt's '~QV4::CompiledData::Binding()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::CompiledData::Binding behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV412CompiledData7BindingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::CompiledData::Binding, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  location = Field()
  valueLocation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::Binding::location' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::CompiledData::Binding. It keeps this object alive while it is held.
    """
    #  reads the data member Location QV4::CompiledData::Binding::location
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData7Binding8location',
    )
    return QV4.CompiledData.Location._cuteInside(address, self)

  @valueLocation.GET
  def _getValueLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::Binding::valueLocation' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::CompiledData::Binding. It keeps this object alive while it is held.
    """
    #  reads the data member Location
    #      QV4::CompiledData::Binding::valueLocation
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData7Binding13valueLocation',
    )
    return QV4.CompiledData.Location._cuteInside(address, self)

  @overload(Flag)
  def hasFlag(self, flag: Flag) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::Binding::hasFlag(Flag flag) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#hasFlag

    Parameters
    ----------

    flag : Flag
      Passed on as its number.
    """
    #  bool QV4::CompiledData::Binding::hasFlag(Flag flag) const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding7hasFlagENS1_4FlagE',
        flag.value,
    )

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QV4::CompiledData::Binding::flags() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#flags

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QV4::CompiledData::Binding::flags() const
    return Binding.Flags(self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding5flagsEv',
    ))

  def type(self) -> Type:
    """
    Calls Qt's 'Type QV4::CompiledData::Binding::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compileddata-binding.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QV4::CompiledData::Binding::type() const
    return Binding.Type(self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding4typeEv',
    ))

  def hasSignalHandlerBindingFlag(self) -> bool:
    """
    Calls Qt's 'bool
    QV4::CompiledData::Binding::hasSignalHandlerBindingFlag() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html
    """
    #  bool QV4::CompiledData::Binding::hasSignalHandlerBindingFlag() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding27hasSignalHandlerBindingFlagE'
        'v',
    )

  def isValueBinding(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::Binding::isValueBinding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#isValueBinding
    """
    #  bool QV4::CompiledData::Binding::isValueBinding() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding14isValueBindingEv',
    )

  def isValueBindingNoAlias(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::Binding::isValueBindingNoAlias()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html
    """
    #  bool QV4::CompiledData::Binding::isValueBindingNoAlias() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding21isValueBindingNoAliasEv',
    )

  def isValueBindingToAlias(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::Binding::isValueBindingToAlias()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html
    """
    #  bool QV4::CompiledData::Binding::isValueBindingToAlias() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding21isValueBindingToAliasEv',
    )

  def isSignalHandler(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::Binding::isSignalHandler() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#isSignalHandler
    """
    #  bool QV4::CompiledData::Binding::isSignalHandler() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding15isSignalHandlerEv',
    )

  def isAttachedProperty(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::Binding::isAttachedProperty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#isAttachedProperty
    """
    #  bool QV4::CompiledData::Binding::isAttachedProperty() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding18isAttachedPropertyEv',
    )

  def isGroupProperty(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::Binding::isGroupProperty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#isGroupProperty
    """
    #  bool QV4::CompiledData::Binding::isGroupProperty() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding15isGroupPropertyEv',
    )

  def isFunctionExpression(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::Binding::isFunctionExpression()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#isFunctionExpression
    """
    #  bool QV4::CompiledData::Binding::isFunctionExpression() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding20isFunctionExpressionEv',
    )

  def isTranslationBinding(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::Binding::isTranslationBinding()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#isTranslationBinding
    """
    #  bool QV4::CompiledData::Binding::isTranslationBinding() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding20isTranslationBindingEv',
    )

  def evaluatesToString(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::Binding::evaluatesToString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#evaluatesToString
    """
    #  bool QV4::CompiledData::Binding::evaluatesToString() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding17evaluatesToStringEv',
    )

  def isNumberBinding(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::Binding::isNumberBinding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#isNumberBinding
    """
    #  bool QV4::CompiledData::Binding::isNumberBinding() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding15isNumberBindingEv',
    )

  def valueAsBoolean(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::Binding::valueAsBoolean() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#valueAsBoolean
    """
    #  bool QV4::CompiledData::Binding::valueAsBoolean() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData7Binding14valueAsBooleanEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::Binding::location'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member Location QV4::CompiledData::Binding::location
    self.uglySide.call(
        'ritual_set_3QV412CompiledData7Binding8location',
        self._valueOf(value),
    )

  @valueLocation.SET
  def _setValueLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::Binding::valueLocation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('valueLocation', value, QV4.CompiledData.Location)
    #  writes the data member Location
    #      QV4::CompiledData::Binding::valueLocation
    self.uglySide.call(
        'ritual_set_3QV412CompiledData7Binding13valueLocation',
        self._valueOf(value),
    )

  @overload(Flag)
  def setFlag(self, flag: Flag) -> None:
    """
    Calls Qt's 'void QV4::CompiledData::Binding::setFlag(Flag flag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#setFlag

    Parameters
    ----------

    flag : Flag
      Passed on as its number.
    """
    #  void QV4::CompiledData::Binding::setFlag(Flag flag)
    self.uglySide.call(
        'ritual_ZN3QV412CompiledData7Binding7setFlagENS1_4FlagE', flag.value,
    )

  @overload(Type)
  def setType(self, type: Type) -> None:
    """
    Calls Qt's 'void QV4::CompiledData::Binding::setType(Type type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#setType

    Parameters
    ----------

    type : Type
      Passed on as its number.
    """
    #  void QV4::CompiledData::Binding::setType(Type type)
    self.uglySide.call(
        'ritual_ZN3QV412CompiledData7Binding7setTypeENS1_4TypeE', type.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Binding:
    """
    Gives a new QV4::CompiledData::Binding made by Qt's copy constructor: a
    C++ QV4::CompiledData::Binding of its own, which Python owns, holding
    what this one holds.
    """
    return Binding(self)

  def __deepcopy__(self, memo: dict) -> Binding:
    """As '__copy__': C++ copies a QV4::CompiledData::Binding whole."""
    return Binding(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::CompiledData::Binding::Binding()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#Binding
    """
    #  QV4::CompiledData::Binding::Binding()
    self._noteCreation(Binding, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData7BindingC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Binding) -> None:
    """
    Notes what was given, for Qt's 'QV4::CompiledData::Binding::Binding(const
    QV4::CompiledData::Binding &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#Binding

    Parameters
    ----------

    other : Binding
      Passed on as a value: Qt reads the C++ QV4::CompiledData::Binding,
      which stays Python's own.
    """
    #  QV4::CompiledData::Binding::Binding(const QV4::CompiledData::Binding
    #      &other)
    self._noteCreation(Binding, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData7BindingC1ERKS1_',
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

  def clearFlags(self) -> None:
    """
    Calls Qt's 'void QV4::CompiledData::Binding::clearFlags()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-binding.html#clearFlags
    """
    #  void QV4::CompiledData::Binding::clearFlags()
    self.uglySide.call('ritual_ZN3QV412CompiledData7Binding10clearFlagsEv')
