"""
QSSGBaseTypeProperty binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgrenderbasetypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSSGBaseTypeProperty to be private: it declares the class in a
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
from ..QtCore import QList
from . import QSSGRenderShaderValue

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QVariant = WAIT['QVariant']


class QSSGBaseTypeProperty(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGBaseTypeProperty: a plain Python object standing
  in front of one C++ QSSGBaseTypeProperty.

  C++ hands a QSSGBaseTypeProperty around as a copy, so every C++
  QSSGBaseTypeProperty behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGBaseTypeProperty yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QSSGBaseTypeProperty
  that Python can read are attributes, 5 in all: 'name', 'typeName', 'value',
  'shaderDataType', 'pid'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGBaseTypeProperty::~QSSGBaseTypeProperty()': the destructor:
    Python removes its C++ QSSGBaseTypeProperty by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGBaseTypeProperty is created at the first use, not by
    'QSSGBaseTypeProperty(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGBaseTypeProperty back gives a copy the ritual
    made for Python, in a new cute QSSGBaseTypeProperty.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGBaseTypeProperty'

  #  Qt's '~QSSGBaseTypeProperty()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGBaseTypeProperty behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QSSGBaseTypePropertyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGBaseTypeProperty, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  typeName = Field()
  value = Field()
  shaderDataType = Field()
  pid = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGBaseTypeProperty::name' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGBaseTypeProperty. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QSSGBaseTypeProperty::name
    address = self.uglySide.call('ritual_get_20QSSGBaseTypeProperty4name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @typeName.GET
  def _getTypeName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGBaseTypeProperty::typeName' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGBaseTypeProperty. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QSSGBaseTypeProperty::typeName
    address = self.uglySide.call(
        'ritual_get_20QSSGBaseTypeProperty8typeName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @value.GET
  def _getValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QSSGBaseTypeProperty::value' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGBaseTypeProperty. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVariant QSSGBaseTypeProperty::value
    address = self.uglySide.call('ritual_get_20QSSGBaseTypeProperty5value')
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @shaderDataType.GET
  def _getShaderDataType(self) -> QSSGRenderShaderValue.Type:
    """
    Reads Qt's data member 'QSSGRenderShaderValue::Type
    QSSGBaseTypeProperty::shaderDataType'.
    """
    #  reads the data member QSSGRenderShaderValue::Type
    #      QSSGBaseTypeProperty::shaderDataType
    return QSSGRenderShaderValue.Type(self.uglySide.call(
        'ritual_get_20QSSGBaseTypeProperty14shaderDataType',
    ))

  @pid.GET
  def _getPid(self) -> int:
    """
    Reads Qt's data member 'int QSSGBaseTypeProperty::pid'.
    """
    #  reads the data member int QSSGBaseTypeProperty::pid
    return self.uglySide.call('ritual_get_20QSSGBaseTypeProperty3pid')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGBaseTypeProperty::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray QSSGBaseTypeProperty::name
    self.uglySide.call(
        'ritual_set_20QSSGBaseTypeProperty4name', self._valueOf(value),
    )

  @typeName.SET
  def _setTypeName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGBaseTypeProperty::typeName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('typeName', value, QByteArray)
    #  writes the data member QByteArray QSSGBaseTypeProperty::typeName
    self.uglySide.call(
        'ritual_set_20QSSGBaseTypeProperty8typeName', self._valueOf(value),
    )

  @value.SET
  def _setValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QSSGBaseTypeProperty::value'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('value', value, QVariant)
    #  writes the data member QVariant QSSGBaseTypeProperty::value
    self.uglySide.call(
        'ritual_set_20QSSGBaseTypeProperty5value', self._valueOf(value),
    )

  @shaderDataType.SET
  def _setShaderDataType(self, value: QSSGRenderShaderValue.Type) -> None:
    """
    Writes Qt's data member 'QSSGRenderShaderValue::Type
    QSSGBaseTypeProperty::shaderDataType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderShaderValue.Type):
      raise TypeException(
          'shaderDataType', value, QSSGRenderShaderValue.Type)
    #  writes the data member QSSGRenderShaderValue::Type
    #      QSSGBaseTypeProperty::shaderDataType
    self.uglySide.call(
        'ritual_set_20QSSGBaseTypeProperty14shaderDataType', value.value,
    )

  @pid.SET
  def _setPid(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGBaseTypeProperty::pid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pid', value, int)
    #  writes the data member int QSSGBaseTypeProperty::pid
    self.uglySide.call('ritual_set_20QSSGBaseTypeProperty3pid', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGBaseTypeProperty:
    """
    Gives a new QSSGBaseTypeProperty made by Qt's copy constructor: a C++
    QSSGBaseTypeProperty of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGBaseTypeProperty(self)

  def __deepcopy__(self, memo: dict) -> QSSGBaseTypeProperty:
    """As '__copy__': C++ copies a QSSGBaseTypeProperty whole."""
    return QSSGBaseTypeProperty(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGBaseTypeProperty::QSSGBaseTypeProperty()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbasetypeproperty.html#QSSGBaseTypeProperty
    """
    #  QSSGBaseTypeProperty::QSSGBaseTypeProperty()
    self._noteCreation(QSSGBaseTypeProperty, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN20QSSGBaseTypePropertyC1Ev',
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
    'QSSGBaseTypeProperty::QSSGBaseTypeProperty(const QByteArray &name, const
    QByteArray &typeName, const QVariant &value, QSSGRenderShaderValue::Type
    shaderDataType, int pid)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbasetypeproperty.html#QSSGBaseTypeProperty

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    typeName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    shaderDataType : QSSGRenderShaderValue.Type
      Passed on as its number.

    pid : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  QSSGBaseTypeProperty::QSSGBaseTypeProperty(const QByteArray &name,
    #      const QByteArray &typeName, const QVariant &value,
    #      QSSGRenderShaderValue::Type shaderDataType, int pid)
    self._noteCreation(QSSGBaseTypeProperty, lambda: Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN20QSSGBaseTypePropertyC1ERK10QByteArrayS2_RK8QVariantN21Q'
        'SSGRenderShaderValue4TypeEi',
        self._valueOf(name), self._valueOf(typeName), self._valueOf(value),
        shaderDataType.value, pid,
    ))

  @overload(THIS)
  def __init__(self, other: QSSGBaseTypeProperty) -> None:
    """
    Notes what was given, for Qt's
    'QSSGBaseTypeProperty::QSSGBaseTypeProperty(const QSSGBaseTypeProperty
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbasetypeproperty.html#QSSGBaseTypeProperty

    Parameters
    ----------

    other : QSSGBaseTypeProperty
      Passed on as a value: Qt reads the C++ QSSGBaseTypeProperty, which
      stays Python's own.
    """
    #  QSSGBaseTypeProperty::QSSGBaseTypeProperty(const QSSGBaseTypeProperty
    #      &other)
    self._noteCreation(QSSGBaseTypeProperty, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN20QSSGBaseTypePropertyC1ERKS_',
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


#  Qt's 'QList<QSSGBaseTypeProperty>': the list of QSSGBaseTypeProperty,
#  which 'QList[QSSGBaseTypeProperty]' gives. It is made here, so that there
#  is one as soon as there can be a QSSGBaseTypeProperty.
QList.createSpecialization(
    QSSGBaseTypeProperty, 'value',
    make='ritual_list_make_QSSGBaseTypeProperty',
    add='ritual_list_add_QSSGBaseTypeProperty',
    size='ritual_list_size_QSSGBaseTypeProperty',
    at='ritual_list_at_QSSGBaseTypeProperty',
    drop='ritual_list_drop_QSSGBaseTypeProperty',
)
