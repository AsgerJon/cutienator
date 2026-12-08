"""
ScatterInstancing binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/scatterinstancing_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means ScatterInstancing to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QByteArray, QMetaObject
  from . import DataItemHolder
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DataItemHolder = WAIT['DataItemHolder']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScatterInstancing(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ScatterInstancing: a plain Python object standing in
  front of one C++ ScatterInstancing.

  What exists
  -----------

  Every function of Qt's ScatterInstancing that has a ritual and that Python
  can call so far, 15 names in all: 'metaObject', 'tr', 'dataArray',
  'setDataArray', 'hideDataItem', 'unhidePreviousDataItem', 'resetVisibilty',
  'customData', 'setCustomData', 'markDataDirty', 'rangeGradient',
  'setRangeGradient', 'setTransparency', 'isDirty', 'getInstanceBuffer'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  ScatterInstancing that Python can read are attributes, 7 in all:
  'm_instanceData', 'm_dataArray', 'm_customData', 'm_instanceCount',
  'm_dirty', 'm_rangeGradient', 'm_previousHideIndex'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *ScatterInstancing::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int ScatterInstancing::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 20 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ ScatterInstancing is created at the first use, not by
    'ScatterInstancing(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ ScatterInstancing.
  - Qt tells when it has removed the C++ ScatterInstancing. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString ScatterInstancing::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/scatterinstancing.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString ScatterInstancing::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGraphs', 'ritual_ZN17ScatterInstancing2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ScatterInstancing'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ScatterInstancing, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_instanceData = Field()
  m_dataArray = Field()
  m_customData = Field()
  m_instanceCount = Field()
  m_dirty = Field()
  m_rangeGradient = Field()
  m_previousHideIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_instanceData.GET
  def _getM_instanceData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray ScatterInstancing::m_instanceData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this ScatterInstancing. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray ScatterInstancing::m_instanceData
    address = self.uglySide.call(
        'ritual_get_17ScatterInstancing14m_instanceData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_dataArray.GET
  def _getM_dataArray(self) -> QList[DataItemHolder]:
    """
    Reads Qt's data member 'QList<DataItemHolder>
    ScatterInstancing::m_dataArray' in place: what it gives stands for the
    member itself, and a change made through it changes this
    ScatterInstancing. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DataItemHolder>
    #      ScatterInstancing::m_dataArray
    address = self.uglySide.call(
        'ritual_get_17ScatterInstancing11m_dataArray',
    )
    from . import DataItemHolder
    return QList[DataItemHolder]._cuteInside(address, self)

  @m_customData.GET
  def _getM_customData(self) -> QList['float']:
    """
    Reads Qt's data member 'QList<float> ScatterInstancing::m_customData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this ScatterInstancing. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<float> ScatterInstancing::m_customData
    address = self.uglySide.call(
        'ritual_get_17ScatterInstancing12m_customData',
    )
    return QList['float']._cuteInside(address, self)

  @m_instanceCount.GET
  def _getM_instanceCount(self) -> int:
    """
    Reads Qt's data member 'int ScatterInstancing::m_instanceCount'.
    """
    #  reads the data member int ScatterInstancing::m_instanceCount
    return self.uglySide.call(
        'ritual_get_17ScatterInstancing15m_instanceCount',
    )

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool ScatterInstancing::m_dirty'.
    """
    #  reads the data member bool ScatterInstancing::m_dirty
    return self.uglySide.call('ritual_get_17ScatterInstancing7m_dirty')

  @m_rangeGradient.GET
  def _getM_rangeGradient(self) -> bool:
    """
    Reads Qt's data member 'bool ScatterInstancing::m_rangeGradient'.
    """
    #  reads the data member bool ScatterInstancing::m_rangeGradient
    return self.uglySide.call(
        'ritual_get_17ScatterInstancing15m_rangeGradient',
    )

  @m_previousHideIndex.GET
  def _getM_previousHideIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    ScatterInstancing::m_previousHideIndex'.
    """
    #  reads the data member qsizetype ScatterInstancing::m_previousHideIndex
    return self.uglySide.call(
        'ritual_get_17ScatterInstancing19m_previousHideIndex',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *ScatterInstancing::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/scatterinstancing.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *ScatterInstancing::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17ScatterInstancing10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def dataArray(self) -> QList[DataItemHolder]:
    """
    Calls Qt's 'const QList<DataItemHolder> &ScatterInstancing::dataArray()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/scatterinstancing.html#dataArray

    Returns
    -------

    QList[DataItemHolder]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<DataItemHolder> &ScatterInstancing::dataArray() const
    address = self.uglySide.call('ritual_ZNK17ScatterInstancing9dataArrayEv')
    from . import DataItemHolder
    return QList[DataItemHolder]._cuteOwning(address)

  def customData(self) -> QList['float']:
    """
    Calls Qt's 'const QList<float> &ScatterInstancing::customData() const'.

    Qt's own words: https://doc.qt.io/qt-6/scatterinstancing.html#customData

    Returns
    -------

    QList['float']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<float> &ScatterInstancing::customData() const
    address = self.uglySide.call(
        'ritual_ZNK17ScatterInstancing10customDataEv',
    )
    return QList['float']._cuteOwning(address)

  def rangeGradient(self) -> bool:
    """
    Calls Qt's 'bool ScatterInstancing::rangeGradient() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterinstancing.html#rangeGradient
    """
    #  bool ScatterInstancing::rangeGradient() const
    return self.uglySide.call(
        'ritual_ZNK17ScatterInstancing13rangeGradientEv',
    )

  def isDirty(self) -> bool:
    """
    Calls Qt's 'bool ScatterInstancing::isDirty() const'.

    Qt's own words: https://doc.qt.io/qt-6/scatterinstancing.html#isDirty
    """
    #  bool ScatterInstancing::isDirty() const
    return self.uglySide.call('ritual_ZNK17ScatterInstancing7isDirtyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_instanceData.SET
  def _setM_instanceData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray ScatterInstancing::m_instanceData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_instanceData', value, QByteArray)
    #  writes the data member QByteArray ScatterInstancing::m_instanceData
    self.uglySide.call(
        'ritual_set_17ScatterInstancing14m_instanceData',
        self._valueOf(value),
    )

  @m_dataArray.SET
  def _setM_dataArray(self, value: QList[DataItemHolder]) -> None:
    """
    Writes Qt's data member 'QList<DataItemHolder>
    ScatterInstancing::m_dataArray'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DataItemHolder
    if isinstance(value, (list, tuple)):
      value = QList[DataItemHolder](value)
    if not isinstance(value, QList[DataItemHolder]):
      raise TypeException('m_dataArray', value, QList[DataItemHolder])
    #  writes the data member QList<DataItemHolder>
    #      ScatterInstancing::m_dataArray
    self.uglySide.call(
        'ritual_set_17ScatterInstancing11m_dataArray', self._valueOf(value),
    )

  @m_customData.SET
  def _setM_customData(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QList<float> ScatterInstancing::m_customData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('m_customData', value, QList['float'])
    #  writes the data member QList<float> ScatterInstancing::m_customData
    self.uglySide.call(
        'ritual_set_17ScatterInstancing12m_customData', self._valueOf(value),
    )

  @m_instanceCount.SET
  def _setM_instanceCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int ScatterInstancing::m_instanceCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_instanceCount', value, int)
    #  writes the data member int ScatterInstancing::m_instanceCount
    self.uglySide.call(
        'ritual_set_17ScatterInstancing15m_instanceCount', value,
    )

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ScatterInstancing::m_dirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool ScatterInstancing::m_dirty
    self.uglySide.call('ritual_set_17ScatterInstancing7m_dirty', value)

  @m_rangeGradient.SET
  def _setM_rangeGradient(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ScatterInstancing::m_rangeGradient'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_rangeGradient', value, bool)
    #  writes the data member bool ScatterInstancing::m_rangeGradient
    self.uglySide.call(
        'ritual_set_17ScatterInstancing15m_rangeGradient', value,
    )

  @m_previousHideIndex.SET
  def _setM_previousHideIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    ScatterInstancing::m_previousHideIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_previousHideIndex', value, int)
    #  writes the data member qsizetype
    #      ScatterInstancing::m_previousHideIndex
    self.uglySide.call(
        'ritual_set_17ScatterInstancing19m_previousHideIndex', value,
    )

  @overload(QList[DataItemHolder])
  def setDataArray(self, newDataArray: QList[DataItemHolder]) -> None:
    """
    Calls Qt's 'void ScatterInstancing::setDataArray(const
    QList<DataItemHolder> &newDataArray)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterinstancing.html#setDataArray

    Parameters
    ----------

    newDataArray : QList[DataItemHolder]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void ScatterInstancing::setDataArray(const QList<DataItemHolder>
    #      &newDataArray)
    self.uglySide.call(
        'ritual_ZN17ScatterInstancing12setDataArrayERK5QListI14DataItemHold'
        'erE',
        self._valueOf(newDataArray),
    )

  @overload(QList['float'])
  def setCustomData(self, newCustomData: QList['float']) -> None:
    """
    Calls Qt's 'void ScatterInstancing::setCustomData(const QList<float>
    &newCustomData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterinstancing.html#setCustomData

    Parameters
    ----------

    newCustomData : QList['float']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void ScatterInstancing::setCustomData(const QList<float>
    #      &newCustomData)
    self.uglySide.call(
        'ritual_ZN17ScatterInstancing13setCustomDataERK5QListIfE',
        self._valueOf(newCustomData),
    )

  @overload(bool)
  def setRangeGradient(self, newRangeGradient: bool) -> None:
    """
    Calls Qt's 'void ScatterInstancing::setRangeGradient(bool
    newRangeGradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterinstancing.html#setRangeGradient

    Parameters
    ----------

    newRangeGradient : bool
      Passed on as it is.
    """
    #  void ScatterInstancing::setRangeGradient(bool newRangeGradient)
    self.uglySide.call(
        'ritual_ZN17ScatterInstancing16setRangeGradientEb', newRangeGradient,
    )

  @overload(bool)
  def setTransparency(self, transparency: bool) -> None:
    """
    Calls Qt's 'void ScatterInstancing::setTransparency(bool transparency)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterinstancing.html#setTransparency

    Parameters
    ----------

    transparency : bool
      Passed on as it is.
    """
    #  void ScatterInstancing::setTransparency(bool transparency)
    self.uglySide.call(
        'ritual_ZN17ScatterInstancing15setTransparencyEb', transparency,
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
    Notes what was given, for Qt's 'ScatterInstancing::ScatterInstancing()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterinstancing.html#ScatterInstancing
    """
    #  ScatterInstancing::ScatterInstancing()
    self._noteCreation(ScatterInstancing, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN17ScatterInstancingC1Ev',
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
  def hideDataItem(self, index: int) -> None:
    """
    Calls Qt's 'void ScatterInstancing::hideDataItem(qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterinstancing.html#hideDataItem

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void ScatterInstancing::hideDataItem(qsizetype index)
    self.uglySide.call('ritual_ZN17ScatterInstancing12hideDataItemEx', index)

  def unhidePreviousDataItem(self) -> None:
    """
    Calls Qt's 'void ScatterInstancing::unhidePreviousDataItem()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterinstancing.html#unhidePreviousDataItem
    """
    #  void ScatterInstancing::unhidePreviousDataItem()
    self.uglySide.call(
        'ritual_ZN17ScatterInstancing22unhidePreviousDataItemEv',
    )

  def resetVisibilty(self) -> None:
    """
    Calls Qt's 'void ScatterInstancing::resetVisibilty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterinstancing.html#resetVisibilty
    """
    #  void ScatterInstancing::resetVisibilty()
    self.uglySide.call('ritual_ZN17ScatterInstancing14resetVisibiltyEv')

  def markDataDirty(self) -> None:
    """
    Calls Qt's 'void ScatterInstancing::markDataDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterinstancing.html#markDataDirty
    """
    #  void ScatterInstancing::markDataDirty()
    self.uglySide.call('ritual_ZN17ScatterInstancing13markDataDirtyEv')

  def getInstanceBuffer(self) -> Tuple[QByteArray, int]:
    """
    Calls Qt's 'QByteArray ScatterInstancing::getInstanceBuffer(int
    *instanceCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterinstancing.html#getInstanceBuffer

    Returns
    -------

    Tuple[QByteArray, int]
      A new cute QByteArray around the copy Qt gave back. Python owns it.
      Then what Qt left in 'instanceCount'.
    """
    #  QByteArray ScatterInstancing::getInstanceBuffer(int *instanceCount)
    instanceCount = ctypes.c_int()
    ritual = 'ritual_ZN17ScatterInstancing17getInstanceBufferEPi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17ScatterInstancing17getInstanceBufferEPi'
    address = self.uglySide.call(ritual, ctypes.addressof(instanceCount))
    from ..QtCore import QByteArray
    given = QByteArray._cuteOwning(address)
    return given, instanceCount.value
