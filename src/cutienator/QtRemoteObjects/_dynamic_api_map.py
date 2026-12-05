"""
DynamicApiMap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectsource_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means DynamicApiMap to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList, QMetaMethod
from . import SourceApiMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DynamicApiMap(SourceApiMap):
  """
  The cute side of Qt's DynamicApiMap: a plain Python object standing in
  front of one C++ DynamicApiMap.

  It is built on the cute 'SourceApiMap', as Qt's DynamicApiMap is built on
  Qt's SourceApiMap, and has everything that class has.

  C++ hands a DynamicApiMap around as a copy, so every C++ DynamicApiMap
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's DynamicApiMap that has a ritual and that Python can
  call so far, 28 names in all: 'name', 'typeName', 'className', 'enumCount',
  'propertyCount', 'signalCount', 'methodCount', 'sourceEnumIndex',
  'sourcePropertyIndex', 'sourceSignalIndex', 'sourceMethodIndex',
  'signalParameterCount', 'signalParameterType', 'signalSignature',
  'signalParameterNames', 'methodParameterCount', 'methodParameterType',
  'methodSignature', 'methodType', 'methodParameterNames',
  'propertyIndexFromSignal', 'propertyRawIndexFromSignal', 'objectSignature',
  'isDynamic', 'parameterCount', 'parameterType', 'signature', 'checkCache'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's DynamicApiMap that Python can read are attributes, 12 in all:
  'm_name', 'm_typeName', 'm_enumCount', 'm_enumOffset', 'm_properties',
  'm_signals', 'm_methods', 'm_propertyAssociatedWithSignal', 'm_metaObject',
  'm_cachedMetamethod', 'm_cachedMetamethodIndex', 'm_objectSignature'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DynamicApiMap::~DynamicApiMap()': the destructor: Python removes
    its C++ DynamicApiMap by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 32 functions Qt declares: 1 leans on 'QtPrivate.

  What to expect
  --------------

  - The C++ DynamicApiMap is created at the first use, not by
    'DynamicApiMap(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a DynamicApiMap back gives a copy the ritual made for
    Python, in a new cute DynamicApiMap.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DynamicApiMap'

  #  Qt's '~DynamicApiMap()'. Naming it makes this a value class: Python owns
  #  every C++ DynamicApiMap behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13DynamicApiMapD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DynamicApiMap, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_name = Field()
  m_typeName = Field()
  m_enumCount = Field()
  m_enumOffset = Field()
  m_properties = Field()
  m_signals = Field()
  m_methods = Field()
  m_propertyAssociatedWithSignal = Field()
  m_metaObject = Field()
  m_cachedMetamethod = Field()
  m_cachedMetamethodIndex = Field()
  m_objectSignature = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString DynamicApiMap::m_name'.
    """
    #  reads the data member QString DynamicApiMap::m_name
    return self.uglySide.call('ritual_get_13DynamicApiMap6m_name')

  @m_typeName.GET
  def _getM_typeName(self) -> str:
    """
    Reads Qt's data member 'QString DynamicApiMap::m_typeName'.
    """
    #  reads the data member QString DynamicApiMap::m_typeName
    return self.uglySide.call('ritual_get_13DynamicApiMap10m_typeName')

  @m_enumCount.GET
  def _getM_enumCount(self) -> int:
    """
    Reads Qt's data member 'int DynamicApiMap::m_enumCount'.
    """
    #  reads the data member int DynamicApiMap::m_enumCount
    return self.uglySide.call('ritual_get_13DynamicApiMap11m_enumCount')

  @m_enumOffset.GET
  def _getM_enumOffset(self) -> int:
    """
    Reads Qt's data member 'int DynamicApiMap::m_enumOffset'.
    """
    #  reads the data member int DynamicApiMap::m_enumOffset
    return self.uglySide.call('ritual_get_13DynamicApiMap12m_enumOffset')

  @m_properties.GET
  def _getM_properties(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> DynamicApiMap::m_properties' in place:
    what it gives stands for the member itself, and a change made through it
    changes this DynamicApiMap. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int> DynamicApiMap::m_properties
    address = self.uglySide.call('ritual_get_13DynamicApiMap12m_properties')
    return QList[int]._cuteInside(address, self)

  @m_signals.GET
  def _getM_signals(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> DynamicApiMap::m_signals' in place:
    what it gives stands for the member itself, and a change made through it
    changes this DynamicApiMap. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int> DynamicApiMap::m_signals
    address = self.uglySide.call('ritual_get_13DynamicApiMap9m_signals')
    return QList[int]._cuteInside(address, self)

  @m_methods.GET
  def _getM_methods(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> DynamicApiMap::m_methods' in place:
    what it gives stands for the member itself, and a change made through it
    changes this DynamicApiMap. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int> DynamicApiMap::m_methods
    address = self.uglySide.call('ritual_get_13DynamicApiMap9m_methods')
    return QList[int]._cuteInside(address, self)

  @m_propertyAssociatedWithSignal.GET
  def _getM_propertyAssociatedWithSignal(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    DynamicApiMap::m_propertyAssociatedWithSignal' in place: what it gives
    stands for the member itself, and a change made through it changes this
    DynamicApiMap. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int>
    #      DynamicApiMap::m_propertyAssociatedWithSignal
    address = self.uglySide.call(
        'ritual_get_13DynamicApiMap30m_propertyAssociatedWithSignal',
    )
    return QList[int]._cuteInside(address, self)

  @m_metaObject.GET
  def _getM_metaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject * DynamicApiMap::m_metaObject'.
    """
    #  reads the data member const QMetaObject * DynamicApiMap::m_metaObject
    address = self.uglySide.call('ritual_get_13DynamicApiMap12m_metaObject')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @m_cachedMetamethod.GET
  def _getM_cachedMetamethod(self) -> QMetaMethod:
    """
    Reads Qt's data member 'QMetaMethod DynamicApiMap::m_cachedMetamethod' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DynamicApiMap. It keeps this object alive while
    it is held.
    """
    #  reads the data member QMetaMethod DynamicApiMap::m_cachedMetamethod
    address = self.uglySide.call(
        'ritual_get_13DynamicApiMap18m_cachedMetamethod',
    )
    return QMetaMethod._cuteInside(address, self)

  @m_cachedMetamethodIndex.GET
  def _getM_cachedMetamethodIndex(self) -> int:
    """
    Reads Qt's data member 'int DynamicApiMap::m_cachedMetamethodIndex'.
    """
    #  reads the data member int DynamicApiMap::m_cachedMetamethodIndex
    return self.uglySide.call(
        'ritual_get_13DynamicApiMap23m_cachedMetamethodIndex',
    )

  @m_objectSignature.GET
  def _getM_objectSignature(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray DynamicApiMap::m_objectSignature' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DynamicApiMap. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray DynamicApiMap::m_objectSignature
    address = self.uglySide.call(
        'ritual_get_13DynamicApiMap17m_objectSignature',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  def name(self) -> str:
    """
    Calls Qt's 'QString DynamicApiMap::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DynamicApiMap::name() const
    return self.uglySide.call('ritual_ZNK13DynamicApiMap4nameEv')

  @overload()
  def typeName(self) -> str:
    """
    Calls Qt's 'QString DynamicApiMap::typeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#typeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DynamicApiMap::typeName() const
    return self.uglySide.call('ritual_ZNK13DynamicApiMap8typeNameEv')

  @overload(int)
  def typeName(self, index: int) -> QByteArray:
    """
    Calls Qt's 'const QByteArray DynamicApiMap::typeName(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#typeName

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  const QByteArray DynamicApiMap::typeName(int index) const
    address = self.uglySide.call(
        'ritual_ZNK13DynamicApiMap8typeNameEi', index,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def className(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray DynamicApiMap::className() const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#className

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray DynamicApiMap::className() const
    address = self.uglySide.call('ritual_ZNK13DynamicApiMap9classNameEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def enumCount(self) -> int:
    """
    Calls Qt's 'int DynamicApiMap::enumCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#enumCount
    """
    #  int DynamicApiMap::enumCount() const
    return self.uglySide.call('ritual_ZNK13DynamicApiMap9enumCountEv')

  def propertyCount(self) -> int:
    """
    Calls Qt's 'int DynamicApiMap::propertyCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#propertyCount
    """
    #  int DynamicApiMap::propertyCount() const
    return self.uglySide.call('ritual_ZNK13DynamicApiMap13propertyCountEv')

  def signalCount(self) -> int:
    """
    Calls Qt's 'int DynamicApiMap::signalCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#signalCount
    """
    #  int DynamicApiMap::signalCount() const
    return self.uglySide.call('ritual_ZNK13DynamicApiMap11signalCountEv')

  def methodCount(self) -> int:
    """
    Calls Qt's 'int DynamicApiMap::methodCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#methodCount
    """
    #  int DynamicApiMap::methodCount() const
    return self.uglySide.call('ritual_ZNK13DynamicApiMap11methodCountEv')

  @overload(int)
  def sourceEnumIndex(self, index: int) -> int:
    """
    Calls Qt's 'int DynamicApiMap::sourceEnumIndex(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#sourceEnumIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int DynamicApiMap::sourceEnumIndex(int index) const
    return self.uglySide.call(
        'ritual_ZNK13DynamicApiMap15sourceEnumIndexEi', index,
    )

  @overload(int)
  def sourcePropertyIndex(self, index: int) -> int:
    """
    Calls Qt's 'int DynamicApiMap::sourcePropertyIndex(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dynamicapimap.html#sourcePropertyIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int DynamicApiMap::sourcePropertyIndex(int index) const
    return self.uglySide.call(
        'ritual_ZNK13DynamicApiMap19sourcePropertyIndexEi', index,
    )

  @overload(int)
  def sourceSignalIndex(self, index: int) -> int:
    """
    Calls Qt's 'int DynamicApiMap::sourceSignalIndex(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dynamicapimap.html#sourceSignalIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int DynamicApiMap::sourceSignalIndex(int index) const
    return self.uglySide.call(
        'ritual_ZNK13DynamicApiMap17sourceSignalIndexEi', index,
    )

  @overload(int)
  def sourceMethodIndex(self, index: int) -> int:
    """
    Calls Qt's 'int DynamicApiMap::sourceMethodIndex(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dynamicapimap.html#sourceMethodIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int DynamicApiMap::sourceMethodIndex(int index) const
    return self.uglySide.call(
        'ritual_ZNK13DynamicApiMap17sourceMethodIndexEi', index,
    )

  @overload(int)
  def signalParameterCount(self, index: int) -> int:
    """
    Calls Qt's 'int DynamicApiMap::signalParameterCount(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dynamicapimap.html#signalParameterCount

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int DynamicApiMap::signalParameterCount(int index) const
    return self.uglySide.call(
        'ritual_ZNK13DynamicApiMap20signalParameterCountEi', index,
    )

  @overload(int, int)
  def signalParameterType(self, sigIndex: int, paramIndex: int) -> int:
    """
    Calls Qt's 'int DynamicApiMap::signalParameterType(int sigIndex, int
    paramIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dynamicapimap.html#signalParameterType

    Parameters
    ----------

    sigIndex : int
      Passed on as it is.

    paramIndex : int
      Passed on as it is.
    """
    #  int DynamicApiMap::signalParameterType(int sigIndex, int paramIndex)
    #      const
    return self.uglySide.call(
        'ritual_ZNK13DynamicApiMap19signalParameterTypeEii',
        sigIndex, paramIndex,
    )

  @overload(int)
  def signalSignature(self, index: int) -> QByteArray:
    """
    Calls Qt's 'const QByteArray DynamicApiMap::signalSignature(int index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#signalSignature

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  const QByteArray DynamicApiMap::signalSignature(int index) const
    address = self.uglySide.call(
        'ritual_ZNK13DynamicApiMap15signalSignatureEi', index,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(int)
  def signalParameterNames(self, index: int) -> QList[QByteArray]:
    """
    Calls Qt's 'QByteArrayList DynamicApiMap::signalParameterNames(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dynamicapimap.html#signalParameterNames

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayList DynamicApiMap::signalParameterNames(int index) const
    address = self.uglySide.call(
        'ritual_ZNK13DynamicApiMap20signalParameterNamesEi', index,
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @overload(int)
  def methodParameterCount(self, index: int) -> int:
    """
    Calls Qt's 'int DynamicApiMap::methodParameterCount(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dynamicapimap.html#methodParameterCount

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int DynamicApiMap::methodParameterCount(int index) const
    return self.uglySide.call(
        'ritual_ZNK13DynamicApiMap20methodParameterCountEi', index,
    )

  @overload(int, int)
  def methodParameterType(self, methodIndex: int, paramIndex: int) -> int:
    """
    Calls Qt's 'int DynamicApiMap::methodParameterType(int methodIndex, int
    paramIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dynamicapimap.html#methodParameterType

    Parameters
    ----------

    methodIndex : int
      Passed on as it is.

    paramIndex : int
      Passed on as it is.
    """
    #  int DynamicApiMap::methodParameterType(int methodIndex, int
    #      paramIndex) const
    return self.uglySide.call(
        'ritual_ZNK13DynamicApiMap19methodParameterTypeEii',
        methodIndex, paramIndex,
    )

  @overload(int)
  def methodSignature(self, index: int) -> QByteArray:
    """
    Calls Qt's 'const QByteArray DynamicApiMap::methodSignature(int index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#methodSignature

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  const QByteArray DynamicApiMap::methodSignature(int index) const
    address = self.uglySide.call(
        'ritual_ZNK13DynamicApiMap15methodSignatureEi', index,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(int)
  def methodType(self, index: int) -> QMetaMethod.MethodType:
    """
    Calls Qt's 'QMetaMethod::MethodType DynamicApiMap::methodType(int index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#methodType

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QMetaMethod.MethodType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QMetaMethod.MethodType(number)' gives.
    """
    #  QMetaMethod::MethodType DynamicApiMap::methodType(int index) const
    return QMetaMethod.MethodType(self.uglySide.call(
        'ritual_ZNK13DynamicApiMap10methodTypeEi', index,
    ))

  @overload(int)
  def methodParameterNames(self, index: int) -> QList[QByteArray]:
    """
    Calls Qt's 'QByteArrayList DynamicApiMap::methodParameterNames(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dynamicapimap.html#methodParameterNames

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayList DynamicApiMap::methodParameterNames(int index) const
    address = self.uglySide.call(
        'ritual_ZNK13DynamicApiMap20methodParameterNamesEi', index,
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @overload(int)
  def propertyIndexFromSignal(self, index: int) -> int:
    """
    Calls Qt's 'int DynamicApiMap::propertyIndexFromSignal(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dynamicapimap.html#propertyIndexFromSignal

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int DynamicApiMap::propertyIndexFromSignal(int index) const
    return self.uglySide.call(
        'ritual_ZNK13DynamicApiMap23propertyIndexFromSignalEi', index,
    )

  @overload(int)
  def propertyRawIndexFromSignal(self, index: int) -> int:
    """
    Calls Qt's 'int DynamicApiMap::propertyRawIndexFromSignal(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dynamicapimap.html#propertyRawIndexFromSignal

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int DynamicApiMap::propertyRawIndexFromSignal(int index) const
    return self.uglySide.call(
        'ritual_ZNK13DynamicApiMap26propertyRawIndexFromSignalEi', index,
    )

  def objectSignature(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray DynamicApiMap::objectSignature() const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#objectSignature

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray DynamicApiMap::objectSignature() const
    address = self.uglySide.call(
        'ritual_ZNK13DynamicApiMap15objectSignatureEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def isDynamic(self) -> bool:
    """
    Calls Qt's 'bool DynamicApiMap::isDynamic() const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#isDynamic
    """
    #  bool DynamicApiMap::isDynamic() const
    return self.uglySide.call('ritual_ZNK13DynamicApiMap9isDynamicEv')

  @overload(int)
  def parameterCount(self, objectIndex: int) -> int:
    """
    Calls Qt's 'int DynamicApiMap::parameterCount(int objectIndex) const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#parameterCount

    Parameters
    ----------

    objectIndex : int
      Passed on as it is.
    """
    #  int DynamicApiMap::parameterCount(int objectIndex) const
    return self.uglySide.call(
        'ritual_ZNK13DynamicApiMap14parameterCountEi', objectIndex,
    )

  @overload(int, int)
  def parameterType(self, objectIndex: int, paramIndex: int) -> int:
    """
    Calls Qt's 'int DynamicApiMap::parameterType(int objectIndex, int
    paramIndex) const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#parameterType

    Parameters
    ----------

    objectIndex : int
      Passed on as it is.

    paramIndex : int
      Passed on as it is.
    """
    #  int DynamicApiMap::parameterType(int objectIndex, int paramIndex)
    #      const
    return self.uglySide.call(
        'ritual_ZNK13DynamicApiMap13parameterTypeEii',
        objectIndex, paramIndex,
    )

  @overload(int)
  def signature(self, objectIndex: int) -> QByteArray:
    """
    Calls Qt's 'const QByteArray DynamicApiMap::signature(int objectIndex)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#signature

    Parameters
    ----------

    objectIndex : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  const QByteArray DynamicApiMap::signature(int objectIndex) const
    address = self.uglySide.call(
        'ritual_ZNK13DynamicApiMap9signatureEi', objectIndex,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DynamicApiMap::m_name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString DynamicApiMap::m_name
    self.uglySide.call('ritual_set_13DynamicApiMap6m_name', value)

  @m_typeName.SET
  def _setM_typeName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DynamicApiMap::m_typeName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_typeName', value, str)
    #  writes the data member QString DynamicApiMap::m_typeName
    self.uglySide.call('ritual_set_13DynamicApiMap10m_typeName', value)

  @m_enumCount.SET
  def _setM_enumCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int DynamicApiMap::m_enumCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_enumCount', value, int)
    #  writes the data member int DynamicApiMap::m_enumCount
    self.uglySide.call('ritual_set_13DynamicApiMap11m_enumCount', value)

  @m_enumOffset.SET
  def _setM_enumOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int DynamicApiMap::m_enumOffset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_enumOffset', value, int)
    #  writes the data member int DynamicApiMap::m_enumOffset
    self.uglySide.call('ritual_set_13DynamicApiMap12m_enumOffset', value)

  @m_properties.SET
  def _setM_properties(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> DynamicApiMap::m_properties'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_properties', value, QList[int])
    #  writes the data member QList<int> DynamicApiMap::m_properties
    self.uglySide.call(
        'ritual_set_13DynamicApiMap12m_properties', self._valueOf(value),
    )

  @m_signals.SET
  def _setM_signals(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> DynamicApiMap::m_signals'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_signals', value, QList[int])
    #  writes the data member QList<int> DynamicApiMap::m_signals
    self.uglySide.call(
        'ritual_set_13DynamicApiMap9m_signals', self._valueOf(value),
    )

  @m_methods.SET
  def _setM_methods(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> DynamicApiMap::m_methods'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_methods', value, QList[int])
    #  writes the data member QList<int> DynamicApiMap::m_methods
    self.uglySide.call(
        'ritual_set_13DynamicApiMap9m_methods', self._valueOf(value),
    )

  @m_propertyAssociatedWithSignal.SET
  def _setM_propertyAssociatedWithSignal(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    DynamicApiMap::m_propertyAssociatedWithSignal'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException(
          'm_propertyAssociatedWithSignal', value, QList[int])
    #  writes the data member QList<int>
    #      DynamicApiMap::m_propertyAssociatedWithSignal
    self.uglySide.call(
        'ritual_set_13DynamicApiMap30m_propertyAssociatedWithSignal',
        self._valueOf(value),
    )

  @m_metaObject.SET
  def _setM_metaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    DynamicApiMap::m_metaObject'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('m_metaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject * DynamicApiMap::m_metaObject
    self.uglySide.call(
        'ritual_set_13DynamicApiMap12m_metaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  @m_cachedMetamethod.SET
  def _setM_cachedMetamethod(self, value: QMetaMethod) -> None:
    """
    Writes Qt's data member 'QMetaMethod DynamicApiMap::m_cachedMetamethod'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaMethod):
      raise TypeException('m_cachedMetamethod', value, QMetaMethod)
    #  writes the data member QMetaMethod DynamicApiMap::m_cachedMetamethod
    self.uglySide.call(
        'ritual_set_13DynamicApiMap18m_cachedMetamethod',
        self._valueOf(value),
    )

  @m_cachedMetamethodIndex.SET
  def _setM_cachedMetamethodIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int DynamicApiMap::m_cachedMetamethodIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cachedMetamethodIndex', value, int)
    #  writes the data member int DynamicApiMap::m_cachedMetamethodIndex
    self.uglySide.call(
        'ritual_set_13DynamicApiMap23m_cachedMetamethodIndex', value,
    )

  @m_objectSignature.SET
  def _setM_objectSignature(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray DynamicApiMap::m_objectSignature'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_objectSignature', value, QByteArray)
    #  writes the data member QByteArray DynamicApiMap::m_objectSignature
    self.uglySide.call(
        'ritual_set_13DynamicApiMap17m_objectSignature',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DynamicApiMap:
    """
    Gives a new DynamicApiMap made by Qt's copy constructor: a C++
    DynamicApiMap of its own, which Python owns, holding what this one holds.
    """
    return DynamicApiMap(self)

  def __deepcopy__(self, memo: dict) -> DynamicApiMap:
    """As '__copy__': C++ copies a DynamicApiMap whole."""
    return DynamicApiMap(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: DynamicApiMap) -> None:
    """
    Notes what was given, for Qt's 'DynamicApiMap::DynamicApiMap(const
    DynamicApiMap &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#DynamicApiMap

    Parameters
    ----------

    other : DynamicApiMap
      Passed on as a value: Qt reads the C++ DynamicApiMap, which stays
      Python's own.
    """
    #  DynamicApiMap::DynamicApiMap(const DynamicApiMap &other)
    self._noteCreation(DynamicApiMap, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN13DynamicApiMapC1ERKS_',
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

  @overload(int)
  def checkCache(self, objectIndex: int) -> None:
    """
    Calls Qt's 'void DynamicApiMap::checkCache(int objectIndex) const'.

    Qt's own words: https://doc.qt.io/qt-6/dynamicapimap.html#checkCache

    Parameters
    ----------

    objectIndex : int
      Passed on as it is.
    """
    #  void DynamicApiMap::checkCache(int objectIndex) const
    self.uglySide.call(
        'ritual_ZNK13DynamicApiMap10checkCacheEi', objectIndex,
    )
