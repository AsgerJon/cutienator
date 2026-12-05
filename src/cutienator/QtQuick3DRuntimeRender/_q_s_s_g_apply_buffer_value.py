"""
QSSGApplyBufferValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGApplyBufferValue to be private: it declares the class in a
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
from . import QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray, QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDebug = WAIT['QDebug']


class QSSGApplyBufferValue(QSSGCommand):
  """
  The cute side of Qt's QSSGApplyBufferValue: a plain Python object standing
  in front of one C++ QSSGApplyBufferValue.

  It is built on the cute 'QSSGCommand', as Qt's QSSGApplyBufferValue is
  built on Qt's QSSGCommand, and has everything that class has.

  C++ hands a QSSGApplyBufferValue around as a copy, so every C++
  QSSGApplyBufferValue behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGApplyBufferValue that has a ritual and that
  Python can call so far, 1 name in all: 'addDebug'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGApplyBufferValue that Python can read are attributes, 2 in all:
  'm_bufferName', 'm_samplerName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGApplyBufferValue::~QSSGApplyBufferValue()': the destructor:
    Python removes its C++ QSSGApplyBufferValue by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGApplyBufferValue is created at the first use, not by
    'QSSGApplyBufferValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGApplyBufferValue back gives a copy the ritual
    made for Python, in a new cute QSSGApplyBufferValue.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGApplyBufferValue'

  #  Qt's '~QSSGApplyBufferValue()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGApplyBufferValue behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QSSGApplyBufferValueD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGApplyBufferValue, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_bufferName = Field()
  m_samplerName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_bufferName.GET
  def _getM_bufferName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGApplyBufferValue::m_bufferName' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGApplyBufferValue. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QSSGApplyBufferValue::m_bufferName
    address = self.uglySide.call(
        'ritual_get_20QSSGApplyBufferValue12m_bufferName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_samplerName.GET
  def _getM_samplerName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGApplyBufferValue::m_samplerName'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGApplyBufferValue. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QSSGApplyBufferValue::m_samplerName
    address = self.uglySide.call(
        'ritual_get_20QSSGApplyBufferValue13m_samplerName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_bufferName.SET
  def _setM_bufferName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGApplyBufferValue::m_bufferName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_bufferName', value, QByteArray)
    #  writes the data member QByteArray QSSGApplyBufferValue::m_bufferName
    self.uglySide.call(
        'ritual_set_20QSSGApplyBufferValue12m_bufferName',
        self._valueOf(value),
    )

  @m_samplerName.SET
  def _setM_samplerName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGApplyBufferValue::m_samplerName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_samplerName', value, QByteArray)
    #  writes the data member QByteArray QSSGApplyBufferValue::m_samplerName
    self.uglySide.call(
        'ritual_set_20QSSGApplyBufferValue13m_samplerName',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGApplyBufferValue:
    """
    Gives a new QSSGApplyBufferValue made by Qt's copy constructor: a C++
    QSSGApplyBufferValue of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGApplyBufferValue(self)

  def __deepcopy__(self, memo: dict) -> QSSGApplyBufferValue:
    """As '__copy__': C++ copies a QSSGApplyBufferValue whole."""
    return QSSGApplyBufferValue(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray, QByteArray)
  def __init__(
      self,
      bufferName: QByteArray,
      shaderSampler: QByteArray,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGApplyBufferValue::QSSGApplyBufferValue(const QByteArray &bufferName,
    const QByteArray &shaderSampler)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgapplybuffervalue.html#QSSGApplyBufferValue

    Parameters
    ----------

    bufferName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    shaderSampler : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QSSGApplyBufferValue::QSSGApplyBufferValue(const QByteArray
    #      &bufferName, const QByteArray &shaderSampler)
    self._noteCreation(QSSGApplyBufferValue, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN20QSSGApplyBufferValueC1ERK10QByteArrayS2_',
        self._valueOf(bufferName), self._valueOf(shaderSampler),
    ))

  @overload(THIS)
  def __init__(self, command: QSSGApplyBufferValue) -> None:
    """
    Notes what was given, for Qt's
    'QSSGApplyBufferValue::QSSGApplyBufferValue(const QSSGApplyBufferValue
    &command)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgapplybuffervalue.html#QSSGApplyBufferValue

    Parameters
    ----------

    command : QSSGApplyBufferValue
      Passed on as a value: Qt reads the C++ QSSGApplyBufferValue, which
      stays Python's own.
    """
    #  QSSGApplyBufferValue::QSSGApplyBufferValue(const QSSGApplyBufferValue
    #      &command)
    self._noteCreation(QSSGApplyBufferValue, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGApplyBufferValueC1ERKS_',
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
    Calls Qt's 'void QSSGApplyBufferValue::addDebug(QDebug &stream) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgapplybuffervalue.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGApplyBufferValue::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK20QSSGApplyBufferValue8addDebugER6QDebug',
        self._addressOf(stream),
    )
