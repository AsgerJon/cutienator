"""
QSSGApplyInstanceValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGApplyInstanceValue to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGRenderShaderValue
from . import QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray, QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDebug = WAIT['QDebug']


class QSSGApplyInstanceValue(QSSGCommand):
  """
  The cute side of Qt's QSSGApplyInstanceValue: a plain Python object
  standing in front of one C++ QSSGApplyInstanceValue.

  It is built on the cute 'QSSGCommand', as Qt's QSSGApplyInstanceValue is
  built on Qt's QSSGCommand, and has everything that class has.

  C++ hands a QSSGApplyInstanceValue around as a copy, so every C++
  QSSGApplyInstanceValue behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGApplyInstanceValue that has a ritual and that
  Python can call so far, 1 name in all: 'addDebug'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QSSGApplyInstanceValue that Python can read are attributes, 3 in all:
  'm_propertyName', 'm_valueType', 'm_valueOffset'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGApplyInstanceValue::~QSSGApplyInstanceValue()': the destructor:
    Python removes its C++ QSSGApplyInstanceValue by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGApplyInstanceValue is created at the first use, not by
    'QSSGApplyInstanceValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGApplyInstanceValue back gives a copy the ritual
    made for Python, in a new cute QSSGApplyInstanceValue.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGApplyInstanceValue'

  #  Qt's '~QSSGApplyInstanceValue()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGApplyInstanceValue behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QSSGApplyInstanceValueD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGApplyInstanceValue, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_propertyName = Field()
  m_valueType = Field()
  m_valueOffset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_propertyName.GET
  def _getM_propertyName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGApplyInstanceValue::m_propertyName' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGApplyInstanceValue. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QSSGApplyInstanceValue::m_propertyName
    address = self.uglySide.call(
        'ritual_get_22QSSGApplyInstanceValue14m_propertyName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_valueType.GET
  def _getM_valueType(self) -> QSSGRenderShaderValue.Type:
    """
    Reads Qt's data member 'QSSGRenderShaderValue::Type
    QSSGApplyInstanceValue::m_valueType'.
    """
    #  reads the data member QSSGRenderShaderValue::Type
    #      QSSGApplyInstanceValue::m_valueType
    return QSSGRenderShaderValue.Type(self.uglySide.call(
        'ritual_get_22QSSGApplyInstanceValue11m_valueType',
    ))

  @m_valueOffset.GET
  def _getM_valueOffset(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGApplyInstanceValue::m_valueOffset'.
    """
    #  reads the data member quint32 QSSGApplyInstanceValue::m_valueOffset
    return self.uglySide.call(
        'ritual_get_22QSSGApplyInstanceValue13m_valueOffset',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_propertyName.SET
  def _setM_propertyName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGApplyInstanceValue::m_propertyName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_propertyName', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGApplyInstanceValue::m_propertyName
    self.uglySide.call(
        'ritual_set_22QSSGApplyInstanceValue14m_propertyName',
        self._valueOf(value),
    )

  @m_valueType.SET
  def _setM_valueType(self, value: QSSGRenderShaderValue.Type) -> None:
    """
    Writes Qt's data member 'QSSGRenderShaderValue::Type
    QSSGApplyInstanceValue::m_valueType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderShaderValue.Type):
      raise TypeException('m_valueType', value, QSSGRenderShaderValue.Type)
    #  writes the data member QSSGRenderShaderValue::Type
    #      QSSGApplyInstanceValue::m_valueType
    self.uglySide.call(
        'ritual_set_22QSSGApplyInstanceValue11m_valueType', value.value,
    )

  @m_valueOffset.SET
  def _setM_valueOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGApplyInstanceValue::m_valueOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_valueOffset', value, int)
    #  writes the data member quint32 QSSGApplyInstanceValue::m_valueOffset
    self.uglySide.call(
        'ritual_set_22QSSGApplyInstanceValue13m_valueOffset', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGApplyInstanceValue:
    """
    Gives a new QSSGApplyInstanceValue made by Qt's copy constructor: a C++
    QSSGApplyInstanceValue of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGApplyInstanceValue(self)

  def __deepcopy__(self, memo: dict) -> QSSGApplyInstanceValue:
    """As '__copy__': C++ copies a QSSGApplyInstanceValue whole."""
    return QSSGApplyInstanceValue(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray, QSSGRenderShaderValue.Type, int)
  def __init__(
      self,
      inName: QByteArray,
      inValueType: QSSGRenderShaderValue.Type,
      inValueOffset: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGApplyInstanceValue::QSSGApplyInstanceValue(const QByteArray &inName,
    QSSGRenderShaderValue::Type inValueType, quint32 inValueOffset)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgapplyinstancevalue.html#QSSGApplyInstanceValue

    Parameters
    ----------

    inName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    inValueType : QSSGRenderShaderValue.Type
      Passed on as its number.

    inValueOffset : int
      Passed on as it is.
    """
    #  QSSGApplyInstanceValue::QSSGApplyInstanceValue(const QByteArray
    #      &inName, QSSGRenderShaderValue::Type inValueType, quint32
    #      inValueOffset)
    self._noteCreation(QSSGApplyInstanceValue, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN22QSSGApplyInstanceValueC1ERK10QByteArrayN21QSSGRenderSha'
        'derValue4TypeEj',
        self._valueOf(inName), inValueType.value, inValueOffset,
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGApplyInstanceValue::QSSGApplyInstanceValue()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgapplyinstancevalue.html#QSSGApplyInstanceValue
    """
    #  QSSGApplyInstanceValue::QSSGApplyInstanceValue()
    self._noteCreation(QSSGApplyInstanceValue, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGApplyInstanceValueC1Ev',
    ))

  @overload(THIS)
  def __init__(self, command: QSSGApplyInstanceValue) -> None:
    """
    Notes what was given, for Qt's
    'QSSGApplyInstanceValue::QSSGApplyInstanceValue(const
    QSSGApplyInstanceValue &command)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgapplyinstancevalue.html#QSSGApplyInstanceValue

    Parameters
    ----------

    command : QSSGApplyInstanceValue
      Passed on as a value: Qt reads the C++ QSSGApplyInstanceValue, which
      stays Python's own.
    """
    #  QSSGApplyInstanceValue::QSSGApplyInstanceValue(const
    #      QSSGApplyInstanceValue &command)
    self._noteCreation(QSSGApplyInstanceValue, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGApplyInstanceValueC1ERKS_',
        self._valueOf(command),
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

  @overload(QDebug)
  def addDebug(self, stream: QDebug) -> None:
    """
    Calls Qt's 'void QSSGApplyInstanceValue::addDebug(QDebug &stream) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgapplyinstancevalue.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGApplyInstanceValue::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK22QSSGApplyInstanceValue8addDebugER6QDebug',
        self._addressOf(stream),
    )
