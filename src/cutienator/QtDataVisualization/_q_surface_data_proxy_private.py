"""
QSurfaceDataProxyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qsurfacedataproxy_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSurfaceDataProxyPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from . import QAbstractDataProxyPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QVector3D
  from . import QAbstract3DAxis, QAbstract3DSeries, QSurfaceDataItem
  from . import QSurfaceDataProxy
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstract3DAxis = WAIT['QtDataVisualization:QAbstract3DAxis']
  QAbstract3DSeries = WAIT['QtDataVisualization:QAbstract3DSeries']
  QSurfaceDataItem = WAIT['QtDataVisualization:QSurfaceDataItem']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSurfaceDataProxyPrivate(QAbstractDataProxyPrivate):
  """
  The cute side of Qt's QSurfaceDataProxyPrivate: a plain Python object
  standing in front of one C++ QSurfaceDataProxyPrivate.

  It is built on the cute 'QAbstractDataProxyPrivate', as Qt's
  QSurfaceDataProxyPrivate is built on Qt's QAbstractDataProxyPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QSurfaceDataProxyPrivate that has a ritual and that
  Python can call so far, 13 names in all: 'metaObject', 'resetArray',
  'setRow', 'setItem', 'addRow', 'insertRow', 'removeRows', 'limitValues',
  'isValidValue', 'setSeries', 'qptr', 'clearRow', 'clearArray'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QSurfaceDataProxyPrivate that Python can
  read are attributes, 1 in all: 'm_dataArray'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSurfaceDataProxyPrivate::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QSurfaceDataProxyPrivate::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QSurfaceDataProxyPrivate::~QSurfaceDataProxyPrivate()': the
    destructor: Python never removes a C++ QSurfaceDataProxyPrivate.
  - Qt's 'void QSurfaceDataProxyPrivate::setRows(int rowIndex, const
    QSurfaceDataArray &rows)': names 'QSurfaceDataArray', which has no cute
    class yet.
  - Qt's 'int QSurfaceDataProxyPrivate::addRows(const QSurfaceDataArray
    &rows)': names 'QSurfaceDataArray', which has no cute class yet.
  - Qt's 'void QSurfaceDataProxyPrivate::insertRows(int rowIndex, const
    QSurfaceDataArray &rows)': names 'QSurfaceDataArray', which has no cute
    class yet.
  - Qt's 'writes the data member QSurfaceDataArray *
    QSurfaceDataProxyPrivate::m_dataArray': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 23 functions Qt declares: 2 not a gap; 2 leans on
  'QSurfaceDataProxyPrivate.

  What to expect
  --------------

  - The C++ QSurfaceDataProxyPrivate is created at the first use, not by
    'QSurfaceDataProxyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSurfaceDataProxyPrivate.
  - Qt tells when it has removed the C++ QSurfaceDataProxyPrivate. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QSurfaceDataProxyPrivate that has no cute function yet,
    '__init__', 'addRows', 'insertRows', 'setRows', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSurfaceDataProxyPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'

  #  A C++ QSurfaceDataProxyPrivate Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSurfaceDataProxyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSurfaceDataProxyPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_dataArray = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dataArray.GET
  def _getM_dataArray(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSurfaceDataArray *
    QSurfaceDataProxyPrivate::m_dataArray'.
    """
    #  reads the data member QSurfaceDataArray *
    #      QSurfaceDataProxyPrivate::m_dataArray
    return self.uglySide.call(
        'ritual_get_24QSurfaceDataProxyPrivate11m_dataArray',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSurfaceDataProxyPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxyprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSurfaceDataProxyPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QSurfaceDataProxyPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(float, QAbstract3DAxis)
  @overload(float, NoneType)
  def isValidValue(
      self,
      value: float,
      axis: Optional[QAbstract3DAxis],
  ) -> bool:
    """
    Calls Qt's 'bool QSurfaceDataProxyPrivate::isValidValue(float value,
    QAbstract3DAxis *axis) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxyprivate.html#isValidValue

    Parameters
    ----------

    value : float
      Passed on as it is.

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSurfaceDataProxyPrivate::isValidValue(float value,
    #      QAbstract3DAxis *axis) const
    return self.uglySide.call(
        'ritual_ZNK24QSurfaceDataProxyPrivate12isValidValueEfP15QAbstract3D'
        'Axis',
        value, self._addressOf(axis),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, int)
  @overload(int, NoneType)
  def setRow(self, rowIndex: int, row: Optional[int]) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxyPrivate::setRow(int rowIndex,
    QSurfaceDataRow *row)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxyprivate.html#setRow

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    row : Optional[int]
      The address of a 'QSurfaceDataRow', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QSurfaceDataProxyPrivate::setRow(int rowIndex, QSurfaceDataRow
    #      *row)
    self.uglySide.call(
        'ritual_ZN24QSurfaceDataProxyPrivate6setRowEiP5QListI16QSurfaceData'
        'ItemE',
        rowIndex, row,
    )

  @overload(int, int, QSurfaceDataItem)
  def setItem(
      self,
      rowIndex: int,
      columnIndex: int,
      item: QSurfaceDataItem,
  ) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxyPrivate::setItem(int rowIndex, int
    columnIndex, const QSurfaceDataItem &item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxyprivate.html#setItem

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    columnIndex : int
      Passed on as it is.

    item : QSurfaceDataItem
      Passed on as a value: Qt reads the C++ QSurfaceDataItem, which stays
      Python's own.
    """
    #  void QSurfaceDataProxyPrivate::setItem(int rowIndex, int columnIndex,
    #      const QSurfaceDataItem &item)
    self.uglySide.call(
        'ritual_ZN24QSurfaceDataProxyPrivate7setItemEiiRK16QSurfaceDataItem',
        rowIndex, columnIndex, self._valueOf(item),
    )

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def setSeries(self, series: Optional[QAbstract3DSeries]) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxyPrivate::setSeries(QAbstract3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxyprivate.html#setSeries

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSurfaceDataProxyPrivate::setSeries(QAbstract3DSeries *series)
    ritual = (
        'ritual_ZN24QSurfaceDataProxyPrivate9setSeriesEP17QAbstract3DSeries')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QSurfaceDataProxyPrivate9setSeriesEP17QAbstract3D'
          'Series')
    self.uglySide.call(ritual, self._addressOf(series))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'QSurfaceDataProxyPrivate::QSurfaceDataProxyPrivate(QSurfaceDataProxy
    *q)': leans on 'QSurfaceDataProxyPrivate::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSurfaceDataProxyPrivate.__init__' has no cute function yet. Qt's "
        "'QSurfaceDataProxyPrivate::QSurfaceDataProxyPrivate(QSurfaceDataPro"
        "xy *q)': leans on "
        "'QSurfaceDataProxyPrivate::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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
  @overload(NoneType)
  def resetArray(self, newArray: Optional[int]) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxyPrivate::resetArray(QSurfaceDataArray
    *newArray)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxyprivate.html#resetArray

    Parameters
    ----------

    newArray : Optional[int]
      The address of a 'QSurfaceDataArray', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  void QSurfaceDataProxyPrivate::resetArray(QSurfaceDataArray *newArray)
    self.uglySide.call(
        'ritual_ZN24QSurfaceDataProxyPrivate10resetArrayEP5QListIPS0_I16QSu'
        'rfaceDataItemEE',
        newArray,
    )

  @overload(int)
  @overload(NoneType)
  def addRow(self, row: Optional[int]) -> int:
    """
    Calls Qt's 'int QSurfaceDataProxyPrivate::addRow(QSurfaceDataRow *row)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxyprivate.html#addRow

    Parameters
    ----------

    row : Optional[int]
      The address of a 'QSurfaceDataRow', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  int QSurfaceDataProxyPrivate::addRow(QSurfaceDataRow *row)
    return self.uglySide.call(
        'ritual_ZN24QSurfaceDataProxyPrivate6addRowEP5QListI16QSurfaceDataI'
        'temE',
        row,
    )

  @overload(int, int)
  @overload(int, NoneType)
  def insertRow(self, rowIndex: int, row: Optional[int]) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxyPrivate::insertRow(int rowIndex,
    QSurfaceDataRow *row)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxyprivate.html#insertRow

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    row : Optional[int]
      The address of a 'QSurfaceDataRow', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QSurfaceDataProxyPrivate::insertRow(int rowIndex, QSurfaceDataRow
    #      *row)
    self.uglySide.call(
        'ritual_ZN24QSurfaceDataProxyPrivate9insertRowEiP5QListI16QSurfaceD'
        'ataItemE',
        rowIndex, row,
    )

  @overload(int, int)
  def removeRows(self, rowIndex: int, removeCount: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxyPrivate::removeRows(int rowIndex, int
    removeCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxyprivate.html#removeRows

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    removeCount : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxyPrivate::removeRows(int rowIndex, int
    #      removeCount)
    self.uglySide.call(
        'ritual_ZN24QSurfaceDataProxyPrivate10removeRowsEii',
        rowIndex, removeCount,
    )

  @overload(
      QVector3D, QVector3D, QAbstract3DAxis, QAbstract3DAxis,
      QAbstract3DAxis,
  )
  @overload(QVector3D, QVector3D, QAbstract3DAxis, QAbstract3DAxis, NoneType)
  @overload(QVector3D, QVector3D, QAbstract3DAxis, NoneType, QAbstract3DAxis)
  @overload(QVector3D, QVector3D, QAbstract3DAxis, NoneType, NoneType)
  @overload(QVector3D, QVector3D, NoneType, QAbstract3DAxis, QAbstract3DAxis)
  @overload(QVector3D, QVector3D, NoneType, QAbstract3DAxis, NoneType)
  @overload(QVector3D, QVector3D, NoneType, NoneType, QAbstract3DAxis)
  @overload(QVector3D, QVector3D, NoneType, NoneType, NoneType)
  def limitValues(
      self,
      minValues: QVector3D,
      maxValues: QVector3D,
      axisX: Optional[QAbstract3DAxis],
      axisY: Optional[QAbstract3DAxis],
      axisZ: Optional[QAbstract3DAxis],
  ) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxyPrivate::limitValues(QVector3D
    &minValues, QVector3D &maxValues, QAbstract3DAxis *axisX, QAbstract3DAxis
    *axisY, QAbstract3DAxis *axisZ) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxyprivate.html#limitValues

    Parameters
    ----------

    minValues : QVector3D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    maxValues : QVector3D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    axisX : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    axisY : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    axisZ : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSurfaceDataProxyPrivate::limitValues(QVector3D &minValues,
    #      QVector3D &maxValues, QAbstract3DAxis *axisX, QAbstract3DAxis
    #      *axisY, QAbstract3DAxis *axisZ) const
    self.uglySide.call(
        'ritual_ZNK24QSurfaceDataProxyPrivate11limitValuesER9QVector3DS1_P1'
        '5QAbstract3DAxisS3_S3_',
        self._addressOf(minValues), self._addressOf(maxValues),
        self._addressOf(axisX), self._addressOf(axisY),
        self._addressOf(axisZ),
    )

  def qptr(self) -> Optional[QSurfaceDataProxy]:
    """
    Calls Qt's 'QSurfaceDataProxy *QSurfaceDataProxyPrivate::qptr()'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxyprivate.html#qptr

    Returns
    -------

    Optional[QSurfaceDataProxy]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSurfaceDataProxy *QSurfaceDataProxyPrivate::qptr()
    address = self.uglySide.call(
        'ritual_ZN24QSurfaceDataProxyPrivate4qptrEv',
    )
    from . import QSurfaceDataProxy
    return QSurfaceDataProxy._cuteAt(address)

  @overload(int)
  def clearRow(self, rowIndex: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxyPrivate::clearRow(int rowIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxyprivate.html#clearRow

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxyPrivate::clearRow(int rowIndex)
    self.uglySide.call(
        'ritual_ZN24QSurfaceDataProxyPrivate8clearRowEi', rowIndex,
    )

  def clearArray(self) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxyPrivate::clearArray()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxyprivate.html#clearArray
    """
    #  void QSurfaceDataProxyPrivate::clearArray()
    self.uglySide.call('ritual_ZN24QSurfaceDataProxyPrivate10clearArrayEv')

  @staticmethod
  def addRows(*__, **_) -> Never:
    """
    Qt's 'int QSurfaceDataProxyPrivate::addRows(const QSurfaceDataArray
    &rows)': names 'QSurfaceDataArray', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSurfaceDataProxyPrivate.addRows' has no cute function yet. Qt's "
        "'int QSurfaceDataProxyPrivate::addRows(const QSurfaceDataArray "
        "&rows)': names 'QSurfaceDataArray', which has no cute class yet.")

  @staticmethod
  def insertRows(*__, **_) -> Never:
    """
    Qt's 'void QSurfaceDataProxyPrivate::insertRows(int rowIndex, const
    QSurfaceDataArray &rows)': names 'QSurfaceDataArray', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QSurfaceDataProxyPrivate.insertRows' has no cute function yet. "
        "Qt's 'void QSurfaceDataProxyPrivate::insertRows(int rowIndex, "
        "const QSurfaceDataArray &rows)': names 'QSurfaceDataArray', which "
        "has no cute class yet.")

  @staticmethod
  def setRows(*__, **_) -> Never:
    """
    Qt's 'void QSurfaceDataProxyPrivate::setRows(int rowIndex, const
    QSurfaceDataArray &rows)': names 'QSurfaceDataArray', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QSurfaceDataProxyPrivate.setRows' has no cute function yet. Qt's "
        "'void QSurfaceDataProxyPrivate::setRows(int rowIndex, const "
        "QSurfaceDataArray &rows)': names 'QSurfaceDataArray', which has no "
        "cute class yet.")
