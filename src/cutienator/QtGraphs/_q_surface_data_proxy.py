"""
QSurfaceDataProxy binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/qsurfacedataproxy.h, Qt 6.12.0. Changes made here are lost, save
#  'addRow', 'addRows', 'resetArray', 'itemAt', 'setItem', 'removeRows',
#  'setRow', 'setRows', 'insertRow', 'insertRows', written by hand on
#  2026-12-18 and 2026-12-24, and '_refuseRowLengths', written by hand on
#  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QAbstractDataProxy

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QMetaObject, QPoint
  from . import QSurface3DSeries, QSurfaceDataItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QSurface3DSeries = WAIT['QtGraphs:QSurface3DSeries']
  QSurfaceDataItem = WAIT['QtGraphs:QSurfaceDataItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSurfaceDataProxy(QAbstractDataProxy):
  """
  The cute side of Qt's QSurfaceDataProxy: a plain Python object standing in
  front of one C++ QSurfaceDataProxy.

  It is built on the cute 'QAbstractDataProxy', as Qt's QSurfaceDataProxy is
  built on Qt's QAbstractDataProxy, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSurfaceDataProxy that has a ritual and that Python
  can call so far, 24 names in all: 'metaObject', 'tr', 'series', 'rowCount',
  'columnCount', 'itemAt', 'resetArray', 'setRow', 'setRows', 'setItem',
  'addRow', 'addRows', 'insertRow', 'insertRows', 'removeRows', 'arrayReset',
  'rowsAdded', 'rowsChanged', 'rowsRemoved', 'rowsInserted', 'itemChanged',
  'rowCountChanged', 'columnCountChanged', 'seriesChanged'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSurfaceDataProxy::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QSurfaceDataProxy::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QSurfaceDataProxy::~QSurfaceDataProxy()': the destructor: Python
    never removes a C++ QSurfaceDataProxy.

  What has no ritual
  ------------------

  8 of the 39 functions Qt declares: 6 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QSurfaceDataProxy is created by 'QSurfaceDataProxy(...)' at once,
    as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSurfaceDataProxy.
  - Qt tells when it has removed the C++ QSurfaceDataProxy. Every call on the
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
    Calls Qt's 'QString QSurfaceDataProxy::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#tr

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
    #  QString QSurfaceDataProxy::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGraphs', 'ritual_ZN17QSurfaceDataProxy2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSurfaceDataProxy'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'
  #  The signals Qt declares in QSurfaceDataProxy, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'arrayReset', 'rowsAdded', 'rowsChanged', 'rowsRemoved',
      'rowsInserted', 'itemChanged', 'rowCountChanged', 'columnCountChanged',
      'seriesChanged',
  )

  #  A C++ QSurfaceDataProxy Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSurfaceDataProxy'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSurfaceDataProxy::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSurfaceDataProxy::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QSurfaceDataProxy10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def series(self) -> Optional[QSurface3DSeries]:
    """
    Calls Qt's 'QSurface3DSeries *QSurfaceDataProxy::series() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#series

    Returns
    -------

    Optional[QSurface3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSurface3DSeries *QSurfaceDataProxy::series() const
    address = self.uglySide.call('ritual_ZNK17QSurfaceDataProxy6seriesEv')
    from . import QSurface3DSeries
    return QSurface3DSeries._cuteAt(address)

  def rowCount(self) -> int:
    """
    Calls Qt's 'qsizetype QSurfaceDataProxy::rowCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#rowCount
    """
    #  qsizetype QSurfaceDataProxy::rowCount() const
    return self.uglySide.call('ritual_ZNK17QSurfaceDataProxy8rowCountEv')

  def columnCount(self) -> int:
    """
    Calls Qt's 'qsizetype QSurfaceDataProxy::columnCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#columnCount
    """
    #  qsizetype QSurfaceDataProxy::columnCount() const
    return self.uglySide.call('ritual_ZNK17QSurfaceDataProxy11columnCountEv')

  @overload(int, int)
  def itemAt(self, rowIndex: int, columnIndex: int) -> QSurfaceDataItem:
    """
    Calls Qt's 'const QSurfaceDataItem &QSurfaceDataProxy::itemAt(qsizetype
    rowIndex, qsizetype columnIndex) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#itemAt

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    columnIndex : int
      Passed on as it is.

    Returns
    -------

    QSurfaceDataItem
      A new cute QSurfaceDataItem around the copy Qt gave back. Python owns
      it.

    Raises
    ------

    ValueError
      The proxy is in no series: Qt reads the data of its series, and C++
      ends the program. Or a row is of another length than the others, which
      Qt reads as if each were as long as the first.

    IndexError
      There is no such row, or no such item in it, where C++ reads memory
      that is not its own.
    """
    #  const QSurfaceDataItem &QSurfaceDataProxy::itemAt(qsizetype rowIndex,
    #      qsizetype columnIndex) const
    self._cuteSeries('QSurfaceDataProxy::itemAt')
    self._placeAt(rowIndex, QSurfaceDataProxy.rowCount(self))
    self._placeAt(columnIndex, QSurface3DSeries.dataArray(
        QSurfaceDataProxy.series(self)).at(
        rowIndex).size())
    address = self.uglySide.call(
        'ritual_ZNK17QSurfaceDataProxy6itemAtExx', rowIndex, columnIndex,
    )
    from . import QSurfaceDataItem
    return QSurfaceDataItem._cuteOwning(address)

  @overload(QPoint)
  def itemAt(self, position: QPoint) -> QSurfaceDataItem:
    """
    Calls Qt's 'const QSurfaceDataItem &QSurfaceDataProxy::itemAt(QPoint
    position) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#itemAt

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QSurfaceDataItem
      A new cute QSurfaceDataItem around the copy Qt gave back. Python owns
      it.

    Raises
    ------

    ValueError
      The proxy is in no series: Qt reads the data of its series, and C++
      ends the program. Or a row is of another length than the others, which
      Qt reads as if each were as long as the first.

    IndexError
      There is no such row, or no such item in it, where C++ reads memory
      that is not its own.
    """
    #  const QSurfaceDataItem &QSurfaceDataProxy::itemAt(QPoint position)
    #      const
    self._cuteSeries('QSurfaceDataProxy::itemAt')
    self._placeAt(position.x(), QSurfaceDataProxy.rowCount(self))
    self._placeAt(
        position.y(),
        QSurface3DSeries.dataArray(QSurfaceDataProxy.series(self)).at(
        position.x()).size())
    address = self.uglySide.call(
        'ritual_ZNK17QSurfaceDataProxy6itemAtE6QPoint',
        self._valueOf(position),
    )
    from . import QSurfaceDataItem
    return QSurfaceDataItem._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, QList[QSurfaceDataItem])
  def setRow(self, rowIndex: int, row: QList[QSurfaceDataItem]) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::setRow(qsizetype rowIndex,
    QSurfaceDataRow row)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#setRow

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    row : QList[QSurfaceDataItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Raises
    ------

    ValueError
      The proxy is in no series: Qt reads the data of its series, and C++
      ends the program. Or a row is of another length than the others, which
      Qt reads as if each were as long as the first.

    IndexError
      There is no such row, where C++ writes memory that is not its own.
    """
    #  void QSurfaceDataProxy::setRow(qsizetype rowIndex, QSurfaceDataRow
    #      row)
    self._cuteSeries('QSurfaceDataProxy::setRow')
    self._placeAt(rowIndex, QSurfaceDataProxy.rowCount(self))
    self._refuseRowLengths([row], self, 1)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy6setRowEx5QListI16QSurfaceDataItemE',
        rowIndex, self._valueOf(row),
    )

  @overload(int, QList[QList[QSurfaceDataItem]])
  def setRows(
      self,
      rowIndex: int,
      rows: QList[QList[QSurfaceDataItem]],
  ) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::setRows(qsizetype rowIndex,
    QSurfaceDataArray rows)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#setRows

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    rows : QList[QList[QSurfaceDataItem]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Raises
    ------

    ValueError
      The proxy is in no series: Qt reads the data of its series, and C++
      ends the program. Or a row is of another length than the others, which
      Qt reads as if each were as long as the first.

    IndexError
      The rows from 'rowIndex' on are fewer than those given, or
      'rowIndex' is below 0: C++ writes memory that is not its own.
    """
    #  void QSurfaceDataProxy::setRows(qsizetype rowIndex, QSurfaceDataArray
    #      rows)
    self._cuteSeries('QSurfaceDataProxy::setRows')
    self._checkPart(rowIndex, len(rows), QSurfaceDataProxy.rowCount(self))
    self._refuseRowLengths(rows, self, len(rows))
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy7setRowsEx5QListIS0_I16QSurfaceDataIte'
        'mEE',
        rowIndex, self._valueOf(rows),
    )

  @overload(int, int, QSurfaceDataItem)
  def setItem(
      self,
      rowIndex: int,
      columnIndex: int,
      item: QSurfaceDataItem,
  ) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::setItem(qsizetype rowIndex, qsizetype
    columnIndex, QSurfaceDataItem item)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#setItem

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    columnIndex : int
      Passed on as it is.

    item : QSurfaceDataItem
      Passed on as a value: Qt reads the C++ QSurfaceDataItem, which stays
      Python's own.

    Raises
    ------

    ValueError
      The proxy is in no series: Qt reads the data of its series, and C++
      ends the program. Or a row is of another length than the others, which
      Qt reads as if each were as long as the first.

    IndexError
      There is no such row, or no such item in it, where C++ writes memory
      that is not its own.
    """
    #  void QSurfaceDataProxy::setItem(qsizetype rowIndex, qsizetype
    #      columnIndex, QSurfaceDataItem item)
    self._cuteSeries('QSurfaceDataProxy::setItem')
    self._placeAt(rowIndex, QSurfaceDataProxy.rowCount(self))
    self._placeAt(columnIndex, QSurface3DSeries.dataArray(
        QSurfaceDataProxy.series(self)).at(
        rowIndex).size())
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy7setItemExx16QSurfaceDataItem',
        rowIndex, columnIndex, self._valueOf(item),
    )

  @overload(QPoint, QSurfaceDataItem)
  def setItem(self, position: QPoint, item: QSurfaceDataItem) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::setItem(QPoint position,
    QSurfaceDataItem item)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#setItem

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    item : QSurfaceDataItem
      Passed on as a value: Qt reads the C++ QSurfaceDataItem, which stays
      Python's own.

    Raises
    ------

    ValueError
      The proxy is in no series: Qt reads the data of its series, and C++
      ends the program. Or a row is of another length than the others, which
      Qt reads as if each were as long as the first.

    IndexError
      There is no such row, or no such item in it, where C++ writes memory
      that is not its own.
    """
    #  void QSurfaceDataProxy::setItem(QPoint position, QSurfaceDataItem
    #      item)
    self._cuteSeries('QSurfaceDataProxy::setItem')
    self._placeAt(position.x(), QSurfaceDataProxy.rowCount(self))
    self._placeAt(
        position.y(),
        QSurface3DSeries.dataArray(QSurfaceDataProxy.series(self)).at(
        position.x()).size())
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy7setItemE6QPoint16QSurfaceDataItem',
        self._valueOf(position), self._valueOf(item),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QSurfaceDataProxy::QSurfaceDataProxy(QObject *parent)' at
    once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxy.html#QSurfaceDataProxy

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QSurfaceDataProxy::QSurfaceDataProxy(QObject *parent)
    self._noteCreation(QSurfaceDataProxy, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN17QSurfaceDataProxyC1EP7QObject',
        self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _refuseRowLengths(
      rows: Any,
      proxy: Optional[QSurfaceDataProxy] = None,
      replaced: int = 0,
  ) -> None:
    """
    Refuses a row of another length than the others: Qt reads each as if it
    were as long as the first, and so past the end of a shorter one. Written
    by hand on 2026-12-24 (the ledger's P292), as QtDataVisualization has
    it.

    Parameters
    ----------

    rows : Any
      The rows handed over.

    proxy : Optional[QSurfaceDataProxy]
      The proxy they come into, or None where they are all there are from
      then on.

    replaced : int
      In the place of how many of its rows they come.

    Raises
    ------

    ValueError
      A row is of another length, or holds nothing.
    """
    width = None
    if proxy is not None and (
        QSurfaceDataProxy.rowCount(proxy) > replaced):
      width = QSurfaceDataProxy.columnCount(proxy)
    for index, row in enumerate(rows):
      if width is None:
        width = len(row)
      if len(row) != width or not width:
        infoSpec = """The row at place %d holds %d items, but every row of
        the surface holds %s."""
        info = infoSpec % (index, len(row), width or 'one at least')
        raise ValueError(' '.join(info.split()))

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

  @overload()
  def resetArray(self) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::resetArray()'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#resetArray

    Raises
    ------

    ValueError
      The proxy is in no series: Qt reads the data of its series, and C++
      ends the program. Or a row is of another length than the others, which
      Qt reads as if each were as long as the first.
    """
    #  void QSurfaceDataProxy::resetArray()
    self._cuteSeries('QSurfaceDataProxy::resetArray')
    self.uglySide.call('ritual_ZN17QSurfaceDataProxy10resetArrayEv')

  @overload(QList[QList[QSurfaceDataItem]])
  def resetArray(self, newArray: QList[QList[QSurfaceDataItem]]) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::resetArray(QSurfaceDataArray
    newArray)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#resetArray

    Parameters
    ----------

    newArray : QList[QList[QSurfaceDataItem]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Raises
    ------

    ValueError
      A row is of another length than the others, which Qt reads as if each
      were as long as the first.
    """
    self._refuseRowLengths(newArray)
    #  void QSurfaceDataProxy::resetArray(QSurfaceDataArray newArray)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy10resetArrayE5QListIS0_I16QSurfaceData'
        'ItemEE',
        self._valueOf(newArray),
    )

  @overload(QList[QSurfaceDataItem])
  def addRow(self, row: QList[QSurfaceDataItem]) -> int:
    """
    Calls Qt's 'qsizetype QSurfaceDataProxy::addRow(QSurfaceDataRow row)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#addRow

    Parameters
    ----------

    row : QList[QSurfaceDataItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Raises
    ------

    ValueError
      The proxy is in no series: Qt reads the data of its series, and C++
      ends the program. Or a row is of another length than the others, which
      Qt reads as if each were as long as the first.
    """
    #  qsizetype QSurfaceDataProxy::addRow(QSurfaceDataRow row)
    self._cuteSeries('QSurfaceDataProxy::addRow')
    self._refuseRowLengths([row], self)
    return self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy6addRowE5QListI16QSurfaceDataItemE',
        self._valueOf(row),
    )

  @overload(QList[QList[QSurfaceDataItem]])
  def addRows(self, rows: QList[QList[QSurfaceDataItem]]) -> int:
    """
    Calls Qt's 'qsizetype QSurfaceDataProxy::addRows(QSurfaceDataArray
    rows)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#addRows

    Parameters
    ----------

    rows : QList[QList[QSurfaceDataItem]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Raises
    ------

    ValueError
      The proxy is in no series: Qt reads the data of its series, and C++
      ends the program. Or a row is of another length than the others, which
      Qt reads as if each were as long as the first.
    """
    #  qsizetype QSurfaceDataProxy::addRows(QSurfaceDataArray rows)
    self._cuteSeries('QSurfaceDataProxy::addRows')
    self._refuseRowLengths(rows, self)
    return self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy7addRowsE5QListIS0_I16QSurfaceDataItem'
        'EE',
        self._valueOf(rows),
    )

  @overload(int, QList[QSurfaceDataItem])
  def insertRow(self, rowIndex: int, row: QList[QSurfaceDataItem]) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::insertRow(qsizetype rowIndex,
    QSurfaceDataRow row)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#insertRow

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    row : QList[QSurfaceDataItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Raises
    ------

    ValueError
      The proxy is in no series: Qt reads the data of its series, and C++
      ends the program. Or a row is of another length than the others, which
      Qt reads as if each were as long as the first.

    IndexError
      The place is below 0 or past the last row, where C++ moves memory that
      is not its own.
    """
    #  void QSurfaceDataProxy::insertRow(qsizetype rowIndex, QSurfaceDataRow
    #      row)
    self._cuteSeries('QSurfaceDataProxy::insertRow')
    self._refuseRowLengths([row], self)
    self._checkPart(rowIndex, 0, QSurfaceDataProxy.rowCount(self))
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy9insertRowEx5QListI16QSurfaceDataItemE',
        rowIndex, self._valueOf(row),
    )

  @overload(int, QList[QList[QSurfaceDataItem]])
  def insertRows(
      self,
      rowIndex: int,
      rows: QList[QList[QSurfaceDataItem]],
  ) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::insertRows(qsizetype rowIndex,
    QSurfaceDataArray rows)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#insertRows

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    rows : QList[QList[QSurfaceDataItem]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Raises
    ------

    ValueError
      The proxy is in no series: Qt reads the data of its series, and C++
      ends the program. Or a row is of another length than the others, which
      Qt reads as if each were as long as the first.

    IndexError
      The place is below 0 or past the last row, where C++ moves memory that
      is not its own.
    """
    #  void QSurfaceDataProxy::insertRows(qsizetype rowIndex,
    #      QSurfaceDataArray rows)
    self._cuteSeries('QSurfaceDataProxy::insertRows')
    self._refuseRowLengths(rows, self)
    self._checkPart(rowIndex, 0, QSurfaceDataProxy.rowCount(self))
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy10insertRowsEx5QListIS0_I16QSurfaceDat'
        'aItemEE',
        rowIndex, self._valueOf(rows),
    )

  @overload(int, int)
  def removeRows(self, rowIndex: int, removeCount: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::removeRows(qsizetype rowIndex,
    qsizetype removeCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#removeRows

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    removeCount : int
      Passed on as it is.

    Raises
    ------

    IndexError
      'rowIndex' is below 0, where C++ writes before its rows.
    """
    #  void QSurfaceDataProxy::removeRows(qsizetype rowIndex, qsizetype
    #      removeCount)
    if rowIndex < 0:
      infoSpec = """There is no row %d: Qt would write before its
      first."""
      raise IndexError(' '.join((infoSpec % rowIndex).split()))
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy10removeRowsExx', rowIndex, removeCount,
    )

  def arrayReset(self) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::arrayReset()'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#arrayReset
    """
    #  void QSurfaceDataProxy::arrayReset()
    self.uglySide.call('ritual_ZN17QSurfaceDataProxy10arrayResetEv')

  @overload(int, int)
  def rowsAdded(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::rowsAdded(qsizetype startIndex,
    qsizetype count)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#rowsAdded

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::rowsAdded(qsizetype startIndex, qsizetype
    #      count)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy9rowsAddedExx', startIndex, count,
    )

  @overload(int, int)
  def rowsChanged(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::rowsChanged(qsizetype startIndex,
    qsizetype count)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#rowsChanged

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::rowsChanged(qsizetype startIndex, qsizetype
    #      count)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy11rowsChangedExx', startIndex, count,
    )

  @overload(int, int)
  def rowsRemoved(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::rowsRemoved(qsizetype startIndex,
    qsizetype count)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#rowsRemoved

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::rowsRemoved(qsizetype startIndex, qsizetype
    #      count)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy11rowsRemovedExx', startIndex, count,
    )

  @overload(int, int)
  def rowsInserted(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::rowsInserted(qsizetype startIndex,
    qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxy.html#rowsInserted

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::rowsInserted(qsizetype startIndex, qsizetype
    #      count)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy12rowsInsertedExx', startIndex, count,
    )

  @overload(int, int)
  def itemChanged(self, rowIndex: int, columnIndex: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::itemChanged(qsizetype rowIndex,
    qsizetype columnIndex)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#itemChanged

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    columnIndex : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::itemChanged(qsizetype rowIndex, qsizetype
    #      columnIndex)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy11itemChangedExx',
        rowIndex, columnIndex,
    )

  @overload(int)
  def rowCountChanged(self, count: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::rowCountChanged(qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxy.html#rowCountChanged

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::rowCountChanged(qsizetype count)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy15rowCountChangedEx', count,
    )

  @overload(int)
  def columnCountChanged(self, count: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::columnCountChanged(qsizetype count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxy.html#columnCountChanged

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::columnCountChanged(qsizetype count)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy18columnCountChangedEx', count,
    )

  @overload(QSurface3DSeries)
  @overload(NoneType)
  def seriesChanged(self, series: Optional[QSurface3DSeries]) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::seriesChanged(QSurface3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxy.html#seriesChanged

    Parameters
    ----------

    series : Optional[QSurface3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSurfaceDataProxy::seriesChanged(QSurface3DSeries *series)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy13seriesChangedEP16QSurface3DSeries',
        self._addressOf(series),
    )
