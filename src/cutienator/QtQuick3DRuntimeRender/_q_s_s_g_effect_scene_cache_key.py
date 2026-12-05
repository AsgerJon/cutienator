"""
QSSGEffectSceneCacheKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhieffectsystem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGEffectSceneCacheKey to be private: it declares the class in a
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


class QSSGEffectSceneCacheKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGEffectSceneCacheKey: a plain Python object
  standing in front of one C++ QSSGEffectSceneCacheKey.

  C++ hands a QSSGEffectSceneCacheKey around as a copy, so every C++
  QSSGEffectSceneCacheKey behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGEffectSceneCacheKey that has a ritual and that
  Python can call so far, 3 names in all: 'generateHashCode',
  'updateHashCode', '__eq__'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QSSGEffectSceneCacheKey that Python
  can read are attributes, 4 in all: 'm_shaderPathKey', 'm_cmd',
  'm_ubufIndex', 'm_hashCode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGEffectSceneCacheKey::~QSSGEffectSceneCacheKey()': the
    destructor: Python removes its C++ QSSGEffectSceneCacheKey by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QSSGEffectSceneCacheKey is created at the first use, not by
    'QSSGEffectSceneCacheKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGEffectSceneCacheKey back gives a copy the ritual
    made for Python, in a new cute QSSGEffectSceneCacheKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArray, int, int)
  def generateHashCode(
      shaderPathKey: QByteArray,
      cmd: int,
      ubufIndex: int,
  ) -> int:
    """
    Calls Qt's 'size_t QSSGEffectSceneCacheKey::generateHashCode(const
    QByteArray &shaderPathKey, quintptr cmd, int ubufIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgeffectscenecachekey.html#generateHashCode

    Parameters
    ----------

    shaderPathKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    cmd : int
      Passed on as it is.

    ubufIndex : int
      Passed on as it is.
    """
    #  size_t QSSGEffectSceneCacheKey::generateHashCode(const QByteArray
    #      &shaderPathKey, quintptr cmd, int ubufIndex)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN23QSSGEffectSceneCacheKey16generateHashCodeERK10QByteArra'
        'yyi',
        CuteMixin._valueOf(shaderPathKey), cmd, ubufIndex,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGEffectSceneCacheKey'

  #  Qt's '~QSSGEffectSceneCacheKey()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGEffectSceneCacheKey behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QSSGEffectSceneCacheKeyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGEffectSceneCacheKey, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_shaderPathKey = Field()
  m_cmd = Field()
  m_ubufIndex = Field()
  m_hashCode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shaderPathKey.GET
  def _getM_shaderPathKey(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGEffectSceneCacheKey::m_shaderPathKey' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGEffectSceneCacheKey. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QSSGEffectSceneCacheKey::m_shaderPathKey
    address = self.uglySide.call(
        'ritual_get_23QSSGEffectSceneCacheKey15m_shaderPathKey',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_cmd.GET
  def _getM_cmd(self) -> int:
    """
    Reads Qt's data member 'quintptr QSSGEffectSceneCacheKey::m_cmd'.
    """
    #  reads the data member quintptr QSSGEffectSceneCacheKey::m_cmd
    return self.uglySide.call('ritual_get_23QSSGEffectSceneCacheKey5m_cmd')

  @m_ubufIndex.GET
  def _getM_ubufIndex(self) -> int:
    """
    Reads Qt's data member 'int QSSGEffectSceneCacheKey::m_ubufIndex'.
    """
    #  reads the data member int QSSGEffectSceneCacheKey::m_ubufIndex
    return self.uglySide.call(
        'ritual_get_23QSSGEffectSceneCacheKey11m_ubufIndex',
    )

  @m_hashCode.GET
  def _getM_hashCode(self) -> int:
    """
    Reads Qt's data member 'size_t QSSGEffectSceneCacheKey::m_hashCode'.
    """
    #  reads the data member size_t QSSGEffectSceneCacheKey::m_hashCode
    return self.uglySide.call(
        'ritual_get_23QSSGEffectSceneCacheKey10m_hashCode',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shaderPathKey.SET
  def _setM_shaderPathKey(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGEffectSceneCacheKey::m_shaderPathKey'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_shaderPathKey', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGEffectSceneCacheKey::m_shaderPathKey
    self.uglySide.call(
        'ritual_set_23QSSGEffectSceneCacheKey15m_shaderPathKey',
        self._valueOf(value),
    )

  @m_cmd.SET
  def _setM_cmd(self, value: int) -> None:
    """
    Writes Qt's data member 'quintptr QSSGEffectSceneCacheKey::m_cmd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cmd', value, int)
    #  writes the data member quintptr QSSGEffectSceneCacheKey::m_cmd
    self.uglySide.call('ritual_set_23QSSGEffectSceneCacheKey5m_cmd', value)

  @m_ubufIndex.SET
  def _setM_ubufIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGEffectSceneCacheKey::m_ubufIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_ubufIndex', value, int)
    #  writes the data member int QSSGEffectSceneCacheKey::m_ubufIndex
    self.uglySide.call(
        'ritual_set_23QSSGEffectSceneCacheKey11m_ubufIndex', value,
    )

  @m_hashCode.SET
  def _setM_hashCode(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QSSGEffectSceneCacheKey::m_hashCode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_hashCode', value, int)
    #  writes the data member size_t QSSGEffectSceneCacheKey::m_hashCode
    self.uglySide.call(
        'ritual_set_23QSSGEffectSceneCacheKey10m_hashCode', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGEffectSceneCacheKey:
    """
    Gives a new QSSGEffectSceneCacheKey made by Qt's copy constructor: a C++
    QSSGEffectSceneCacheKey of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGEffectSceneCacheKey(self)

  def __deepcopy__(self, memo: dict) -> QSSGEffectSceneCacheKey:
    """As '__copy__': C++ copies a QSSGEffectSceneCacheKey whole."""
    return QSSGEffectSceneCacheKey(self)

  @overload(THIS)
  def __eq__(self, other: QSSGEffectSceneCacheKey) -> bool:
    """
    Calls Qt's 'bool QSSGEffectSceneCacheKey::operator==(const
    QSSGEffectSceneCacheKey &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgeffectscenecachekey.html#operator==

    Parameters
    ----------

    other : QSSGEffectSceneCacheKey
      Passed on as a value: Qt reads the C++ QSSGEffectSceneCacheKey, which
      stays Python's own.
    """
    #  bool QSSGEffectSceneCacheKey::operator==(const QSSGEffectSceneCacheKey
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK23QSSGEffectSceneCacheKeyeqERKS_', self._valueOf(other),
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
    Notes what was given, for Qt's
    'QSSGEffectSceneCacheKey::QSSGEffectSceneCacheKey()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgeffectscenecachekey.html
    """
    #  QSSGEffectSceneCacheKey::QSSGEffectSceneCacheKey()
    self._noteCreation(QSSGEffectSceneCacheKey, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN23QSSGEffectSceneCacheKeyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGEffectSceneCacheKey) -> None:
    """
    Notes what was given, for Qt's
    'QSSGEffectSceneCacheKey::QSSGEffectSceneCacheKey(const
    QSSGEffectSceneCacheKey &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgeffectscenecachekey.html

    Parameters
    ----------

    other : QSSGEffectSceneCacheKey
      Passed on as a value: Qt reads the C++ QSSGEffectSceneCacheKey, which
      stays Python's own.
    """
    #  QSSGEffectSceneCacheKey::QSSGEffectSceneCacheKey(const
    #      QSSGEffectSceneCacheKey &other)
    self._noteCreation(QSSGEffectSceneCacheKey, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN23QSSGEffectSceneCacheKeyC1ERKS_',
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

  def updateHashCode(self) -> None:
    """
    Calls Qt's 'void QSSGEffectSceneCacheKey::updateHashCode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgeffectscenecachekey.html#updateHashCode
    """
    #  void QSSGEffectSceneCacheKey::updateHashCode()
    self.uglySide.call(
        'ritual_ZN23QSSGEffectSceneCacheKey14updateHashCodeEv',
    )
