"""
QQuickParticleDataHeap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickparticlesystem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickParticleDataHeap to be private: it declares the class in a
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
from ..QtCore import QHash, QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickParticleData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickParticleData = WAIT['QQuickParticleData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickParticleDataHeap(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickParticleDataHeap: a plain Python object
  standing in front of one C++ QQuickParticleDataHeap.

  C++ hands a QQuickParticleDataHeap around as a copy, so every C++
  QQuickParticleDataHeap behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickParticleDataHeap that has a ritual and that
  Python can call so far, 11 names in all: 'insert', 'insertTimed', 'top',
  'isEmpty', 'pop', 'clear', 'contains', 'grow', 'swap', 'bubbleUp',
  'bubbleDown'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QQuickParticleDataHeap that Python can read are
  attributes, 5 in all: 'm_size', 'm_end', 'm_tmp', 'm_data', 'm_lookups';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickParticleDataHeap::~QQuickParticleDataHeap()': the destructor:
    Python removes its C++ QQuickParticleDataHeap by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQuickParticleDataHeap is created at the first use, not by
    'QQuickParticleDataHeap(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickParticleDataHeap back gives a copy the ritual
    made for Python, in a new cute QQuickParticleDataHeap.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickParticleDataHeap'

  #  Qt's '~QQuickParticleDataHeap()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickParticleDataHeap behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QQuickParticleDataHeapD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickParticleDataHeap, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_size = Field()
  m_end = Field()
  m_tmp = Field()
  m_data = Field()
  m_lookups = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.GET
  def _getM_size(self) -> int:
    """
    Reads Qt's data member 'int QQuickParticleDataHeap::m_size'.
    """
    #  reads the data member int QQuickParticleDataHeap::m_size
    return self.uglySide.call('ritual_get_22QQuickParticleDataHeap6m_size')

  @m_end.GET
  def _getM_end(self) -> int:
    """
    Reads Qt's data member 'int QQuickParticleDataHeap::m_end'.
    """
    #  reads the data member int QQuickParticleDataHeap::m_end
    return self.uglySide.call('ritual_get_22QQuickParticleDataHeap5m_end')

  @m_tmp.GET
  def _getM_tmp(self) -> QQuickParticleDataHeapNode:
    """
    Reads Qt's data member 'QQuickParticleDataHeapNode
    QQuickParticleDataHeap::m_tmp' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickParticleDataHeap. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickParticleDataHeapNode
    #      QQuickParticleDataHeap::m_tmp
    address = self.uglySide.call('ritual_get_22QQuickParticleDataHeap5m_tmp')
    from . import QQuickParticleDataHeapNode
    return QQuickParticleDataHeapNode._cuteInside(address, self)

  @m_data.GET
  def _getM_data(self) -> QList[QQuickParticleDataHeapNode]:
    """
    Reads Qt's data member 'QList<QQuickParticleDataHeapNode>
    QQuickParticleDataHeap::m_data' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickParticleDataHeap. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickParticleDataHeapNode>
    #      QQuickParticleDataHeap::m_data
    address = self.uglySide.call(
        'ritual_get_22QQuickParticleDataHeap6m_data',
    )
    from . import QQuickParticleDataHeapNode
    return QList[QQuickParticleDataHeapNode]._cuteInside(address, self)

  @m_lookups.GET
  def _getM_lookups(self) -> QHash[int, int]:
    """
    Reads Qt's data member 'QHash<int, int>
    QQuickParticleDataHeap::m_lookups' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickParticleDataHeap. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<int, int>
    #      QQuickParticleDataHeap::m_lookups
    address = self.uglySide.call(
        'ritual_get_22QQuickParticleDataHeap9m_lookups',
    )
    return QHash[int, int]._cuteInside(address, self)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QQuickParticleDataHeap::isEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledataheap.html#isEmpty
    """
    #  bool QQuickParticleDataHeap::isEmpty() const
    return self.uglySide.call('ritual_ZNK22QQuickParticleDataHeap7isEmptyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.SET
  def _setM_size(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickParticleDataHeap::m_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_size', value, int)
    #  writes the data member int QQuickParticleDataHeap::m_size
    self.uglySide.call('ritual_set_22QQuickParticleDataHeap6m_size', value)

  @m_end.SET
  def _setM_end(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickParticleDataHeap::m_end'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_end', value, int)
    #  writes the data member int QQuickParticleDataHeap::m_end
    self.uglySide.call('ritual_set_22QQuickParticleDataHeap5m_end', value)

  @m_tmp.SET
  def _setM_tmp(self, value: QQuickParticleDataHeapNode) -> None:
    """
    Writes Qt's data member 'QQuickParticleDataHeapNode
    QQuickParticleDataHeap::m_tmp'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickParticleDataHeapNode
    if not isinstance(value, QQuickParticleDataHeapNode):
      raise TypeException('m_tmp', value, QQuickParticleDataHeapNode)
    #  writes the data member QQuickParticleDataHeapNode
    #      QQuickParticleDataHeap::m_tmp
    self.uglySide.call(
        'ritual_set_22QQuickParticleDataHeap5m_tmp', self._valueOf(value),
    )

  @m_data.SET
  def _setM_data(self, value: QList[QQuickParticleDataHeapNode]) -> None:
    """
    Writes Qt's data member 'QList<QQuickParticleDataHeapNode>
    QQuickParticleDataHeap::m_data'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickParticleDataHeapNode
    if isinstance(value, (list, tuple)):
      value = QList[QQuickParticleDataHeapNode](value)
    if not isinstance(value, QList[QQuickParticleDataHeapNode]):
      raise TypeException('m_data', value, QList[QQuickParticleDataHeapNode])
    #  writes the data member QList<QQuickParticleDataHeapNode>
    #      QQuickParticleDataHeap::m_data
    self.uglySide.call(
        'ritual_set_22QQuickParticleDataHeap6m_data', self._valueOf(value),
    )

  @m_lookups.SET
  def _setM_lookups(self, value: QHash[int, int]) -> None:
    """
    Writes Qt's data member 'QHash<int, int>
    QQuickParticleDataHeap::m_lookups'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QHash[int, int](value)
    if not isinstance(value, QHash[int, int]):
      raise TypeException('m_lookups', value, QHash[int, int])
    #  writes the data member QHash<int, int>
    #      QQuickParticleDataHeap::m_lookups
    self.uglySide.call(
        'ritual_set_22QQuickParticleDataHeap9m_lookups',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickParticleDataHeap:
    """
    Gives a new QQuickParticleDataHeap made by Qt's copy constructor: a C++
    QQuickParticleDataHeap of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickParticleDataHeap(self)

  def __deepcopy__(self, memo: dict) -> QQuickParticleDataHeap:
    """As '__copy__': C++ copies a QQuickParticleDataHeap whole."""
    return QQuickParticleDataHeap(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickParticleDataHeap::QQuickParticleDataHeap()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledataheap.html#QQuickParticleDataHeap
    """
    #  QQuickParticleDataHeap::QQuickParticleDataHeap()
    self._noteCreation(QQuickParticleDataHeap, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN22QQuickParticleDataHeapC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickParticleDataHeap) -> None:
    """
    Notes what was given, for Qt's
    'QQuickParticleDataHeap::QQuickParticleDataHeap(const
    QQuickParticleDataHeap &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledataheap.html#QQuickParticleDataHeap

    Parameters
    ----------

    other : QQuickParticleDataHeap
      Passed on as a value: Qt reads the C++ QQuickParticleDataHeap, which
      stays Python's own.
    """
    #  QQuickParticleDataHeap::QQuickParticleDataHeap(const
    #      QQuickParticleDataHeap &other)
    self._noteCreation(QQuickParticleDataHeap, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN22QQuickParticleDataHeapC1ERKS_',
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

  @overload(QQuickParticleData)
  @overload(NoneType)
  def insert(self, data: Optional[QQuickParticleData]) -> None:
    """
    Calls Qt's 'void QQuickParticleDataHeap::insert(QQuickParticleData
    *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledataheap.html#insert

    Parameters
    ----------

    data : Optional[QQuickParticleData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleDataHeap::insert(QQuickParticleData *data)
    self.uglySide.call(
        'ritual_ZN22QQuickParticleDataHeap6insertEP18QQuickParticleData',
        self._addressOf(data),
    )

  @overload(QQuickParticleData, int)
  @overload(NoneType, int)
  def insertTimed(
      self,
      data: Optional[QQuickParticleData],
      time: int,
  ) -> None:
    """
    Calls Qt's 'void QQuickParticleDataHeap::insertTimed(QQuickParticleData
    *data, int time)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledataheap.html#insertTimed

    Parameters
    ----------

    data : Optional[QQuickParticleData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    time : int
      Passed on as it is.
    """
    #  void QQuickParticleDataHeap::insertTimed(QQuickParticleData *data, int
    #      time)
    self.uglySide.call(
        'ritual_ZN22QQuickParticleDataHeap11insertTimedEP18QQuickParticleDa'
        'tai',
        self._addressOf(data), time,
    )

  def top(self) -> int:
    """
    Calls Qt's 'int QQuickParticleDataHeap::top()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledataheap.html#top
    """
    #  int QQuickParticleDataHeap::top()
    return self.uglySide.call('ritual_ZN22QQuickParticleDataHeap3topEv')

  def pop(self) -> QSet[QQuickParticleData]:
    """
    Calls Qt's 'QSet<QQuickParticleData *> QQuickParticleDataHeap::pop()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledataheap.html#pop

    Returns
    -------

    QSet[QQuickParticleData]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QQuickParticleData *> QQuickParticleDataHeap::pop()
    address = self.uglySide.call('ritual_ZN22QQuickParticleDataHeap3popEv')
    from . import QQuickParticleData
    return QSet[QQuickParticleData]._cuteOwning(address)

  def clear(self) -> None:
    """
    Calls Qt's 'void QQuickParticleDataHeap::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledataheap.html#clear
    """
    #  void QQuickParticleDataHeap::clear()
    self.uglySide.call('ritual_ZN22QQuickParticleDataHeap5clearEv')

  @overload(QQuickParticleData)
  @overload(NoneType)
  def contains(self, d: Optional[QQuickParticleData]) -> bool:
    """
    Calls Qt's 'bool QQuickParticleDataHeap::contains(QQuickParticleData
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledataheap.html#contains

    Parameters
    ----------

    d : Optional[QQuickParticleData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickParticleDataHeap::contains(QQuickParticleData *a0)
    return self.uglySide.call(
        'ritual_ZN22QQuickParticleDataHeap8containsEP18QQuickParticleData',
        self._addressOf(d),
    )

  def grow(self) -> None:
    """
    Calls Qt's 'void QQuickParticleDataHeap::grow()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledataheap.html#grow
    """
    #  void QQuickParticleDataHeap::grow()
    self.uglySide.call('ritual_ZN22QQuickParticleDataHeap4growEv')

  @overload(int, int)
  def swap(self, a: int, b: int) -> None:
    """
    Calls Qt's 'void QQuickParticleDataHeap::swap(int a0, int a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledataheap.html#swap

    Parameters
    ----------

    a : int
      Passed on as it is.

    b : int
      Passed on as it is.
    """
    #  void QQuickParticleDataHeap::swap(int a0, int a1)
    self.uglySide.call('ritual_ZN22QQuickParticleDataHeap4swapEii', a, b)

  @overload(int)
  def bubbleUp(self, idx: int) -> None:
    """
    Calls Qt's 'void QQuickParticleDataHeap::bubbleUp(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledataheap.html#bubbleUp

    Parameters
    ----------

    idx : int
      Passed on as it is.
    """
    #  void QQuickParticleDataHeap::bubbleUp(int a0)
    self.uglySide.call('ritual_ZN22QQuickParticleDataHeap8bubbleUpEi', idx)

  @overload(int)
  def bubbleDown(self, idx: int) -> None:
    """
    Calls Qt's 'void QQuickParticleDataHeap::bubbleDown(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledataheap.html#bubbleDown

    Parameters
    ----------

    idx : int
      Passed on as it is.
    """
    #  void QQuickParticleDataHeap::bubbleDown(int a0)
    self.uglySide.call(
        'ritual_ZN22QQuickParticleDataHeap10bubbleDownEi', idx,
    )
