"""
QSSGRenderEffect binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendereffect_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderEffect to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick3DUtils import QSSGRenderShaderValue, QSSGRenderTextureCoordOp
from ..QtQuick3DUtils import QSSGRenderTextureFilterOp
from ..QtQuick3DUtils import QSSGRenderTextureTypeValue
from ..QtQuick3DUtils import QSSGRenderTextureFormat
from . import QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QVariant
  from . import QSSGRenderContextInterface, QSSGRenderLayer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderLayer = WAIT['QSSGRenderLayer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderEffect(QSSGRenderGraphObject):
  """
  The cute side of Qt's QSSGRenderEffect: a plain Python object standing in
  front of one C++ QSSGRenderEffect.

  It is built on the cute 'QSSGRenderGraphObject', as Qt's QSSGRenderEffect
  is built on Qt's QSSGRenderGraphObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderEffect that has a ritual and that Python
  can call so far, 7 names in all: 'finalizeShaders', 'markDirty',
  'clearDirty', 'isDirty', 'setFlag', 'testFlag', 'resetCommands'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGRenderEffect that Python can read are attributes, 9 in all:
  'textureProperties', 'properties', 'm_nextEffect', 'commands', 'className',
  'flags', 'incompleteBuildTimeObject', 'outputFormat', 'debugObjectName';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderEffect::~QSSGRenderEffect()': the destructor: Python
    never removes a C++ QSSGRenderEffect.

  What to expect
  --------------

  - The C++ QSSGRenderEffect is created at the first use, not by
    'QSSGRenderEffect(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderEffect.
  """

  #  The enums Qt writes inside QSSGRenderEffect, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Flags(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderEffect::Flags' of Qt, with the 7 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Dirty = Kee[int](1)
    UsesDepthTexture = Kee[int](2)
    UsesProjectionMatrix = Kee[int](4)
    UsesInverseProjectionMatrix = Kee[int](8)
    UsesViewMatrix = Kee[int](16)
    UsesNormalTexture = Kee[int](32)
    UsesMotionVectorTexture = Kee[int](64)

  #  The classes Qt writes inside QSSGRenderEffect, each a class in here as
  #  in C++.

  class Property(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderEffect::Property: a plain Python object
    standing in front of one C++ QSSGRenderEffect::Property.

    C++ hands a QSSGRenderEffect::Property around as a copy, so every C++
    QSSGRenderEffect::Property behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGRenderEffect::Property yet. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QSSGRenderEffect::Property that Python can read are attributes, 5 in all:
    'name', 'typeName', 'value', 'shaderDataType', 'pid'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderEffect::Property::~Property()': the destructor: Python
      removes its C++ QSSGRenderEffect::Property by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGRenderEffect::Property is created at the first use, not by
      'QSSGRenderEffect::Property(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderEffect::Property back gives a copy the
      ritual made for Python, in a new cute QSSGRenderEffect::Property.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QByteArray = WAIT['QByteArray']
      QVariant = WAIT['QVariant']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderEffect::Property'

    #  Qt's '~QSSGRenderEffect::Property()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGRenderEffect::Property behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QSSGRenderEffect8PropertyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderEffect::Property, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    typeName = Field()
    value = Field()
    shaderDataType = Field()
    pid = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QSSGRenderEffect::Property::name' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderEffect::Property. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray QSSGRenderEffect::Property::name
      address = self.uglySide.call(
          'ritual_get_16QSSGRenderEffect8Property4name',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @typeName.GET
    def _getTypeName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGRenderEffect::Property::typeName' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSSGRenderEffect::Property. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      QSSGRenderEffect::Property::typeName
      address = self.uglySide.call(
          'ritual_get_16QSSGRenderEffect8Property8typeName',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @value.GET
    def _getValue(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant QSSGRenderEffect::Property::value' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderEffect::Property. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVariant QSSGRenderEffect::Property::value
      address = self.uglySide.call(
          'ritual_get_16QSSGRenderEffect8Property5value',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    @shaderDataType.GET
    def _getShaderDataType(self) -> QSSGRenderShaderValue.Type:
      """
      Reads Qt's data member 'QSSGRenderShaderValue::Type
      QSSGRenderEffect::Property::shaderDataType'.
      """
      #  reads the data member QSSGRenderShaderValue::Type
      #      QSSGRenderEffect::Property::shaderDataType
      return QSSGRenderShaderValue.Type(self.uglySide.call(
          'ritual_get_16QSSGRenderEffect8Property14shaderDataType',
      ))

    @pid.GET
    def _getPid(self) -> int:
      """
      Reads Qt's data member 'int QSSGRenderEffect::Property::pid'.
      """
      #  reads the data member int QSSGRenderEffect::Property::pid
      return self.uglySide.call('ritual_get_16QSSGRenderEffect8Property3pid')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray QSSGRenderEffect::Property::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray QSSGRenderEffect::Property::name
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect8Property4name',
          self._valueOf(value),
      )

    @typeName.SET
    def _setTypeName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGRenderEffect::Property::typeName'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('typeName', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGRenderEffect::Property::typeName
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect8Property8typeName',
          self._valueOf(value),
      )

    @value.SET
    def _setValue(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant QSSGRenderEffect::Property::value'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('value', value, QVariant)
      #  writes the data member QVariant QSSGRenderEffect::Property::value
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect8Property5value',
          self._valueOf(value),
      )

    @shaderDataType.SET
    def _setShaderDataType(self, value: QSSGRenderShaderValue.Type) -> None:
      """
      Writes Qt's data member 'QSSGRenderShaderValue::Type
      QSSGRenderEffect::Property::shaderDataType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderShaderValue.Type):
        raise TypeException(
            'shaderDataType', value, QSSGRenderShaderValue.Type)
      #  writes the data member QSSGRenderShaderValue::Type
      #      QSSGRenderEffect::Property::shaderDataType
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect8Property14shaderDataType',
          value.value,
      )

    @pid.SET
    def _setPid(self, value: int) -> None:
      """
      Writes Qt's data member 'int QSSGRenderEffect::Property::pid'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pid', value, int)
      #  writes the data member int QSSGRenderEffect::Property::pid
      self.uglySide.call('ritual_set_16QSSGRenderEffect8Property3pid', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Property:
      """
      Gives a new QSSGRenderEffect::Property made by Qt's copy constructor: a
      C++ QSSGRenderEffect::Property of its own, which Python owns, holding
      what this one holds.
      """
      return QSSGRenderEffect.Property(self)

    def __deepcopy__(self, memo: dict) -> Property:
      """As '__copy__': C++ copies a QSSGRenderEffect::Property whole."""
      return QSSGRenderEffect.Property(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderEffect::Property::Property()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendereffect-property.html#Property
      """
      #  QSSGRenderEffect::Property::Property()
      self._noteCreation(QSSGRenderEffect.Property, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender',
          'ritual_ZN16QSSGRenderEffect8PropertyC1Ev',
      ))

    @overload(QByteArray, QByteArray, QVariant, QSSGRenderShaderValue.Type)
    @overload(
        QByteArray, QByteArray, QVariant, QSSGRenderShaderValue.Type, int,
    )
    def __init__(
        self,
        name: QByteArray,
        typeName: QByteArray,
        value: QVariant,
        shaderDataType: QSSGRenderShaderValue.Type,
        pid: int = -1,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderEffect::Property::Property(const QByteArray &name, const
      QByteArray &typeName, const QVariant &value,
      QSSGRenderShaderValue::Type shaderDataType, int pid)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendereffect-property.html#Property

      Parameters
      ----------

      name : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.

      typeName : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.

      value : QVariant
        Passed on as a value: Qt reads the C++ QVariant, which stays Python's
        own.

      shaderDataType : QSSGRenderShaderValue.Type
        Passed on as its number.

      pid : int
        Passed on as it is. May be left out, as in Qt: it is then -1.
      """
      #  QSSGRenderEffect::Property::Property(const QByteArray &name, const
      #      QByteArray &typeName, const QVariant &value,
      #      QSSGRenderShaderValue::Type shaderDataType, int pid)
      self._noteCreation(QSSGRenderEffect.Property, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender',
          'ritual_ZN16QSSGRenderEffect8PropertyC1ERK10QByteArrayS3_RK8QVari'
          'antN21QSSGRenderShaderValue4TypeEi',
          self._valueOf(name), self._valueOf(typeName), self._valueOf(value),
          shaderDataType.value, pid,
      ))

    @overload(THIS)
    def __init__(self, other: QSSGRenderEffect.Property) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderEffect::Property::Property(const QSSGRenderEffect::Property
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendereffect-property.html#Property

      Parameters
      ----------

      other : QSSGRenderEffect.Property
        Passed on as a value: Qt reads the C++ QSSGRenderEffect::Property,
        which stays Python's own.
      """
      #  QSSGRenderEffect::Property::Property(const
      #      QSSGRenderEffect::Property &other)
      self._noteCreation(QSSGRenderEffect.Property, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender',
          'ritual_ZN16QSSGRenderEffect8PropertyC1ERKS0_',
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

  #  Qt's 'QList<QSSGRenderEffect::Property>': the list of
  #  QSSGRenderEffect::Property, which 'QList[Property]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QSSGRenderEffect::Property.
  QList.createSpecialization(
      Property, 'value',
      make='ritual_list_make_QSSGRenderEffect__Property',
      add='ritual_list_add_QSSGRenderEffect__Property',
      size='ritual_list_size_QSSGRenderEffect__Property',
      at='ritual_list_at_QSSGRenderEffect__Property',
      drop='ritual_list_drop_QSSGRenderEffect__Property',
  )

  class ShaderPrepPassData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderEffect::ShaderPrepPassData: a plain
    Python object standing in front of one C++
    QSSGRenderEffect::ShaderPrepPassData.

    C++ hands a QSSGRenderEffect::ShaderPrepPassData around as a copy, so
    every C++ QSSGRenderEffect::ShaderPrepPassData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRenderEffect::ShaderPrepPassData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRenderEffect::ShaderPrepPassData that Python can read are attributes,
    2 in all: 'shaderPathKeyPrefix', 'bindShaderCmdIndex'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderEffect::ShaderPrepPassData::~ShaderPrepPassData()': the
      destructor: Python removes its C++ QSSGRenderEffect::ShaderPrepPassData
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGRenderEffect::ShaderPrepPassData is created at the first
      use, not by 'QSSGRenderEffect::ShaderPrepPassData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderEffect::ShaderPrepPassData back gives a
      copy the ritual made for Python, in a new cute
      QSSGRenderEffect::ShaderPrepPassData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderEffect::ShaderPrepPassData'

    #  Qt's '~QSSGRenderEffect::ShaderPrepPassData()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QSSGRenderEffect::ShaderPrepPassData behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN16QSSGRenderEffect18ShaderPrepPassDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderEffect::ShaderPrepPassData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    shaderPathKeyPrefix = Field()
    bindShaderCmdIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @shaderPathKeyPrefix.GET
    def _getShaderPathKeyPrefix(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGRenderEffect::ShaderPrepPassData::shaderPathKeyPrefix' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QSSGRenderEffect::ShaderPrepPassData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QSSGRenderEffect::ShaderPrepPassData::shaderPathKeyPrefix
      address = self.uglySide.call(
          'ritual_get_16QSSGRenderEffect18ShaderPrepPassData19shaderPathKey'
          'Prefix',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @bindShaderCmdIndex.GET
    def _getBindShaderCmdIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRenderEffect::ShaderPrepPassData::bindShaderCmdIndex'.
      """
      #  reads the data member int
      #      QSSGRenderEffect::ShaderPrepPassData::bindShaderCmdIndex
      return self.uglySide.call(
          'ritual_get_16QSSGRenderEffect18ShaderPrepPassData18bindShaderCmd'
          'Index',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @shaderPathKeyPrefix.SET
    def _setShaderPathKeyPrefix(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGRenderEffect::ShaderPrepPassData::shaderPathKeyPrefix'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('shaderPathKeyPrefix', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGRenderEffect::ShaderPrepPassData::shaderPathKeyPrefix
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect18ShaderPrepPassData19shaderPathKey'
          'Prefix',
          self._valueOf(value),
      )

    @bindShaderCmdIndex.SET
    def _setBindShaderCmdIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRenderEffect::ShaderPrepPassData::bindShaderCmdIndex'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('bindShaderCmdIndex', value, int)
      #  writes the data member int
      #      QSSGRenderEffect::ShaderPrepPassData::bindShaderCmdIndex
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect18ShaderPrepPassData18bindShaderCmd'
          'Index',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ShaderPrepPassData:
      """
      Gives a new QSSGRenderEffect::ShaderPrepPassData made by Qt's copy
      constructor: a C++ QSSGRenderEffect::ShaderPrepPassData of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGRenderEffect.ShaderPrepPassData(self)

    def __deepcopy__(self, memo: dict) -> ShaderPrepPassData:
      """As '__copy__': C++ copies a QSSGRenderEffect::ShaderPrepPassData whole."""
      return QSSGRenderEffect.ShaderPrepPassData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderEffect::ShaderPrepPassData::ShaderPrepPassData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendereffect-shaderpreppassdata.html
      """
      #  QSSGRenderEffect::ShaderPrepPassData::ShaderPrepPassData()
      self._noteCreation(
          QSSGRenderEffect.ShaderPrepPassData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN16QSSGRenderEffect18ShaderPrepPassDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGRenderEffect.ShaderPrepPassData) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderEffect::ShaderPrepPassData::ShaderPrepPassData(const
      QSSGRenderEffect::ShaderPrepPassData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendereffect-shaderpreppassdata.html

      Parameters
      ----------

      other : QSSGRenderEffect.ShaderPrepPassData
        Passed on as a value: Qt reads the C++
        QSSGRenderEffect::ShaderPrepPassData, which stays Python's own.
      """
      #  QSSGRenderEffect::ShaderPrepPassData::ShaderPrepPassData(const
      #      QSSGRenderEffect::ShaderPrepPassData &other)
      self._noteCreation(
          QSSGRenderEffect.ShaderPrepPassData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN16QSSGRenderEffect18ShaderPrepPassDataC1ERKS0_',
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

  class TextureProperty(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderEffect::TextureProperty: a plain Python
    object standing in front of one C++ QSSGRenderEffect::TextureProperty.

    C++ hands a QSSGRenderEffect::TextureProperty around as a copy, so every
    C++ QSSGRenderEffect::TextureProperty behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSSGRenderEffect::TextureProperty yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRenderEffect::TextureProperty that Python can read are attributes, 10
    in all: 'texImage', 'name', 'shaderDataType', 'minFilterType',
    'magFilterType', 'mipFilterType', 'horizontalClampType',
    'verticalClampType', 'zClampType', 'usageType'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderEffect::TextureProperty::~TextureProperty()': the
      destructor: Python removes its C++ QSSGRenderEffect::TextureProperty by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGRenderEffect::TextureProperty is created at the first use,
      not by 'QSSGRenderEffect::TextureProperty(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderEffect::TextureProperty back gives a copy
      the ritual made for Python, in a new cute
      QSSGRenderEffect::TextureProperty.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderEffect::TextureProperty'

    #  Qt's '~QSSGRenderEffect::TextureProperty()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGRenderEffect::TextureProperty
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QSSGRenderEffect15TexturePropertyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderEffect::TextureProperty, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    texImage = Field()
    name = Field()
    shaderDataType = Field()
    minFilterType = Field()
    magFilterType = Field()
    mipFilterType = Field()
    horizontalClampType = Field()
    verticalClampType = Field()
    zClampType = Field()
    usageType = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texImage.GET
    def _getTexImage(self) -> Optional[QSSGRenderImage]:
      """
      Reads Qt's data member 'QSSGRenderImage *
      QSSGRenderEffect::TextureProperty::texImage'.
      """
      #  reads the data member QSSGRenderImage *
      #      QSSGRenderEffect::TextureProperty::texImage
      address = self.uglySide.call(
          'ritual_get_16QSSGRenderEffect15TextureProperty8texImage',
      )
      from . import QSSGRenderImage
      return QSSGRenderImage._cuteAt(address)

    @name.GET
    def _getName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGRenderEffect::TextureProperty::name' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSSGRenderEffect::TextureProperty. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QSSGRenderEffect::TextureProperty::name
      address = self.uglySide.call(
          'ritual_get_16QSSGRenderEffect15TextureProperty4name',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @shaderDataType.GET
    def _getShaderDataType(self) -> QSSGRenderShaderValue.Type:
      """
      Reads Qt's data member 'QSSGRenderShaderValue::Type
      QSSGRenderEffect::TextureProperty::shaderDataType'.
      """
      #  reads the data member QSSGRenderShaderValue::Type
      #      QSSGRenderEffect::TextureProperty::shaderDataType
      return QSSGRenderShaderValue.Type(self.uglySide.call(
          'ritual_get_16QSSGRenderEffect15TextureProperty14shaderDataType',
      ))

    @minFilterType.GET
    def _getMinFilterType(self) -> QSSGRenderTextureFilterOp:
      """
      Reads Qt's data member 'QSSGRenderTextureFilterOp
      QSSGRenderEffect::TextureProperty::minFilterType'.
      """
      #  reads the data member QSSGRenderTextureFilterOp
      #      QSSGRenderEffect::TextureProperty::minFilterType
      return QSSGRenderTextureFilterOp(self.uglySide.call(
          'ritual_get_16QSSGRenderEffect15TextureProperty13minFilterType',
      ))

    @magFilterType.GET
    def _getMagFilterType(self) -> QSSGRenderTextureFilterOp:
      """
      Reads Qt's data member 'QSSGRenderTextureFilterOp
      QSSGRenderEffect::TextureProperty::magFilterType'.
      """
      #  reads the data member QSSGRenderTextureFilterOp
      #      QSSGRenderEffect::TextureProperty::magFilterType
      return QSSGRenderTextureFilterOp(self.uglySide.call(
          'ritual_get_16QSSGRenderEffect15TextureProperty13magFilterType',
      ))

    @mipFilterType.GET
    def _getMipFilterType(self) -> QSSGRenderTextureFilterOp:
      """
      Reads Qt's data member 'QSSGRenderTextureFilterOp
      QSSGRenderEffect::TextureProperty::mipFilterType'.
      """
      #  reads the data member QSSGRenderTextureFilterOp
      #      QSSGRenderEffect::TextureProperty::mipFilterType
      return QSSGRenderTextureFilterOp(self.uglySide.call(
          'ritual_get_16QSSGRenderEffect15TextureProperty13mipFilterType',
      ))

    @horizontalClampType.GET
    def _getHorizontalClampType(self) -> QSSGRenderTextureCoordOp:
      """
      Reads Qt's data member 'QSSGRenderTextureCoordOp
      QSSGRenderEffect::TextureProperty::horizontalClampType'.
      """
      #  reads the data member QSSGRenderTextureCoordOp
      #      QSSGRenderEffect::TextureProperty::horizontalClampType
      return QSSGRenderTextureCoordOp(self.uglySide.call(
          'ritual_get_16QSSGRenderEffect15TextureProperty19horizontalClampT'
          'ype',
      ))

    @verticalClampType.GET
    def _getVerticalClampType(self) -> QSSGRenderTextureCoordOp:
      """
      Reads Qt's data member 'QSSGRenderTextureCoordOp
      QSSGRenderEffect::TextureProperty::verticalClampType'.
      """
      #  reads the data member QSSGRenderTextureCoordOp
      #      QSSGRenderEffect::TextureProperty::verticalClampType
      return QSSGRenderTextureCoordOp(self.uglySide.call(
          'ritual_get_16QSSGRenderEffect15TextureProperty17verticalClampTyp'
          'e',
      ))

    @zClampType.GET
    def _getZClampType(self) -> QSSGRenderTextureCoordOp:
      """
      Reads Qt's data member 'QSSGRenderTextureCoordOp
      QSSGRenderEffect::TextureProperty::zClampType'.
      """
      #  reads the data member QSSGRenderTextureCoordOp
      #      QSSGRenderEffect::TextureProperty::zClampType
      return QSSGRenderTextureCoordOp(self.uglySide.call(
          'ritual_get_16QSSGRenderEffect15TextureProperty10zClampType',
      ))

    @usageType.GET
    def _getUsageType(self) -> QSSGRenderTextureTypeValue:
      """
      Reads Qt's data member 'QSSGRenderTextureTypeValue
      QSSGRenderEffect::TextureProperty::usageType'.
      """
      #  reads the data member QSSGRenderTextureTypeValue
      #      QSSGRenderEffect::TextureProperty::usageType
      return QSSGRenderTextureTypeValue(self.uglySide.call(
          'ritual_get_16QSSGRenderEffect15TextureProperty9usageType',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texImage.SET
    def _setTexImage(self, value: QSSGRenderImage) -> None:
      """
      Writes Qt's data member 'QSSGRenderImage *
      QSSGRenderEffect::TextureProperty::texImage'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QSSGRenderImage
      if not isinstance(value, (QSSGRenderImage, NoneType)):
        raise TypeException('texImage', value, QSSGRenderImage, NoneType)
      #  writes the data member QSSGRenderImage *
      #      QSSGRenderEffect::TextureProperty::texImage
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect15TextureProperty8texImage',
          self._addressOf(value),
      )

    @name.SET
    def _setName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGRenderEffect::TextureProperty::name'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGRenderEffect::TextureProperty::name
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect15TextureProperty4name',
          self._valueOf(value),
      )

    @shaderDataType.SET
    def _setShaderDataType(self, value: QSSGRenderShaderValue.Type) -> None:
      """
      Writes Qt's data member 'QSSGRenderShaderValue::Type
      QSSGRenderEffect::TextureProperty::shaderDataType'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderShaderValue.Type):
        raise TypeException(
            'shaderDataType', value, QSSGRenderShaderValue.Type)
      #  writes the data member QSSGRenderShaderValue::Type
      #      QSSGRenderEffect::TextureProperty::shaderDataType
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect15TextureProperty14shaderDataType',
          value.value,
      )

    @minFilterType.SET
    def _setMinFilterType(self, value: QSSGRenderTextureFilterOp) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureFilterOp
      QSSGRenderEffect::TextureProperty::minFilterType'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderTextureFilterOp):
        raise TypeException(
            'minFilterType', value, QSSGRenderTextureFilterOp)
      #  writes the data member QSSGRenderTextureFilterOp
      #      QSSGRenderEffect::TextureProperty::minFilterType
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect15TextureProperty13minFilterType',
          value.value,
      )

    @magFilterType.SET
    def _setMagFilterType(self, value: QSSGRenderTextureFilterOp) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureFilterOp
      QSSGRenderEffect::TextureProperty::magFilterType'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderTextureFilterOp):
        raise TypeException(
            'magFilterType', value, QSSGRenderTextureFilterOp)
      #  writes the data member QSSGRenderTextureFilterOp
      #      QSSGRenderEffect::TextureProperty::magFilterType
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect15TextureProperty13magFilterType',
          value.value,
      )

    @mipFilterType.SET
    def _setMipFilterType(self, value: QSSGRenderTextureFilterOp) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureFilterOp
      QSSGRenderEffect::TextureProperty::mipFilterType'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderTextureFilterOp):
        raise TypeException(
            'mipFilterType', value, QSSGRenderTextureFilterOp)
      #  writes the data member QSSGRenderTextureFilterOp
      #      QSSGRenderEffect::TextureProperty::mipFilterType
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect15TextureProperty13mipFilterType',
          value.value,
      )

    @horizontalClampType.SET
    def _setHorizontalClampType(
        self,
        value: QSSGRenderTextureCoordOp,
    ) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureCoordOp
      QSSGRenderEffect::TextureProperty::horizontalClampType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderTextureCoordOp):
        raise TypeException(
            'horizontalClampType', value, QSSGRenderTextureCoordOp)
      #  writes the data member QSSGRenderTextureCoordOp
      #      QSSGRenderEffect::TextureProperty::horizontalClampType
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect15TextureProperty19horizontalClampT'
          'ype',
          value.value,
      )

    @verticalClampType.SET
    def _setVerticalClampType(self, value: QSSGRenderTextureCoordOp) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureCoordOp
      QSSGRenderEffect::TextureProperty::verticalClampType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderTextureCoordOp):
        raise TypeException(
            'verticalClampType', value, QSSGRenderTextureCoordOp)
      #  writes the data member QSSGRenderTextureCoordOp
      #      QSSGRenderEffect::TextureProperty::verticalClampType
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect15TextureProperty17verticalClampTyp'
          'e',
          value.value,
      )

    @zClampType.SET
    def _setZClampType(self, value: QSSGRenderTextureCoordOp) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureCoordOp
      QSSGRenderEffect::TextureProperty::zClampType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderTextureCoordOp):
        raise TypeException('zClampType', value, QSSGRenderTextureCoordOp)
      #  writes the data member QSSGRenderTextureCoordOp
      #      QSSGRenderEffect::TextureProperty::zClampType
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect15TextureProperty10zClampType',
          value.value,
      )

    @usageType.SET
    def _setUsageType(self, value: QSSGRenderTextureTypeValue) -> None:
      """
      Writes Qt's data member 'QSSGRenderTextureTypeValue
      QSSGRenderEffect::TextureProperty::usageType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderTextureTypeValue):
        raise TypeException('usageType', value, QSSGRenderTextureTypeValue)
      #  writes the data member QSSGRenderTextureTypeValue
      #      QSSGRenderEffect::TextureProperty::usageType
      self.uglySide.call(
          'ritual_set_16QSSGRenderEffect15TextureProperty9usageType',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TextureProperty:
      """
      Gives a new QSSGRenderEffect::TextureProperty made by Qt's copy
      constructor: a C++ QSSGRenderEffect::TextureProperty of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGRenderEffect.TextureProperty(self)

    def __deepcopy__(self, memo: dict) -> TextureProperty:
      """As '__copy__': C++ copies a QSSGRenderEffect::TextureProperty whole."""
      return QSSGRenderEffect.TextureProperty(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderEffect::TextureProperty::TextureProperty()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendereffect-textureproperty.html
      """
      #  QSSGRenderEffect::TextureProperty::TextureProperty()
      self._noteCreation(
          QSSGRenderEffect.TextureProperty, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN16QSSGRenderEffect15TexturePropertyC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGRenderEffect.TextureProperty) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderEffect::TextureProperty::TextureProperty(const
      QSSGRenderEffect::TextureProperty &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendereffect-textureproperty.html

      Parameters
      ----------

      other : QSSGRenderEffect.TextureProperty
        Passed on as a value: Qt reads the C++
        QSSGRenderEffect::TextureProperty, which stays Python's own.
      """
      #  QSSGRenderEffect::TextureProperty::TextureProperty(const
      #      QSSGRenderEffect::TextureProperty &other)
      self._noteCreation(
          QSSGRenderEffect.TextureProperty, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN16QSSGRenderEffect15TexturePropertyC1ERKS0_',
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

  #  Qt's 'QList<QSSGRenderEffect::TextureProperty>': the list of
  #  QSSGRenderEffect::TextureProperty, which 'QList[TextureProperty]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QSSGRenderEffect::TextureProperty.
  QList.createSpecialization(
      TextureProperty, 'value',
      make='ritual_list_make_QSSGRenderEffect__TextureProperty',
      add='ritual_list_add_QSSGRenderEffect__TextureProperty',
      size='ritual_list_size_QSSGRenderEffect__TextureProperty',
      at='ritual_list_at_QSSGRenderEffect__TextureProperty',
      drop='ritual_list_drop_QSSGRenderEffect__TextureProperty',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderEffect'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderEffect, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  textureProperties = Field()
  properties = Field()
  m_nextEffect = Field()
  commands = Field()
  className = Field()
  flags = Field()
  incompleteBuildTimeObject = Field()
  outputFormat = Field()
  debugObjectName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @textureProperties.GET
  def _getTextureProperties(self) -> QList[TextureProperty]:
    """
    Reads Qt's data member 'QVector<QSSGRenderEffect::TextureProperty>
    QSSGRenderEffect::textureProperties' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGRenderEffect. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<TextureProperty>
    #      QSSGRenderEffect::textureProperties
    address = self.uglySide.call(
        'ritual_get_16QSSGRenderEffect17textureProperties',
    )
    return QList[QSSGRenderEffect.TextureProperty]._cuteInside(address, self)

  @properties.GET
  def _getProperties(self) -> QList[Property]:
    """
    Reads Qt's data member 'QVector<QSSGRenderEffect::Property>
    QSSGRenderEffect::properties' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRenderEffect. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<Property> QSSGRenderEffect::properties
    address = self.uglySide.call('ritual_get_16QSSGRenderEffect10properties')
    return QList[QSSGRenderEffect.Property]._cuteInside(address, self)

  @m_nextEffect.GET
  def _getM_nextEffect(self) -> Optional[QSSGRenderEffect]:
    """
    Reads Qt's data member 'QSSGRenderEffect *
    QSSGRenderEffect::m_nextEffect'.
    """
    #  reads the data member QSSGRenderEffect *
    #      QSSGRenderEffect::m_nextEffect
    address = self.uglySide.call(
        'ritual_get_16QSSGRenderEffect12m_nextEffect',
    )
    return QSSGRenderEffect._cuteAt(address)

  @commands.GET
  def _getCommands(self) -> QList[QSSGCommand]:
    """
    Reads Qt's data member 'QVector<QSSGCommand *>
    QSSGRenderEffect::commands' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGRenderEffect. It
    keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSSGCommand *>
    #      QSSGRenderEffect::commands
    address = self.uglySide.call('ritual_get_16QSSGRenderEffect8commands')
    from . import QSSGCommand
    return QList[QSSGCommand]._cuteInside(address, self)

  @className.GET
  def _getClassName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QSSGRenderEffect::className'.
    """
    #  reads the data member const char * QSSGRenderEffect::className
    chars = self.uglySide.call('ritual_get_16QSSGRenderEffect9className')
    return None if not chars else ctypes.string_at(chars).decode()

  @flags.GET
  def _getFlags(self) -> int:
    """
    Reads Qt's data member 'QSSGRenderEffect::FlagT QSSGRenderEffect::flags'.
    """
    #  reads the data member FlagT QSSGRenderEffect::flags
    return self.uglySide.call('ritual_get_16QSSGRenderEffect5flags')

  @incompleteBuildTimeObject.GET
  def _getIncompleteBuildTimeObject(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderEffect::incompleteBuildTimeObject'.
    """
    #  reads the data member bool QSSGRenderEffect::incompleteBuildTimeObject
    return self.uglySide.call(
        'ritual_get_16QSSGRenderEffect25incompleteBuildTimeObject',
    )

  @outputFormat.GET
  def _getOutputFormat(self) -> QSSGRenderTextureFormat.Format:
    """
    Reads Qt's data member 'QSSGRenderTextureFormat::Format
    QSSGRenderEffect::outputFormat'.
    """
    #  reads the data member QSSGRenderTextureFormat::Format
    #      QSSGRenderEffect::outputFormat
    return QSSGRenderTextureFormat.Format(self.uglySide.call(
        'ritual_get_16QSSGRenderEffect12outputFormat',
    ))

  @debugObjectName.GET
  def _getDebugObjectName(self) -> str:
    """
    Reads Qt's data member 'QString QSSGRenderEffect::debugObjectName'.
    """
    #  reads the data member QString QSSGRenderEffect::debugObjectName
    return self.uglySide.call(
        'ritual_get_16QSSGRenderEffect15debugObjectName',
    )

  def isDirty(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderEffect::isDirty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendereffect.html#isDirty
    """
    #  bool QSSGRenderEffect::isDirty() const
    return self.uglySide.call('ritual_ZNK16QSSGRenderEffect7isDirtyEv')

  @overload(Flags)
  def testFlag(self, flag: Flags) -> bool:
    """
    Calls Qt's 'bool QSSGRenderEffect::testFlag(QSSGRenderEffect::Flags flag)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendereffect.html#testFlag

    Parameters
    ----------

    flag : Flags
      Passed on as its number.
    """
    #  bool QSSGRenderEffect::testFlag(QSSGRenderEffect::Flags flag) const
    return self.uglySide.call(
        'ritual_ZNK16QSSGRenderEffect8testFlagENS_5FlagsE', flag.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @textureProperties.SET
  def _setTextureProperties(self, value: QList[TextureProperty]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderEffect::TextureProperty>
    QSSGRenderEffect::textureProperties'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderEffect.TextureProperty](value)
    if not isinstance(value, QList[QSSGRenderEffect.TextureProperty]):
      raise TypeException(
          'textureProperties', value, QList[QSSGRenderEffect.TextureProperty])
    #  writes the data member QVector<TextureProperty>
    #      QSSGRenderEffect::textureProperties
    self.uglySide.call(
        'ritual_set_16QSSGRenderEffect17textureProperties',
        self._valueOf(value),
    )

  @properties.SET
  def _setProperties(self, value: QList[Property]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderEffect::Property>
    QSSGRenderEffect::properties'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderEffect.Property](value)
    if not isinstance(value, QList[QSSGRenderEffect.Property]):
      raise TypeException(
          'properties', value, QList[QSSGRenderEffect.Property])
    #  writes the data member QVector<Property> QSSGRenderEffect::properties
    self.uglySide.call(
        'ritual_set_16QSSGRenderEffect10properties', self._valueOf(value),
    )

  @m_nextEffect.SET
  def _setM_nextEffect(self, value: QSSGRenderEffect) -> None:
    """
    Writes Qt's data member 'QSSGRenderEffect *
    QSSGRenderEffect::m_nextEffect'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderEffect, NoneType)):
      raise TypeException('m_nextEffect', value, QSSGRenderEffect, NoneType)
    #  writes the data member QSSGRenderEffect *
    #      QSSGRenderEffect::m_nextEffect
    self.uglySide.call(
        'ritual_set_16QSSGRenderEffect12m_nextEffect',
        self._addressOf(value),
    )

  @commands.SET
  def _setCommands(self, value: QList[QSSGCommand]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGCommand *>
    QSSGRenderEffect::commands'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGCommand
    if isinstance(value, (list, tuple)):
      value = QList[QSSGCommand](value)
    if not isinstance(value, QList[QSSGCommand]):
      raise TypeException('commands', value, QList[QSSGCommand])
    #  writes the data member QVector<QSSGCommand *>
    #      QSSGRenderEffect::commands
    self.uglySide.call(
        'ritual_set_16QSSGRenderEffect8commands', self._valueOf(value),
    )

  @className.SET
  def _setClassName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QSSGRenderEffect::className'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('className', value, str)
    #  writes the data member const char * QSSGRenderEffect::className
    self.uglySide.call(
        'ritual_set_16QSSGRenderEffect9className', self._bytesOf(value),
    )

  @flags.SET
  def _setFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRenderEffect::FlagT
    QSSGRenderEffect::flags'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flags', value, int)
    #  writes the data member FlagT QSSGRenderEffect::flags
    self.uglySide.call('ritual_set_16QSSGRenderEffect5flags', value)

  @incompleteBuildTimeObject.SET
  def _setIncompleteBuildTimeObject(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderEffect::incompleteBuildTimeObject'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('incompleteBuildTimeObject', value, bool)
    #  writes the data member bool
    #      QSSGRenderEffect::incompleteBuildTimeObject
    self.uglySide.call(
        'ritual_set_16QSSGRenderEffect25incompleteBuildTimeObject', value,
    )

  @outputFormat.SET
  def _setOutputFormat(self, value: QSSGRenderTextureFormat.Format) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureFormat::Format
    QSSGRenderEffect::outputFormat'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderTextureFormat.Format):
      raise TypeException(
          'outputFormat', value, QSSGRenderTextureFormat.Format)
    #  writes the data member QSSGRenderTextureFormat::Format
    #      QSSGRenderEffect::outputFormat
    self.uglySide.call(
        'ritual_set_16QSSGRenderEffect12outputFormat', value.value,
    )

  @debugObjectName.SET
  def _setDebugObjectName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGRenderEffect::debugObjectName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('debugObjectName', value, str)
    #  writes the data member QString QSSGRenderEffect::debugObjectName
    self.uglySide.call(
        'ritual_set_16QSSGRenderEffect15debugObjectName', value,
    )

  @overload(Flags)
  @overload(Flags, bool)
  def setFlag(self, flag: Flags, enabled: bool = True) -> None:
    """
    Calls Qt's 'void QSSGRenderEffect::setFlag(QSSGRenderEffect::Flags flag,
    bool enabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendereffect.html#setFlag

    Parameters
    ----------

    flag : Flags
      Passed on as its number.

    enabled : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QSSGRenderEffect::setFlag(QSSGRenderEffect::Flags flag, bool
    #      enabled)
    self.uglySide.call(
        'ritual_ZN16QSSGRenderEffect7setFlagENS_5FlagsEb',
        flag.value, enabled,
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
    Notes what was given, for Qt's 'QSSGRenderEffect::QSSGRenderEffect()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendereffect.html#QSSGRenderEffect
    """
    #  QSSGRenderEffect::QSSGRenderEffect()
    self._noteCreation(QSSGRenderEffect, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN16QSSGRenderEffectC1Ev',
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

  @overload(QSSGRenderLayer, QSSGRenderContextInterface)
  @overload(QSSGRenderLayer, NoneType)
  def finalizeShaders(
      self,
      layer: QSSGRenderLayer,
      renderContext: Optional[QSSGRenderContextInterface],
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderEffect::finalizeShaders(const QSSGRenderLayer
    &layer, QSSGRenderContextInterface *renderContext)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendereffect.html#finalizeShaders

    Parameters
    ----------

    layer : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    renderContext : Optional[QSSGRenderContextInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRenderEffect::finalizeShaders(const QSSGRenderLayer &layer,
    #      QSSGRenderContextInterface *renderContext)
    self.uglySide.call(
        'ritual_ZN16QSSGRenderEffect15finalizeShadersERK15QSSGRenderLayerP2'
        '6QSSGRenderContextInterface',
        self._addressOf(layer), self._addressOf(renderContext),
    )

  def markDirty(self) -> None:
    """
    Calls Qt's 'void QSSGRenderEffect::markDirty()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendereffect.html#markDirty
    """
    #  void QSSGRenderEffect::markDirty()
    self.uglySide.call('ritual_ZN16QSSGRenderEffect9markDirtyEv')

  def clearDirty(self) -> None:
    """
    Calls Qt's 'void QSSGRenderEffect::clearDirty()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendereffect.html#clearDirty
    """
    #  void QSSGRenderEffect::clearDirty()
    self.uglySide.call('ritual_ZN16QSSGRenderEffect10clearDirtyEv')

  def resetCommands(self) -> None:
    """
    Calls Qt's 'void QSSGRenderEffect::resetCommands()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendereffect.html#resetCommands
    """
    #  void QSSGRenderEffect::resetCommands()
    self.uglySide.call('ritual_ZN16QSSGRenderEffect13resetCommandsEv')
