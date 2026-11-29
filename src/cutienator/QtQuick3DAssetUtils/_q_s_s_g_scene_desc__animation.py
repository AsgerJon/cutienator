"""
QSSGSceneDesc::Animation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::Animation to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMetaType

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Animation(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGSceneDesc::Animation: a plain Python object
  standing in front of one C++ QSSGSceneDesc::Animation.

  C++ hands a QSSGSceneDesc::Animation around as a copy, so every C++
  QSSGSceneDesc::Animation behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGSceneDesc::Animation yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGSceneDesc::Animation that Python can read are attributes, 4 in all:
  'channels', 'length', 'framesPerSecond', 'name'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::Animation::~Animation()': the destructor: Python
    removes its C++ QSSGSceneDesc::Animation by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::Animation is created at the first use, not by
    'QSSGSceneDesc::Animation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::Animation back gives a copy the ritual
    made for Python, in a new cute QSSGSceneDesc::Animation.
  """

  #  The classes Qt writes inside QSSGSceneDesc::Animation, each a class in
  #  here as in C++.

  class Channel(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGSceneDesc::Animation::Channel: a plain Python
    object standing in front of one C++ QSSGSceneDesc::Animation::Channel.

    C++ hands a QSSGSceneDesc::Animation::Channel around as a copy, so every
    C++ QSSGSceneDesc::Animation::Channel behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSSGSceneDesc::Animation::Channel yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGSceneDesc::Animation::Channel that Python can read are attributes, 3
    in all: 'target', 'targetType', 'targetProperty'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGSceneDesc::Animation::Channel::~Channel()': the destructor:
      Python removes its C++ QSSGSceneDesc::Animation::Channel by it, and has
      no other use for it.
    - Qt's 'reads the data member Keys
      QSSGSceneDesc::Animation::Channel::keys': a list of
      'QSSGSceneDesc::Animation::KeyPosition': names
      'QSSGSceneDesc::Animation::KeyPosition', which stands beside this class
      inside 'QSSGSceneDesc::Animation' and cannot be named from here.

    What to expect
    --------------

    - The C++ QSSGSceneDesc::Animation::Channel is created at the first use,
      not by 'QSSGSceneDesc::Animation::Channel(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGSceneDesc::Animation::Channel back gives a copy
      the ritual made for Python, in a new cute
      QSSGSceneDesc::Animation::Channel.
    """

    #  The enums Qt writes inside QSSGSceneDesc::Animation::Channel, each a
    #  class in here as in C++, and the names Qt has for the combinations of
    #  its flags enums.

    class TargetProperty(CuteNum, scoped=True):
      """
      The enum 'QSSGSceneDesc::Animation::Channel::TargetProperty' of Qt,
      with the 5 names Qt gives in it. C++ keeps these names inside the enum,
      so the class that holds the enum does not have them.
      """

      Unknown = Kee[int](0)
      Position = Kee[int](1)
      Rotation = Kee[int](2)
      Scale = Kee[int](3)
      Weight = Kee[int](4)

    class TargetType(CuteNum, scoped=True):
      """
      The enum 'QSSGSceneDesc::Animation::Channel::TargetType' of Qt, with
      the 1 names Qt gives in it. C++ keeps these names inside the enum, so
      the class that holds the enum does not have them.
      """

      Property = Kee[int](0)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGSceneDesc::Animation::Channel'

    #  Qt's '~QSSGSceneDesc::Animation::Channel()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGSceneDesc::Animation::Channel
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc9Animation7ChannelD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGSceneDesc::Animation::Channel, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    target = Field()
    targetType = Field()
    targetProperty = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @target.GET
    def _getTarget(self) -> Optional[QSSGSceneDesc.Node]:
      """
      Reads Qt's data member 'QSSGSceneDesc::Node *
      QSSGSceneDesc::Animation::Channel::target'.
      """
      #  reads the data member Node *
      #      QSSGSceneDesc::Animation::Channel::target
      address = self.uglySide.call(
          'ritual_get_13QSSGSceneDesc9Animation7Channel6target',
      )
      return QSSGSceneDesc.Node._cuteAt(address)

    @targetType.GET
    def _getTargetType(self) -> TargetType:
      """
      Reads Qt's data member 'QSSGSceneDesc::Animation::Channel::TargetType
      QSSGSceneDesc::Animation::Channel::targetType'.
      """
      #  reads the data member TargetType
      #      QSSGSceneDesc::Animation::Channel::targetType
      return Animation.Channel.TargetType(self.uglySide.call(
          'ritual_get_13QSSGSceneDesc9Animation7Channel10targetType',
      ))

    @targetProperty.GET
    def _getTargetProperty(self) -> TargetProperty:
      """
      Reads Qt's data member
      'QSSGSceneDesc::Animation::Channel::TargetProperty
      QSSGSceneDesc::Animation::Channel::targetProperty'.
      """
      #  reads the data member TargetProperty
      #      QSSGSceneDesc::Animation::Channel::targetProperty
      return Animation.Channel.TargetProperty(self.uglySide.call(
          'ritual_get_13QSSGSceneDesc9Animation7Channel14targetProperty',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @target.SET
    def _setTarget(self, value: QSSGSceneDesc.Node) -> None:
      """
      Writes Qt's data member 'QSSGSceneDesc::Node *
      QSSGSceneDesc::Animation::Channel::target'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QSSGSceneDesc.Node, NoneType)):
        raise TypeException('target', value, QSSGSceneDesc.Node, NoneType)
      #  writes the data member Node *
      #      QSSGSceneDesc::Animation::Channel::target
      self.uglySide.call(
          'ritual_set_13QSSGSceneDesc9Animation7Channel6target',
          self._addressOf(value),
      )

    @targetType.SET
    def _setTargetType(self, value: TargetType) -> None:
      """
      Writes Qt's data member 'QSSGSceneDesc::Animation::Channel::TargetType
      QSSGSceneDesc::Animation::Channel::targetType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Animation.Channel.TargetType):
        raise TypeException(
            'targetType', value, Animation.Channel.TargetType)
      #  writes the data member TargetType
      #      QSSGSceneDesc::Animation::Channel::targetType
      self.uglySide.call(
          'ritual_set_13QSSGSceneDesc9Animation7Channel10targetType',
          value.value,
      )

    @targetProperty.SET
    def _setTargetProperty(self, value: TargetProperty) -> None:
      """
      Writes Qt's data member
      'QSSGSceneDesc::Animation::Channel::TargetProperty
      QSSGSceneDesc::Animation::Channel::targetProperty'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Animation.Channel.TargetProperty):
        raise TypeException(
            'targetProperty', value, Animation.Channel.TargetProperty)
      #  writes the data member TargetProperty
      #      QSSGSceneDesc::Animation::Channel::targetProperty
      self.uglySide.call(
          'ritual_set_13QSSGSceneDesc9Animation7Channel14targetProperty',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Channel:
      """
      Gives a new QSSGSceneDesc::Animation::Channel made by Qt's copy
      constructor: a C++ QSSGSceneDesc::Animation::Channel of its own, which
      Python owns, holding what this one holds.
      """
      return Animation.Channel(self)

    def __deepcopy__(self, memo: dict) -> Channel:
      """As '__copy__': C++ copies a QSSGSceneDesc::Animation::Channel whole."""
      return Animation.Channel(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGSceneDesc::Animation::Channel::Channel()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgscenedesc-animation-channel.html#Channel
      """
      #  QSSGSceneDesc::Animation::Channel::Channel()
      self._noteCreation(Animation.Channel, lambda: Rituals.call(
          'ritual_ZN13QSSGSceneDesc9Animation7ChannelC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Animation.Channel) -> None:
      """
      Notes what was given, for Qt's
      'QSSGSceneDesc::Animation::Channel::Channel(const
      QSSGSceneDesc::Animation::Channel &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgscenedesc-animation-channel.html#Channel

      Parameters
      ----------

      other : Animation.Channel
        Passed on as a value: Qt reads the C++
        QSSGSceneDesc::Animation::Channel, which stays Python's own.
      """
      #  QSSGSceneDesc::Animation::Channel::Channel(const
      #      QSSGSceneDesc::Animation::Channel &other)
      self._noteCreation(Animation.Channel, lambda: Rituals.call(
          'ritual_ZN13QSSGSceneDesc9Animation7ChannelC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class KeyPosition(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGSceneDesc::Animation::KeyPosition: a plain
    Python object standing in front of one C++
    QSSGSceneDesc::Animation::KeyPosition.

    C++ hands a QSSGSceneDesc::Animation::KeyPosition around as a copy, so
    every C++ QSSGSceneDesc::Animation::KeyPosition behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSSGSceneDesc::Animation::KeyPosition that has a
    ritual and that Python can call so far, 4 names in all: 'getValueType',
    'getKeyType', 'getValue', 'getValueQMetaType'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGSceneDesc::Animation::KeyPosition that Python can read are
    attributes, 3 in all: 'value', 'time', 'flag'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGSceneDesc::Animation::KeyPosition::~KeyPosition()': the
      destructor: Python removes its C++
      QSSGSceneDesc::Animation::KeyPosition by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QSSGSceneDesc::Animation::KeyPosition is created at the first
      use, not by 'QSSGSceneDesc::Animation::KeyPosition(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGSceneDesc::Animation::KeyPosition back gives a
      copy the ritual made for Python, in a new cute
      QSSGSceneDesc::Animation::KeyPosition.
    """

    #  The enums Qt writes inside QSSGSceneDesc::Animation::KeyPosition, each
    #  a class in here as in C++, and the names Qt has for the combinations
    #  of its flags enums.

    class KeyType(CuteNum, scoped=True):
      """
      The enum 'QSSGSceneDesc::Animation::KeyPosition::KeyType' of Qt, with
      the 2 names Qt gives in it. C++ keeps these names inside the enum, so
      the class that holds the enum does not have them.
      """

      Frame = Kee[int](256)
      Time = Kee[int](512)

    class ValueType(CuteNum, scoped=True):
      """
      The enum 'QSSGSceneDesc::Animation::KeyPosition::ValueType' of Qt, with
      the 5 names Qt gives in it. C++ keeps these names inside the enum, so
      the class that holds the enum does not have them.
      """

      Number = Kee[int](0)
      Vec2 = Kee[int](1)
      Vec3 = Kee[int](2)
      Vec4 = Kee[int](3)
      Quaternion = Kee[int](4)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGSceneDesc::Animation::KeyPosition'

    #  Qt's '~QSSGSceneDesc::Animation::KeyPosition()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QSSGSceneDesc::Animation::KeyPosition behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc9Animation11KeyPositionD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGSceneDesc::Animation::KeyPosition, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    value = Field()
    time = Field()
    flag = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.GET
    def _getValue(self) -> QVector4D:
      """
      Reads Qt's data member 'QVector4D
      QSSGSceneDesc::Animation::KeyPosition::value' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGSceneDesc::Animation::KeyPosition. It keeps this object alive while
      it is held.
      """
      #  reads the data member QVector4D
      #      QSSGSceneDesc::Animation::KeyPosition::value
      address = self.uglySide.call(
          'ritual_get_13QSSGSceneDesc9Animation11KeyPosition5value',
      )
      from ..QtGui import QVector4D
      return QVector4D._cuteInside(address, self)

    @time.GET
    def _getTime(self) -> float:
      """
      Reads Qt's data member 'float
      QSSGSceneDesc::Animation::KeyPosition::time'.
      """
      #  reads the data member float
      #      QSSGSceneDesc::Animation::KeyPosition::time
      return self.uglySide.call(
          'ritual_get_13QSSGSceneDesc9Animation11KeyPosition4time',
      )

    @flag.GET
    def _getFlag(self) -> int:
      """
      Reads Qt's data member 'quint16
      QSSGSceneDesc::Animation::KeyPosition::flag'.
      """
      #  reads the data member quint16
      #      QSSGSceneDesc::Animation::KeyPosition::flag
      return self.uglySide.call(
          'ritual_get_13QSSGSceneDesc9Animation11KeyPosition4flag',
      )

    def getValueType(self) -> ValueType:
      """
      Calls Qt's 'ValueType
      QSSGSceneDesc::Animation::KeyPosition::getValueType() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgscenedesc-animation-keyposition.html

      Returns
      -------

      ValueType
        The member standing for the number Qt gave back. For a number Qt
        gives no name it is the member without a name that
        'ValueType(number)' gives.
      """
      #  ValueType QSSGSceneDesc::Animation::KeyPosition::getValueType()
      #      const
      return Animation.KeyPosition.ValueType(self.uglySide.call(
          'ritual_ZNK13QSSGSceneDesc9Animation11KeyPosition12getValueTypeEv',
      ))

    def getKeyType(self) -> KeyType:
      """
      Calls Qt's 'KeyType QSSGSceneDesc::Animation::KeyPosition::getKeyType()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgscenedesc-animation-keyposition.html

      Returns
      -------

      KeyType
        The member standing for the number Qt gave back. For a number Qt
        gives no name it is the member without a name that 'KeyType(number)'
        gives.
      """
      #  KeyType QSSGSceneDesc::Animation::KeyPosition::getKeyType() const
      return Animation.KeyPosition.KeyType(self.uglySide.call(
          'ritual_ZNK13QSSGSceneDesc9Animation11KeyPosition10getKeyTypeEv',
      ))

    def getValue(self) -> QVariant:
      """
      Calls Qt's 'QVariant QSSGSceneDesc::Animation::KeyPosition::getValue()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgscenedesc-animation-keyposition.html

      Returns
      -------

      QVariant
        A new cute QVariant around the copy Qt gave back. Python owns it.
      """
      #  QVariant QSSGSceneDesc::Animation::KeyPosition::getValue() const
      address = self.uglySide.call(
          'ritual_ZNK13QSSGSceneDesc9Animation11KeyPosition8getValueEv',
      )
      from ..QtCore import QVariant
      return QVariant._cuteOwning(address)

    def getValueQMetaType(self) -> QMetaType.Type:
      """
      Calls Qt's 'QMetaType::Type
      QSSGSceneDesc::Animation::KeyPosition::getValueQMetaType() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgscenedesc-animation-keyposition.html

      Returns
      -------

      QMetaType.Type
        The member standing for the number Qt gave back. For a number Qt
        gives no name it is the member without a name that
        'QMetaType.Type(number)' gives.
      """
      #  QMetaType::Type
      #      QSSGSceneDesc::Animation::KeyPosition::getValueQMetaType() const
      return QMetaType.Type(self.uglySide.call(
          'ritual_ZNK13QSSGSceneDesc9Animation11KeyPosition17getValueQMetaT'
          'ypeEv',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.SET
    def _setValue(self, value: QVector4D) -> None:
      """
      Writes Qt's data member 'QVector4D
      QSSGSceneDesc::Animation::KeyPosition::value'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector4D
      if not isinstance(value, QVector4D):
        raise TypeException('value', value, QVector4D)
      #  writes the data member QVector4D
      #      QSSGSceneDesc::Animation::KeyPosition::value
      self.uglySide.call(
          'ritual_set_13QSSGSceneDesc9Animation11KeyPosition5value',
          self._valueOf(value),
      )

    @time.SET
    def _setTime(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSSGSceneDesc::Animation::KeyPosition::time'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('time', value, int, float)
      #  writes the data member float
      #      QSSGSceneDesc::Animation::KeyPosition::time
      self.uglySide.call(
          'ritual_set_13QSSGSceneDesc9Animation11KeyPosition4time', value,
      )

    @flag.SET
    def _setFlag(self, value: int) -> None:
      """
      Writes Qt's data member 'quint16
      QSSGSceneDesc::Animation::KeyPosition::flag'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('flag', value, int)
      #  writes the data member quint16
      #      QSSGSceneDesc::Animation::KeyPosition::flag
      self.uglySide.call(
          'ritual_set_13QSSGSceneDesc9Animation11KeyPosition4flag', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> KeyPosition:
      """
      Gives a new QSSGSceneDesc::Animation::KeyPosition made by Qt's copy
      constructor: a C++ QSSGSceneDesc::Animation::KeyPosition of its own,
      which Python owns, holding what this one holds.
      """
      return Animation.KeyPosition(self)

    def __deepcopy__(self, memo: dict) -> KeyPosition:
      """As '__copy__': C++ copies a QSSGSceneDesc::Animation::KeyPosition whole."""
      return Animation.KeyPosition(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGSceneDesc::Animation::KeyPosition::KeyPosition()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgscenedesc-animation-keyposition.html
      """
      #  QSSGSceneDesc::Animation::KeyPosition::KeyPosition()
      self._noteCreation(Animation.KeyPosition, lambda: Rituals.call(
          'ritual_ZN13QSSGSceneDesc9Animation11KeyPositionC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Animation.KeyPosition) -> None:
      """
      Notes what was given, for Qt's
      'QSSGSceneDesc::Animation::KeyPosition::KeyPosition(const
      QSSGSceneDesc::Animation::KeyPosition &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgscenedesc-animation-keyposition.html

      Parameters
      ----------

      other : Animation.KeyPosition
        Passed on as a value: Qt reads the C++
        QSSGSceneDesc::Animation::KeyPosition, which stays Python's own.
      """
      #  QSSGSceneDesc::Animation::KeyPosition::KeyPosition(const
      #      QSSGSceneDesc::Animation::KeyPosition &other)
      self._noteCreation(Animation.KeyPosition, lambda: Rituals.call(
          'ritual_ZN13QSSGSceneDesc9Animation11KeyPositionC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::Animation'

  #  Qt's '~QSSGSceneDesc::Animation()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSceneDesc::Animation behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc9AnimationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSceneDesc::Animation, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  channels = Field()
  length = Field()
  framesPerSecond = Field()
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @channels.GET
  def _getChannels(self) -> QList[Channel]:
    """
    Reads Qt's data member 'QSSGSceneDesc::Animation::Channels
    QSSGSceneDesc::Animation::channels' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGSceneDesc::Animation. It keeps this object alive while it is held.
    """
    #  reads the data member Channels QSSGSceneDesc::Animation::channels
    address = self.uglySide.call(
        'ritual_get_13QSSGSceneDesc9Animation8channels',
    )
    return QList[QSSGSceneDesc.Animation.Channel]._cuteInside(address, self)

  @length.GET
  def _getLength(self) -> float:
    """
    Reads Qt's data member 'float QSSGSceneDesc::Animation::length'.
    """
    #  reads the data member float QSSGSceneDesc::Animation::length
    return self.uglySide.call('ritual_get_13QSSGSceneDesc9Animation6length')

  @framesPerSecond.GET
  def _getFramesPerSecond(self) -> float:
    """
    Reads Qt's data member 'float QSSGSceneDesc::Animation::framesPerSecond'.
    """
    #  reads the data member float QSSGSceneDesc::Animation::framesPerSecond
    return self.uglySide.call(
        'ritual_get_13QSSGSceneDesc9Animation15framesPerSecond',
    )

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGSceneDesc::Animation::name' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGSceneDesc::Animation. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSSGSceneDesc::Animation::name
    address = self.uglySide.call('ritual_get_13QSSGSceneDesc9Animation4name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @channels.SET
  def _setChannels(self, value: QList[Channel]) -> None:
    """
    Writes Qt's data member 'QSSGSceneDesc::Animation::Channels
    QSSGSceneDesc::Animation::channels'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGSceneDesc.Animation.Channel](value)
    if not isinstance(value, QList[QSSGSceneDesc.Animation.Channel]):
      raise TypeException(
          'channels', value, QList[QSSGSceneDesc.Animation.Channel])
    #  writes the data member Channels QSSGSceneDesc::Animation::channels
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc9Animation8channels',
        self._valueOf(value),
    )

  @length.SET
  def _setLength(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGSceneDesc::Animation::length'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('length', value, int, float)
    #  writes the data member float QSSGSceneDesc::Animation::length
    self.uglySide.call('ritual_set_13QSSGSceneDesc9Animation6length', value)

  @framesPerSecond.SET
  def _setFramesPerSecond(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGSceneDesc::Animation::framesPerSecond'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('framesPerSecond', value, int, float)
    #  writes the data member float QSSGSceneDesc::Animation::framesPerSecond
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc9Animation15framesPerSecond', value,
    )

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGSceneDesc::Animation::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray QSSGSceneDesc::Animation::name
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc9Animation4name', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Animation:
    """
    Gives a new QSSGSceneDesc::Animation made by Qt's copy constructor: a C++
    QSSGSceneDesc::Animation of its own, which Python owns, holding what this
    one holds.
    """
    return Animation(self)

  def __deepcopy__(self, memo: dict) -> Animation:
    """As '__copy__': C++ copies a QSSGSceneDesc::Animation whole."""
    return Animation(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Animation::Animation()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-animation.html#Animation
    """
    #  QSSGSceneDesc::Animation::Animation()
    self._noteCreation(Animation, lambda: Rituals.call(
        'ritual_ZN13QSSGSceneDesc9AnimationC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Animation) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Animation::Animation(const
    QSSGSceneDesc::Animation &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-animation.html#Animation

    Parameters
    ----------

    other : Animation
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::Animation, which
      stays Python's own.
    """
    #  QSSGSceneDesc::Animation::Animation(const QSSGSceneDesc::Animation
    #      &other)
    self._noteCreation(Animation, lambda: Rituals.call(
        'ritual_ZN13QSSGSceneDesc9AnimationC1ERKS0_', self._valueOf(other),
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
