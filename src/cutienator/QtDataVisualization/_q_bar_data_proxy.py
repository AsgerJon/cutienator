"""
QBarDataProxy binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/qbardataproxy.h, Qt 6.12.0. Changes made here are
#  lost, save '_barDataArrayOf', '_barDataKinds', '_refuseBarRowPlace',
#  'addRows', 'insertRows', 'setRows', written by hand on 2026-12-07, and
#  'addRow', 'insertRow', 'setRow', 'resetArray', 'rowAt', 'itemAt',
#  'setItem', 'removeRows', '_barDataRowOf', '_newBarDataRow',
#  '_newBarDataArray', '_barRowSize', written by hand on 2026-12-22, and
#  'array', '_barRowsHeld', '_barRowCopy', '_barRowsGiven', '_barRowHeld',
#  written by hand on 2026-12-22, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals, SoughtUgly, Ugly
from ..QtCore import QObject, QStringList
from . import QAbstractDataProxy

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Never, Optional, Tuple, Union

  from ..QtCore import QList, QMetaObject, QPoint
  from . import QBar3DSeries, QBarDataItem, QBarDataRow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBar3DSeries = WAIT['QtDataVisualization:QBar3DSeries']
  QBarDataItem = WAIT['QtDataVisualization:QBarDataItem']
  QPoint = WAIT['QPoint']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBarDataProxy(QAbstractDataProxy):
  """
  The cute side of Qt's QBarDataProxy: a plain Python object standing in
  front of one C++ QBarDataProxy.

  It is built on the cute 'QAbstractDataProxy', as Qt's QBarDataProxy is
  built on Qt's QAbstractDataProxy, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QBarDataProxy that has a ritual and that Python can
  call so far, 30 names in all: 'metaObject', 'tr', 'series', 'rowCount',
  'rowLabels', 'setRowLabels', 'columnLabels', 'setColumnLabels', 'array',
  'rowAt', 'itemAt', 'resetArray', 'setRow', 'setRows', 'setItem', 'addRow',
  'addRows', 'insertRow', 'insertRows', 'removeRows', 'arrayReset',
  'rowsAdded', 'rowsChanged', 'rowsRemoved', 'rowsInserted', 'itemChanged',
  'rowCountChanged', 'rowLabelsChanged', 'columnLabelsChanged',
  'seriesChanged'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QBarDataProxy::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QBarDataProxy::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QBarDataProxy::~QBarDataProxy()': the destructor: Python never
    removes a C++ QBarDataProxy.

  What has no ritual
  ------------------

  4 of the 51 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QBarDataProxy is created at the first use, not by
    'QBarDataProxy(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBarDataProxy.
  - Qt tells when it has removed the C++ QBarDataProxy. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'addRows', 'insertRows' and 'setRows' take Qt's QBarDataArray, which
    Python names 'QList[QList[QBarDataItem]]', or a list or tuple of rows,
    each a QBarDataRow, 'QList[QBarDataItem]', or a list or tuple of
    QBarDataItem. Qt takes each row for its own, as in C++. A row handed
    twice, or one the proxy holds already, is refused with 'ValueError',
    and a place with no room for the rows with 'IndexError', where Qt only
    asserts.
  - 'addRow', 'insertRow' and 'setRow' take one such row, and 'resetArray'
    such rows, and give Qt new ones of its own: a QBarDataRow handed to one
    of these stays the program's, and may be handed over again. An int is
    refused: no function takes an address. In a list a number is a bar, as
    C++ makes one of it: 'proxy.addRow([1.0, 2.5])'.
  - A row or an item there is none at is refused with 'IndexError', where Qt
    only asserts.
  - A QBarDataRow the program handed to 'addRows', 'insertRows' or
    'setRows' stands at Qt's own row. It is looked for among those of the
    proxy before each use, and raises 'RuntimeError' once Qt has removed it.
  - 'array' and 'rowAt' give copies, which outlast the rows of the proxy.
    Both written by hand on 2026-12-22 (the ledger's P215).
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
    Calls Qt's 'QString QBarDataProxy::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#tr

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
    #  QString QBarDataProxy::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN13QBarDataProxy2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBarDataProxy'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'
  #  The signals Qt declares in QBarDataProxy, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = (
      'arrayReset', 'rowsAdded', 'rowsChanged', 'rowsRemoved',
      'rowsInserted', 'itemChanged', 'rowCountChanged', 'rowLabelsChanged',
      'columnLabelsChanged', 'seriesChanged',
  )

  #  A C++ QBarDataProxy Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QBarDataProxy'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QBarDataProxy::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QBarDataProxy::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QBarDataProxy10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def series(self) -> Optional[QBar3DSeries]:
    """
    Calls Qt's 'QBar3DSeries *QBarDataProxy::series() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#series

    Returns
    -------

    Optional[QBar3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBar3DSeries *QBarDataProxy::series() const
    address = self.uglySide.call('ritual_ZNK13QBarDataProxy6seriesEv')
    from . import QBar3DSeries
    return QBar3DSeries._cuteAt(address)

  def rowCount(self) -> int:
    """
    Calls Qt's 'int QBarDataProxy::rowCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#rowCount
    """
    #  int QBarDataProxy::rowCount() const
    return self.uglySide.call('ritual_ZNK13QBarDataProxy8rowCountEv')

  def rowLabels(self) -> QStringList:
    """
    Calls Qt's 'QStringList QBarDataProxy::rowLabels() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#rowLabels

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QBarDataProxy::rowLabels() const
    address = self.uglySide.call('ritual_ZNK13QBarDataProxy9rowLabelsEv')
    return QStringList._cuteOwning(address)

  def columnLabels(self) -> QStringList:
    """
    Calls Qt's 'QStringList QBarDataProxy::columnLabels() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#columnLabels

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QBarDataProxy::columnLabels() const
    address = self.uglySide.call('ritual_ZNK13QBarDataProxy12columnLabelsEv')
    return QStringList._cuteOwning(address)

  def array(self) -> Tuple[Optional[QBarDataRow], ...]:
    """
    Calls Qt's 'const QBarDataArray *QBarDataProxy::array() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#array

    Returns
    -------

    Tuple[Optional[QBarDataRow], ...]
      A copy of each row, a QBarDataRow, or None for one with no bars.
      Python owns them: a change of one changes nothing of the graph, and it
      stays as it is when Qt removes the row.
    """
    #  const QBarDataArray *QBarDataProxy::array() const
    return (*(self._barRowCopy(row) for row in self._barRowsHeld()),)

  @overload(int)
  def rowAt(self, rowIndex: int) -> Optional[QBarDataRow]:
    """
    Calls Qt's 'const QBarDataRow *QBarDataProxy::rowAt(int rowIndex) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#rowAt

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    Returns
    -------

    Optional[QBarDataRow]
      A copy of the row, which Python owns, or None for one with no bars; see
      'array'.

    Raises
    ------

    IndexError
      There is no such row, where C++ reads memory that is not its own.
    """
    #  const QBarDataRow *QBarDataProxy::rowAt(int rowIndex) const
    return self._barRowCopy(self._barRowHeld(rowIndex))

  @overload(int, int)
  def itemAt(
      self,
      rowIndex: int,
      columnIndex: int,
  ) -> QBarDataItem:
    """
    Calls Qt's 'const QBarDataItem *QBarDataProxy::itemAt(int rowIndex, int
    columnIndex) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#itemAt

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    columnIndex : int
      Passed on as it is.

    Returns
    -------

    QBarDataItem
      A copy of the item, which Python owns. Qt gives the place of the item
      in its row, to read and not to write, which is gone once the row is; an
      item is changed by 'setItem'.

    Raises
    ------

    IndexError
      There is no such row, or no such item in it, where C++ reads memory
      that is not its own.
    """
    #  const QBarDataItem *QBarDataProxy::itemAt(int rowIndex, int
    #      columnIndex) const
    self._placeAt(columnIndex, self._barRowSize(rowIndex))
    address = self.uglySide.call(
        'ritual_ZNK13QBarDataProxy6itemAtEii', rowIndex, columnIndex,
    )
    from . import QBarDataItem
    return QBarDataItem(QBarDataItem._cuteInside(address, self))

  @overload(QPoint)
  def itemAt(self, position: QPoint) -> QBarDataItem:
    """
    Calls Qt's 'const QBarDataItem *QBarDataProxy::itemAt(const QPoint
    &position) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#itemAt

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QBarDataItem
      A copy of the item, which Python owns. Qt gives the place of the item
      in its row, to read and not to write, which is gone once the row is; an
      item is changed by 'setItem'.

    Raises
    ------

    IndexError
      There is no such row, or no such item in it, where C++ reads memory
      that is not its own.
    """
    #  const QBarDataItem *QBarDataProxy::itemAt(const QPoint &position)
    #      const
    self._placeAt(position.y(), self._barRowSize(position.x()))
    address = self.uglySide.call(
        'ritual_ZNK13QBarDataProxy6itemAtERK6QPoint',
        self._valueOf(position),
    )
    from . import QBarDataItem
    return QBarDataItem(QBarDataItem._cuteInside(address, self))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QStringList)
  def setRowLabels(self, labels: QStringList) -> None:
    """
    Calls Qt's 'void QBarDataProxy::setRowLabels(const QStringList &labels)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#setRowLabels

    Parameters
    ----------

    labels : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QBarDataProxy::setRowLabels(const QStringList &labels)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy12setRowLabelsERK5QListI7QStringE',
        self._valueOf(labels),
    )

  @overload(QStringList)
  def setColumnLabels(self, labels: QStringList) -> None:
    """
    Calls Qt's 'void QBarDataProxy::setColumnLabels(const QStringList
    &labels)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#setColumnLabels

    Parameters
    ----------

    labels : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QBarDataProxy::setColumnLabels(const QStringList &labels)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy15setColumnLabelsERK5QListI7QStringE',
        self._valueOf(labels),
    )

  @overload(int, list)
  @overload(int, tuple)
  @overload(int, CuteMixin)
  @overload(int, NoneType)
  def setRow(
      self,
      rowIndex: int,
      row: Optional[Union[QList, list, tuple]],
  ) -> None:
    """
    Calls Qt's 'void QBarDataProxy::setRow(int rowIndex, QBarDataRow *row)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#setRow

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    row : Optional[Union[QList, list, tuple]]
      The row: a QBarDataRow, 'QList[QBarDataItem]', or a list or tuple of
      QBarDataItem. Qt is given a new row of its own holding them, so what
      is handed over stays the program's. None is a row with no bars.

    Raises
    ------

    TypeException
      'row' is of another type, as an int, which is no address here.

    TypeError
      'row' holds something else than QBarDataItem.

    IndexError
      The proxy has no such row, where C++ reads and writes memory that is
      not its own.
    """
    #  void QBarDataProxy::setRow(int rowIndex, QBarDataRow *row)
    self._refuseBarRowPlace(rowIndex, 1, False)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy6setRowEiP5QListI12QBarDataItemE',
        rowIndex, self._barDataRowOf(row),
    )

  @overload(int, list, str)
  @overload(int, tuple, str)
  @overload(int, CuteMixin, str)
  @overload(int, NoneType, str)
  def setRow(
      self,
      rowIndex: int,
      row: Optional[Union[QList, list, tuple]],
      label: str,
  ) -> None:
    """
    Calls Qt's 'void QBarDataProxy::setRow(int rowIndex, QBarDataRow *row,
    const QString &label)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#setRow

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    row : Optional[Union[QList, list, tuple]]
      The row: a QBarDataRow, 'QList[QBarDataItem]', or a list or tuple of
      QBarDataItem. Qt is given a new row of its own holding them, so what
      is handed over stays the program's. None is a row with no bars.

    label : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    TypeException
      'row' is of another type, as an int, which is no address here.

    TypeError
      'row' holds something else than QBarDataItem.

    IndexError
      The proxy has no such row, where C++ reads and writes memory that is
      not its own.
    """
    #  void QBarDataProxy::setRow(int rowIndex, QBarDataRow *row, const
    #      QString &label)
    self._refuseBarRowPlace(rowIndex, 1, False)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy6setRowEiP5QListI12QBarDataItemERK7QString',
        rowIndex, self._barDataRowOf(row), label,
    )

  @overload(int, int, QBarDataItem)
  def setItem(
      self,
      rowIndex: int,
      columnIndex: int,
      item: QBarDataItem,
  ) -> None:
    """
    Calls Qt's 'void QBarDataProxy::setItem(int rowIndex, int columnIndex,
    const QBarDataItem &item)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#setItem

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    columnIndex : int
      Passed on as it is.

    item : QBarDataItem
      Passed on as a value: Qt reads the C++ QBarDataItem, which stays
      Python's own.

    Raises
    ------

    IndexError
      There is no such row, or no such item in it, where C++ writes memory
      that is not its own.
    """
    #  void QBarDataProxy::setItem(int rowIndex, int columnIndex, const
    #      QBarDataItem &item)
    self._placeAt(columnIndex, self._barRowSize(rowIndex))
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy7setItemEiiRK12QBarDataItem',
        rowIndex, columnIndex, self._valueOf(item),
    )

  @overload(QPoint, QBarDataItem)
  def setItem(self, position: QPoint, item: QBarDataItem) -> None:
    """
    Calls Qt's 'void QBarDataProxy::setItem(const QPoint &position, const
    QBarDataItem &item)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#setItem

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    item : QBarDataItem
      Passed on as a value: Qt reads the C++ QBarDataItem, which stays
      Python's own.

    Raises
    ------

    IndexError
      There is no such row, or no such item in it, where C++ writes memory
      that is not its own.
    """
    #  void QBarDataProxy::setItem(const QPoint &position, const QBarDataItem
    #      &item)
    self._placeAt(position.y(), self._barRowSize(position.x()))
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy7setItemERK6QPointRK12QBarDataItem',
        self._valueOf(position), self._valueOf(item),
    )

  @staticmethod
  def _barDataKinds() -> Tuple[type, type]:
    """
    Gives the cute classes of Qt's 'QBarDataRow', its 'QList<QBarDataItem>',
    and of its 'QBarDataArray', its 'QList<QBarDataRow *>'. The file of
    QBarDataItem completes them. Written by hand on 2026-12-07, and shorter
    since 2026-12-22 (the ledger's P208): it completed them itself, so that
    no program had them before a proxy took one.
    """
    from . import QBarDataArray, QBarDataRow
    return QBarDataRow, QBarDataArray

  def _barDataArrayOf(
      self,
      rows: Any,
      rowIndex: Optional[int] = None,
      setting: bool = False,
  ) -> Any:
    """
    Gives the QBarDataArray to hand Qt for 'rows', checked, and for
    'insertRows' and 'setRows' checks the place; see
    '_refuseBarRowPlace'. Written by hand on 2026-12-07.

    Qt takes each row of the array for its own and removes it when the
    row leaves the proxy. So a row handed twice, or a row the proxy holds
    already, would be removed twice, and is refused here. A row of
    'setRows' set to the very place the proxy holds it is taken, as Qt
    then leaves it as it is.

    Parameters
    ----------

    rows : Any
      What the cute function was handed: a QBarDataArray, or a list or
      tuple whose every element is a QBarDataRow, or a list or tuple of
      QBarDataItem, which a QBarDataRow is made of.

    rowIndex : Optional[int]
      For 'insertRows' and 'setRows', the place of the first row. None
      for 'addRows'.

    setting : bool
      True for 'setRows', False for the others.

    Raises
    ------

    TypeException
      'rows', or one row in it, is of another type.

    TypeError
      A row of Python holds something else than QBarDataItem.

    ValueError
      A row is handed twice, or a proxy holds it already.

    IndexError
      The place has no room for the rows; see '_refuseBarRowPlace'.
    """
    from worktoy.waitaminute import TypeException
    rowKind, arrayKind = self._barDataKinds()
    if isinstance(rows, arrayKind):
      given = list(rows)
    elif isinstance(rows, (list, tuple)):
      given = []
      for row in rows:
        if isinstance(row, (list, tuple)):
          row = rowKind(row)
        if not isinstance(row, rowKind):
          raise TypeException('row', row, rowKind, list, tuple)
        given.append(row)
    else:
      raise TypeException('rows', rows, arrayKind, list, tuple)
    if rowIndex is not None:
      self._refuseBarRowPlace(rowIndex, len(given), not setting)
    heldAddresses = self._barRowsHeld()
    seen = set()
    for index, row in enumerate(given):
      address = self._valueOf(row)
      if address in seen:
        infoSpec = """The row at place %d is handed twice: Qt takes each
        row for its own, and would remove it twice."""
        raise ValueError(' '.join((infoSpec % index).split()))
      seen.add(address)
      if address not in heldAddresses:
        if row.uglySide.isSought():
          infoSpec = """The row at place %d is held by another proxy already:
          Qt takes each row for its own, and would remove it twice."""
          raise ValueError(' '.join((infoSpec % index).split()))
        continue
      if setting and heldAddresses[rowIndex + index] == address:
        continue
      infoSpec = """The row at place %d is held by the proxy already, at
      place %d: Qt takes each row for its own, and would remove it
      twice."""
      info = infoSpec % (index, heldAddresses.index(address))
      raise ValueError(' '.join(info.split()))
    if isinstance(rows, arrayKind):
      return rows
    return arrayKind(given)

  def _barDataRowOf(self, row: Any) -> Optional[int]:
    """
    Gives the address of a new QBarDataRow holding the bars of the one
    handed to 'addRow', 'insertRow' or 'setRow', for Qt to take for its own
    and to remove. What was handed over stays the program's: it can be
    handed over again, and Qt removes nothing the program still uses.
    Written by hand on 2026-12-22 (the ledger's P208).

    Parameters
    ----------

    row : Any
      A QBarDataRow, or a list or tuple of QBarDataItem. None gives None, a
      row with no bars.

    Raises
    ------

    TypeException
      'row' is of another type, as an int, which is no address here.

    TypeError
      'row' holds something else than QBarDataItem.
    """
    if row is None:
      return None
    return self._giveAddress(self._newBarDataRow(row))

  def _newBarDataRow(self, row: Any) -> Any:
    """Gives a new QBarDataRow, Python's own, holding the bars of 'row'; see
    '_barDataRowOf'. Written by hand on 2026-12-22 (the ledger's P208)."""
    from worktoy.waitaminute import TypeException
    rowKind = self._barDataKinds()[0]
    if not isinstance(row, (rowKind, list, tuple)):
      raise TypeException('row', row, rowKind, list, tuple)
    return rowKind(row)

  def _newBarDataArray(self, rows: Any) -> Optional[int]:
    """
    Gives the address of a new QBarDataArray of new rows, holding the bars
    of the one handed to 'resetArray', for Qt to take for its own, as
    '_barDataRowOf' gives a row. Written by hand on 2026-12-22 (the ledger's
    P208).

    Parameters
    ----------

    rows : Any
      A QBarDataArray, or a list or tuple of rows, each a QBarDataRow or a
      list or tuple of QBarDataItem. None gives None, an array with no
      rows.

    Raises
    ------

    TypeException
      'rows', or one row in it, is of another type, as an int, which is no
      address here.

    TypeError
      A row holds something else than QBarDataItem.
    """
    from worktoy.waitaminute import TypeException
    if rows is None:
      return None
    arrayKind = self._barDataKinds()[1]
    if not isinstance(rows, (arrayKind, list, tuple)):
      raise TypeException('rows', rows, arrayKind, list, tuple)
    return self._giveAddress(
        arrayKind([self._newBarDataRow(row) for row in rows]))

  def _barRowsHeld(self) -> List[Optional[int]]:
    """Gives the address of each row the proxy holds now, None for one
    with no bars. Written by hand on 2026-12-22 (the ledger's P215)."""
    #  const QBarDataArray *QBarDataProxy::array() const
    held = self.uglySide.call('ritual_ZNK13QBarDataProxy5arrayEv')
    if held is None:
      return []
    part, name = 'QtDataVisualization', 'QList_QBarDataItem_ptr'
    size = Rituals.callFrom(part, 'ritual_list_size_%s' % name, held)
    return [Rituals.callFrom(part, 'ritual_list_at_%s' % name, held, place)
            for place in range(size)]

  def _barRowCopy(self, row: Optional[int]) -> Optional[QBarDataRow]:
    """Gives a copy of the row at an address, which Python owns, or None for
    none. Written by hand on 2026-12-22 (the ledger's P215)."""
    if row is None:
      return None
    return self._barDataKinds()[0]._cuteOwning(Rituals.callFrom(
        'QtDataVisualization', 'ritual_cute_bar_data_row_copy', row))

  def _barRowsGiven(self, rows: Any, array: Any) -> None:
    """
    Notes that Qt has the rows of an array from here on. 'addRows' and its
    like call it just before they hand them over, as a function connected to
    a signal of the proxy may have Qt remove them in the very call. The
    QBarDataRow of the program that stands for one is looked for in this
    proxy before each use then, as Qt removes the row when it leaves the
    proxy; see 'SoughtUgly'. A QBarDataArray of the program has the addresses
    of the rows alone, and is of no use any more. Written by hand on
    2026-12-22 (the ledger's P215).

    Parameters
    ----------

    rows : Any
      What the program handed over.

    array : Any
      The QBarDataArray made of it, or that itself.
    """
    for place in range(len(array)):
      address = array.uglySide.call(
          'ritual_list_at_QList_QBarDataItem_ptr', place)
      row = Ugly.sideAt(address)
      if row is not None and isinstance(row.uglySide, SoughtUgly):
        row.uglySide.reachThrough(self, 'bar row')
    if rows is array:
      rows._endLoan(
          "Qt has the rows of it now, and 'array' of the proxy gives them")

  def _barRowHeld(self, rowIndex: int) -> Optional[int]:
    """Gives the address of a row of the proxy, None for one with no bars.
    IndexError where there is no such row. Written by hand on 2026-12-22 (the
    ledger's P215)."""
    #  const QBarDataRow *QBarDataProxy::rowAt(int rowIndex) const
    self._placeAt(rowIndex, QBarDataProxy.rowCount(self))
    return self.uglySide.call('ritual_ZNK13QBarDataProxy5rowAtEi', rowIndex)

  def _barRowSize(self, rowIndex: int) -> int:
    """Gives how many bars a row has, 0 for one that is no row, for the
    functions of Qt that read or write a bar without a look. IndexError
    where the proxy has no such row. Written by hand on 2026-12-22 (the
    ledger's P208)."""
    row = self._barRowHeld(rowIndex)
    if row is None:
      return 0
    return Rituals.callFrom(
        'QtDataVisualization', 'ritual_list_size_QBarDataItem', row)

  def _refuseBarRowPlace(
      self,
      rowIndex: int,
      count: int,
      inserting: bool,
  ) -> None:
    """
    Refuses a place Qt's 'insertRows' or 'setRows' has no room at, where
    Qt only asserts, and a build of Qt without assertions writes outside
    its array. Written by hand on 2026-12-07.

    Raises
    ------

    IndexError
      'insertRows' is given a place before the first row or after the
      last, or 'setRows' a place where the rows run past the last row.
    """
    rowCount = QBarDataProxy.rowCount(self)
    if inserting and not 0 <= rowIndex <= rowCount:
      infoSpec = """The proxy has %d rows, and rows are inserted at a
      place from 0 to %d, but the place given is %d."""
      info = infoSpec % (rowCount, rowCount, rowIndex)
      raise IndexError(' '.join(info.split()))
    if not inserting and not 0 <= rowIndex <= rowCount - count:
      infoSpec = """The proxy has %d rows, and %d rows set from place %d
      run past the last."""
      info = infoSpec % (rowCount, count, rowIndex)
      raise IndexError(' '.join(info.split()))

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
    Calls Qt's 'QBarDataProxy::QBarDataProxy(QObject *parent)' at once: Qt
    watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#QBarDataProxy

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QBarDataProxy::QBarDataProxy(QObject *parent)
    self._noteCreation(QBarDataProxy, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN13QBarDataProxyC1EP7QObject',
        self._addressOf(parent),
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

  @overload()
  def resetArray(self) -> None:
    """
    Calls Qt's 'void QBarDataProxy::resetArray()'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#resetArray
    """
    #  void QBarDataProxy::resetArray()
    self.uglySide.call('ritual_ZN13QBarDataProxy10resetArrayEv')

  @overload(list)
  @overload(tuple)
  @overload(CuteMixin)
  @overload(NoneType)
  def resetArray(
      self,
      newArray: Optional[Union[QList, list, tuple]],
  ) -> None:
    """
    Calls Qt's 'void QBarDataProxy::resetArray(QBarDataArray *newArray)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#resetArray

    Parameters
    ----------

    newArray : Optional[Union[QList, list, tuple]]
      The rows: a QBarDataArray, 'QList[QList[QBarDataItem]]', or a list or
      tuple of rows, each a QBarDataRow or a list or tuple of QBarDataItem.
      Qt is given a new array of new rows, so what is handed over stays the
      program's. None is an array with no rows.

    Raises
    ------

    TypeException
      'newArray', or one row in it, is of another type, as an int, which is
      no address here.

    TypeError
      A row holds something else than QBarDataItem.
    """
    #  void QBarDataProxy::resetArray(QBarDataArray *newArray)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy10resetArrayEP5QListIPS0_I12QBarDataItemEE',
        self._newBarDataArray(newArray),
    )

  @overload(list, QStringList, QStringList)
  @overload(tuple, QStringList, QStringList)
  @overload(CuteMixin, QStringList, QStringList)
  @overload(NoneType, QStringList, QStringList)
  def resetArray(
      self,
      newArray: Optional[Union[QList, list, tuple]],
      rowLabels: QStringList,
      columnLabels: QStringList,
  ) -> None:
    """
    Calls Qt's 'void QBarDataProxy::resetArray(QBarDataArray *newArray, const
    QStringList &rowLabels, const QStringList &columnLabels)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#resetArray

    Parameters
    ----------

    newArray : Optional[Union[QList, list, tuple]]
      The rows: a QBarDataArray, 'QList[QList[QBarDataItem]]', or a list or
      tuple of rows, each a QBarDataRow or a list or tuple of QBarDataItem.
      Qt is given a new array of new rows, so what is handed over stays the
      program's. None is an array with no rows.

    rowLabels : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    columnLabels : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Raises
    ------

    TypeException
      'newArray', or one row in it, is of another type, as an int, which is
      no address here.

    TypeError
      A row holds something else than QBarDataItem.
    """
    #  void QBarDataProxy::resetArray(QBarDataArray *newArray, const
    #      QStringList &rowLabels, const QStringList &columnLabels)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy10resetArrayEP5QListIPS0_I12QBarDataItemEE'
        'RKS0_I7QStringES9_',
        self._newBarDataArray(newArray), self._valueOf(rowLabels),
        self._valueOf(columnLabels),
    )

  @overload(list)
  @overload(tuple)
  @overload(CuteMixin)
  @overload(NoneType)
  def addRow(self, row: Optional[Union[QList, list, tuple]]) -> int:
    """
    Calls Qt's 'int QBarDataProxy::addRow(QBarDataRow *row)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#addRow

    Parameters
    ----------

    row : Optional[Union[QList, list, tuple]]
      The row: a QBarDataRow, 'QList[QBarDataItem]', or a list or tuple of
      QBarDataItem. Qt is given a new row of its own holding them, so what
      is handed over stays the program's. None is a row with no bars.

    Raises
    ------

    TypeException
      'row' is of another type, as an int, which is no address here.

    TypeError
      'row' holds something else than QBarDataItem.
    """
    #  int QBarDataProxy::addRow(QBarDataRow *row)
    return self.uglySide.call(
        'ritual_ZN13QBarDataProxy6addRowEP5QListI12QBarDataItemE',
        self._barDataRowOf(row),
    )

  @overload(list, str)
  @overload(tuple, str)
  @overload(CuteMixin, str)
  @overload(NoneType, str)
  def addRow(
      self,
      row: Optional[Union[QList, list, tuple]],
      label: str,
  ) -> int:
    """
    Calls Qt's 'int QBarDataProxy::addRow(QBarDataRow *row, const QString
    &label)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#addRow

    Parameters
    ----------

    row : Optional[Union[QList, list, tuple]]
      The row: a QBarDataRow, 'QList[QBarDataItem]', or a list or tuple of
      QBarDataItem. Qt is given a new row of its own holding them, so what
      is handed over stays the program's. None is a row with no bars.

    label : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    TypeException
      'row' is of another type, as an int, which is no address here.

    TypeError
      'row' holds something else than QBarDataItem.
    """
    #  int QBarDataProxy::addRow(QBarDataRow *row, const QString &label)
    return self.uglySide.call(
        'ritual_ZN13QBarDataProxy6addRowEP5QListI12QBarDataItemERK7QString',
        self._barDataRowOf(row), label,
    )

  @overload(int, list)
  @overload(int, tuple)
  @overload(int, CuteMixin)
  @overload(int, NoneType)
  def insertRow(
      self,
      rowIndex: int,
      row: Optional[Union[QList, list, tuple]],
  ) -> None:
    """
    Calls Qt's 'void QBarDataProxy::insertRow(int rowIndex, QBarDataRow
    *row)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#insertRow

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    row : Optional[Union[QList, list, tuple]]
      The row: a QBarDataRow, 'QList[QBarDataItem]', or a list or tuple of
      QBarDataItem. Qt is given a new row of its own holding them, so what
      is handed over stays the program's. None is a row with no bars.

    Raises
    ------

    TypeException
      'row' is of another type, as an int, which is no address here.

    TypeError
      'row' holds something else than QBarDataItem.

    IndexError
      'rowIndex' is before the first row or after the last, where C++ writes
      into memory that is not its own.
    """
    #  void QBarDataProxy::insertRow(int rowIndex, QBarDataRow *row)
    self._refuseBarRowPlace(rowIndex, 1, True)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy9insertRowEiP5QListI12QBarDataItemE',
        rowIndex, self._barDataRowOf(row),
    )

  @overload(int, list, str)
  @overload(int, tuple, str)
  @overload(int, CuteMixin, str)
  @overload(int, NoneType, str)
  def insertRow(
      self,
      rowIndex: int,
      row: Optional[Union[QList, list, tuple]],
      label: str,
  ) -> None:
    """
    Calls Qt's 'void QBarDataProxy::insertRow(int rowIndex, QBarDataRow *row,
    const QString &label)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#insertRow

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    row : Optional[Union[QList, list, tuple]]
      The row: a QBarDataRow, 'QList[QBarDataItem]', or a list or tuple of
      QBarDataItem. Qt is given a new row of its own holding them, so what
      is handed over stays the program's. None is a row with no bars.

    label : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    TypeException
      'row' is of another type, as an int, which is no address here.

    TypeError
      'row' holds something else than QBarDataItem.

    IndexError
      'rowIndex' is before the first row or after the last, where C++ writes
      into memory that is not its own.
    """
    #  void QBarDataProxy::insertRow(int rowIndex, QBarDataRow *row, const
    #      QString &label)
    self._refuseBarRowPlace(rowIndex, 1, True)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy9insertRowEiP5QListI12QBarDataItemERK7QStr'
        'ing',
        rowIndex, self._barDataRowOf(row), label,
    )

  @overload(int, int)
  @overload(int, int, bool)
  def removeRows(
      self,
      rowIndex: int,
      removeCount: int,
      removeLabels: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QBarDataProxy::removeRows(int rowIndex, int removeCount,
    bool removeLabels)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#removeRows

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    removeCount : int
      Passed on as it is.

    removeLabels : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Raises
    ------

    IndexError
      'rowIndex' is below 0, where C++ writes before its rows.
    """
    #  void QBarDataProxy::removeRows(int rowIndex, int removeCount, bool
    #      removeLabels)
    if rowIndex < 0:
      infoSpec = """There is no row %d: Qt would write before its
      first."""
      raise IndexError(' '.join((infoSpec % rowIndex).split()))
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy10removeRowsEiib',
        rowIndex, removeCount, removeLabels,
    )

  def arrayReset(self) -> None:
    """
    Calls Qt's 'void QBarDataProxy::arrayReset()'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#arrayReset
    """
    #  void QBarDataProxy::arrayReset()
    self.uglySide.call('ritual_ZN13QBarDataProxy10arrayResetEv')

  @overload(int, int)
  def rowsAdded(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QBarDataProxy::rowsAdded(int startIndex, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#rowsAdded

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QBarDataProxy::rowsAdded(int startIndex, int count)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy9rowsAddedEii', startIndex, count,
    )

  @overload(int, int)
  def rowsChanged(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QBarDataProxy::rowsChanged(int startIndex, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#rowsChanged

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QBarDataProxy::rowsChanged(int startIndex, int count)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy11rowsChangedEii', startIndex, count,
    )

  @overload(int, int)
  def rowsRemoved(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QBarDataProxy::rowsRemoved(int startIndex, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#rowsRemoved

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QBarDataProxy::rowsRemoved(int startIndex, int count)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy11rowsRemovedEii', startIndex, count,
    )

  @overload(int, int)
  def rowsInserted(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QBarDataProxy::rowsInserted(int startIndex, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#rowsInserted

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QBarDataProxy::rowsInserted(int startIndex, int count)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy12rowsInsertedEii', startIndex, count,
    )

  @overload(int, int)
  def itemChanged(self, rowIndex: int, columnIndex: int) -> None:
    """
    Calls Qt's 'void QBarDataProxy::itemChanged(int rowIndex, int
    columnIndex)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#itemChanged

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    columnIndex : int
      Passed on as it is.
    """
    #  void QBarDataProxy::itemChanged(int rowIndex, int columnIndex)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy11itemChangedEii', rowIndex, columnIndex,
    )

  @overload(int)
  def rowCountChanged(self, count: int) -> None:
    """
    Calls Qt's 'void QBarDataProxy::rowCountChanged(int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#rowCountChanged

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QBarDataProxy::rowCountChanged(int count)
    self.uglySide.call('ritual_ZN13QBarDataProxy15rowCountChangedEi', count)

  def rowLabelsChanged(self) -> None:
    """
    Calls Qt's 'void QBarDataProxy::rowLabelsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbardataproxy.html#rowLabelsChanged
    """
    #  void QBarDataProxy::rowLabelsChanged()
    self.uglySide.call('ritual_ZN13QBarDataProxy16rowLabelsChangedEv')

  def columnLabelsChanged(self) -> None:
    """
    Calls Qt's 'void QBarDataProxy::columnLabelsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbardataproxy.html#columnLabelsChanged
    """
    #  void QBarDataProxy::columnLabelsChanged()
    self.uglySide.call('ritual_ZN13QBarDataProxy19columnLabelsChangedEv')

  @overload(QBar3DSeries)
  @overload(NoneType)
  def seriesChanged(self, series: Optional[QBar3DSeries]) -> None:
    """
    Calls Qt's 'void QBarDataProxy::seriesChanged(QBar3DSeries *series)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#seriesChanged

    Parameters
    ----------

    series : Optional[QBar3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QBarDataProxy::seriesChanged(QBar3DSeries *series)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy13seriesChangedEP12QBar3DSeries',
        self._addressOf(series),
    )

  @overload(list)
  @overload(tuple)
  @overload(CuteMixin)
  def addRows(self, rows: Union[QList, list, tuple]) -> int:
    """
    Calls Qt's 'int QBarDataProxy::addRows(const QBarDataArray &rows)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#addRows

    Parameters
    ----------

    rows : Union[QList, list, tuple]
      The rows: a QBarDataArray, 'QList[QList[QBarDataItem]]', or a list
      or tuple whose every element is a QBarDataRow,
      'QList[QBarDataItem]', or a list or tuple of QBarDataItem, which a
      QBarDataRow is made of. Qt takes each row for its own, as in C++: a
      QBarDataRow handed over stands at the row Qt holds from then on, and
      raises 'RuntimeError' once Qt has removed that. So does a QBarDataArray
      handed over, at once, as it has the addresses of the rows alone.

    Returns
    -------

    int
      The place of the first row added.

    Raises
    ------

    TypeException
      'rows', or one row in it, is of another type.

    TypeError
      A row of Python holds something else than QBarDataItem.

    ValueError
      A row is handed twice, or the proxy holds it already: Qt would
      remove it twice.
    """
    #  int QBarDataProxy::addRows(const QBarDataArray &rows)
    array = self._barDataArrayOf(rows)
    given = self._valueOf(array)
    self._barRowsGiven(rows, array)
    return self.uglySide.call(
        'ritual_ZN13QBarDataProxy7addRowsERK5QListIPS0_I12QBarDataItemEE',
        given,
    )

  @overload(list, QStringList)
  @overload(tuple, QStringList)
  @overload(CuteMixin, QStringList)
  def addRows(
      self,
      rows: Union[QList, list, tuple],
      labels: QStringList,
  ) -> int:
    """
    Calls Qt's 'int QBarDataProxy::addRows(const QBarDataArray &rows, const
    QStringList &labels)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#addRows

    Parameters
    ----------

    rows : Union[QList, list, tuple]
      The rows: a QBarDataArray, 'QList[QList[QBarDataItem]]', or a list
      or tuple whose every element is a QBarDataRow,
      'QList[QBarDataItem]', or a list or tuple of QBarDataItem, which a
      QBarDataRow is made of. Qt takes each row for its own, as in C++: a
      QBarDataRow handed over stands at the row Qt holds from then on, and
      raises 'RuntimeError' once Qt has removed that. So does a QBarDataArray
      handed over, at once, as it has the addresses of the rows alone.

    labels : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays
      Python's own. A list or tuple of Python is made into one first, and
      refused when an element does not fit.

    Returns
    -------

    int
      The place of the first row added.

    Raises
    ------

    TypeException
      'rows', or one row in it, is of another type.

    TypeError
      A row of Python holds something else than QBarDataItem.

    ValueError
      A row is handed twice, or the proxy holds it already: Qt would
      remove it twice.
    """
    #  int QBarDataProxy::addRows(const QBarDataArray &rows, const
    #      QStringList &labels)
    array = self._barDataArrayOf(rows)
    given = self._valueOf(array)
    self._barRowsGiven(rows, array)
    return self.uglySide.call(
        'ritual_ZN13QBarDataProxy7addRowsERK5QListIPS0_I12QBarDataItemEE'
        'RKS0_I7QStringE',
        given, self._valueOf(labels),
    )

  @overload(int, list)
  @overload(int, tuple)
  @overload(int, CuteMixin)
  def insertRows(
      self,
      rowIndex: int,
      rows: Union[QList, list, tuple],
  ) -> None:
    """
    Calls Qt's 'void QBarDataProxy::insertRows(int rowIndex, const
    QBarDataArray &rows)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#insertRows

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    rows : Union[QList, list, tuple]
      The rows: a QBarDataArray, 'QList[QList[QBarDataItem]]', or a list
      or tuple whose every element is a QBarDataRow,
      'QList[QBarDataItem]', or a list or tuple of QBarDataItem, which a
      QBarDataRow is made of. Qt takes each row for its own, as in C++: a
      QBarDataRow handed over stands at the row Qt holds from then on, and
      raises 'RuntimeError' once Qt has removed that. So does a QBarDataArray
      handed over, at once, as it has the addresses of the rows alone.

    Raises
    ------

    TypeException
      'rows', or one row in it, is of another type.

    TypeError
      A row of Python holds something else than QBarDataItem.

    ValueError
      A row is handed twice, or the proxy holds it already: Qt would
      remove it twice.

    IndexError
      'rowIndex' is before the first row or after the last.
    """
    #  void QBarDataProxy::insertRows(int rowIndex, const QBarDataArray
    #      &rows)
    array = self._barDataArrayOf(rows, rowIndex, False)
    given = self._valueOf(array)
    self._barRowsGiven(rows, array)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy10insertRowsEiRK5QListIPS0_I12QBarData'
        'ItemEE',
        rowIndex, given,
    )

  @overload(int, list, QStringList)
  @overload(int, tuple, QStringList)
  @overload(int, CuteMixin, QStringList)
  def insertRows(
      self,
      rowIndex: int,
      rows: Union[QList, list, tuple],
      labels: QStringList,
  ) -> None:
    """
    Calls Qt's 'void QBarDataProxy::insertRows(int rowIndex, const
    QBarDataArray &rows, const QStringList &labels)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#insertRows

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    rows : Union[QList, list, tuple]
      The rows: a QBarDataArray, 'QList[QList[QBarDataItem]]', or a list
      or tuple whose every element is a QBarDataRow,
      'QList[QBarDataItem]', or a list or tuple of QBarDataItem, which a
      QBarDataRow is made of. Qt takes each row for its own, as in C++: a
      QBarDataRow handed over stands at the row Qt holds from then on, and
      raises 'RuntimeError' once Qt has removed that. So does a QBarDataArray
      handed over, at once, as it has the addresses of the rows alone.

    labels : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays
      Python's own. A list or tuple of Python is made into one first, and
      refused when an element does not fit.

    Raises
    ------

    TypeException
      'rows', or one row in it, is of another type.

    TypeError
      A row of Python holds something else than QBarDataItem.

    ValueError
      A row is handed twice, or the proxy holds it already: Qt would
      remove it twice.

    IndexError
      'rowIndex' is before the first row or after the last.
    """
    #  void QBarDataProxy::insertRows(int rowIndex, const QBarDataArray
    #      &rows, const QStringList &labels)
    array = self._barDataArrayOf(rows, rowIndex, False)
    given = self._valueOf(array)
    self._barRowsGiven(rows, array)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy10insertRowsEiRK5QListIPS0_I12QBarData'
        'ItemEERKS0_I7QStringE',
        rowIndex, given, self._valueOf(labels),
    )

  @overload(int, list)
  @overload(int, tuple)
  @overload(int, CuteMixin)
  def setRows(
      self,
      rowIndex: int,
      rows: Union[QList, list, tuple],
  ) -> None:
    """
    Calls Qt's 'void QBarDataProxy::setRows(int rowIndex, const
    QBarDataArray &rows)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#setRows

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    rows : Union[QList, list, tuple]
      The rows: a QBarDataArray, 'QList[QList[QBarDataItem]]', or a list
      or tuple whose every element is a QBarDataRow,
      'QList[QBarDataItem]', or a list or tuple of QBarDataItem, which a
      QBarDataRow is made of. Qt takes each row for its own, as in C++: a
      QBarDataRow handed over stands at the row Qt holds from then on, and
      raises 'RuntimeError' once Qt has removed that. So does a QBarDataArray
      handed over, at once, as it has the addresses of the rows alone.

    Raises
    ------

    TypeException
      'rows', or one row in it, is of another type.

    TypeError
      A row of Python holds something else than QBarDataItem.

    ValueError
      A row is handed twice, or the proxy holds it already: Qt would
      remove it twice.

    IndexError
      The rows set from 'rowIndex' run past the last row.
    """
    #  void QBarDataProxy::setRows(int rowIndex, const QBarDataArray
    #      &rows)
    array = self._barDataArrayOf(rows, rowIndex, True)
    given = self._valueOf(array)
    self._barRowsGiven(rows, array)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy7setRowsEiRK5QListIPS0_I12QBarDataItemEE',
        rowIndex, given,
    )

  @overload(int, list, QStringList)
  @overload(int, tuple, QStringList)
  @overload(int, CuteMixin, QStringList)
  def setRows(
      self,
      rowIndex: int,
      rows: Union[QList, list, tuple],
      labels: QStringList,
  ) -> None:
    """
    Calls Qt's 'void QBarDataProxy::setRows(int rowIndex, const
    QBarDataArray &rows, const QStringList &labels)'.

    Qt's own words: https://doc.qt.io/qt-6/qbardataproxy.html#setRows

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    rows : Union[QList, list, tuple]
      The rows: a QBarDataArray, 'QList[QList[QBarDataItem]]', or a list
      or tuple whose every element is a QBarDataRow,
      'QList[QBarDataItem]', or a list or tuple of QBarDataItem, which a
      QBarDataRow is made of. Qt takes each row for its own, as in C++: a
      QBarDataRow handed over stands at the row Qt holds from then on, and
      raises 'RuntimeError' once Qt has removed that. So does a QBarDataArray
      handed over, at once, as it has the addresses of the rows alone.

    labels : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays
      Python's own. A list or tuple of Python is made into one first, and
      refused when an element does not fit.

    Raises
    ------

    TypeException
      'rows', or one row in it, is of another type.

    TypeError
      A row of Python holds something else than QBarDataItem.

    ValueError
      A row is handed twice, or the proxy holds it already: Qt would
      remove it twice.

    IndexError
      The rows set from 'rowIndex' run past the last row.
    """
    #  void QBarDataProxy::setRows(int rowIndex, const QBarDataArray
    #      &rows, const QStringList &labels)
    array = self._barDataArrayOf(rows, rowIndex, True)
    given = self._valueOf(array)
    self._barRowsGiven(rows, array)
    self.uglySide.call(
        'ritual_ZN13QBarDataProxy7setRowsEiRK5QListIPS0_I12QBarDataItemEE'
        'RKS0_I7QStringE',
        rowIndex, given, self._valueOf(labels),
    )
