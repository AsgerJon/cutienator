"""
QSurfaceDataProxy binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/qsurfacedataproxy.h, Qt 6.12.0. Changes made here are
#  lost, save '_refuseSurfaceRowPlace', '_surfaceDataArrayOf',
#  '_surfaceDataKinds', 'addRows', 'insertRows', 'setRows', written by hand
#  on 2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QAbstractDataProxy

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Tuple, Union

  from ..QtCore import QList, QMetaObject, QPoint
  from . import QSurface3DSeries, QSurfaceDataItem, QSurfaceDataProxyPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QSurface3DSeries = WAIT['QtDataVisualization:QSurface3DSeries']
  QSurfaceDataItem = WAIT['QtDataVisualization:QSurfaceDataItem']
  QSurfaceDataProxyPrivate = WAIT['QtDataVisualization:QSurfaceDataProxyPrivate']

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
  can call so far, 27 names in all: 'metaObject', 'tr', 'series', 'rowCount',
  'columnCount', 'array', 'itemAt', 'resetArray', 'setRow', 'setRows',
  'setItem', 'addRow', 'addRows', 'insertRow', 'insertRows', 'removeRows',
  'arrayReset', 'rowsAdded', 'rowsChanged', 'rowsRemoved', 'rowsInserted',
  'itemChanged', 'rowCountChanged', 'columnCountChanged', 'seriesChanged',
  'dptr', 'dptrc'. It can be made from Python, in 2 ways; see '__init__'.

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

  4 of the 38 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QSurfaceDataProxy is created at the first use, not by
    'QSurfaceDataProxy(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSurfaceDataProxy.
  - Qt tells when it has removed the C++ QSurfaceDataProxy. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'addRows', 'insertRows' and 'setRows' take Qt's QSurfaceDataArray,
    which Python names 'QList[QList[QSurfaceDataItem]]', or a list or tuple
    of rows, each a QSurfaceDataRow, 'QList[QSurfaceDataItem]', or a list
    or tuple of QSurfaceDataItem. Qt takes each row for its own, as in
    C++. A row handed twice, one the proxy holds already, or one of another
    length than the rows of the proxy is refused with 'ValueError', and a
    place with no room for the rows with 'IndexError', where Qt only
    asserts.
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
        'QtDataVisualization', 'ritual_ZN17QSurfaceDataProxy2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSurfaceDataProxy'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'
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
    Calls Qt's 'int QSurfaceDataProxy::rowCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#rowCount
    """
    #  int QSurfaceDataProxy::rowCount() const
    return self.uglySide.call('ritual_ZNK17QSurfaceDataProxy8rowCountEv')

  def columnCount(self) -> int:
    """
    Calls Qt's 'int QSurfaceDataProxy::columnCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#columnCount
    """
    #  int QSurfaceDataProxy::columnCount() const
    return self.uglySide.call('ritual_ZNK17QSurfaceDataProxy11columnCountEv')

  def array(self) -> Optional[int]:
    """
    Calls Qt's 'const QSurfaceDataArray *QSurfaceDataProxy::array() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#array

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const QSurfaceDataArray *', as a number;
      None when Qt gave back no address.
    """
    #  const QSurfaceDataArray *QSurfaceDataProxy::array() const
    return self.uglySide.call('ritual_ZNK17QSurfaceDataProxy5arrayEv')

  @overload(int, int)
  def itemAt(
      self,
      rowIndex: int,
      columnIndex: int,
  ) -> Optional[QSurfaceDataItem]:
    """
    Calls Qt's 'const QSurfaceDataItem *QSurfaceDataProxy::itemAt(int
    rowIndex, int columnIndex) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#itemAt

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    columnIndex : int
      Passed on as it is.

    Returns
    -------

    Optional[QSurfaceDataItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QSurfaceDataItem *QSurfaceDataProxy::itemAt(int rowIndex, int
    #      columnIndex) const
    address = self.uglySide.call(
        'ritual_ZNK17QSurfaceDataProxy6itemAtEii', rowIndex, columnIndex,
    )
    from . import QSurfaceDataItem
    return QSurfaceDataItem._cuteAt(address)

  @overload(QPoint)
  def itemAt(self, position: QPoint) -> Optional[QSurfaceDataItem]:
    """
    Calls Qt's 'const QSurfaceDataItem *QSurfaceDataProxy::itemAt(const
    QPoint &position) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#itemAt

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    Optional[QSurfaceDataItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QSurfaceDataItem *QSurfaceDataProxy::itemAt(const QPoint
    #      &position) const
    address = self.uglySide.call(
        'ritual_ZNK17QSurfaceDataProxy6itemAtERK6QPoint',
        self._valueOf(position),
    )
    from . import QSurfaceDataItem
    return QSurfaceDataItem._cuteAt(address)

  def dptrc(self) -> Optional[QSurfaceDataProxyPrivate]:
    """
    Calls Qt's 'const QSurfaceDataProxyPrivate *QSurfaceDataProxy::dptrc()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#dptrc

    Returns
    -------

    Optional[QSurfaceDataProxyPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QSurfaceDataProxyPrivate *QSurfaceDataProxy::dptrc() const
    address = self.uglySide.call('ritual_ZNK17QSurfaceDataProxy5dptrcEv')
    from . import QSurfaceDataProxyPrivate
    return QSurfaceDataProxyPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, int)
  @overload(int, NoneType)
  def setRow(self, rowIndex: int, row: Optional[int]) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::setRow(int rowIndex, QSurfaceDataRow
    *row)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#setRow

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    row : Optional[int]
      The address of a 'QSurfaceDataRow', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QSurfaceDataProxy::setRow(int rowIndex, QSurfaceDataRow *row)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy6setRowEiP5QListI16QSurfaceDataItemE',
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
    Calls Qt's 'void QSurfaceDataProxy::setItem(int rowIndex, int
    columnIndex, const QSurfaceDataItem &item)'.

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
    """
    #  void QSurfaceDataProxy::setItem(int rowIndex, int columnIndex, const
    #      QSurfaceDataItem &item)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy7setItemEiiRK16QSurfaceDataItem',
        rowIndex, columnIndex, self._valueOf(item),
    )

  @overload(QPoint, QSurfaceDataItem)
  def setItem(self, position: QPoint, item: QSurfaceDataItem) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::setItem(const QPoint &position, const
    QSurfaceDataItem &item)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#setItem

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    item : QSurfaceDataItem
      Passed on as a value: Qt reads the C++ QSurfaceDataItem, which stays
      Python's own.
    """
    #  void QSurfaceDataProxy::setItem(const QPoint &position, const
    #      QSurfaceDataItem &item)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy7setItemERK6QPointRK16QSurfaceDataItem',
        self._valueOf(position), self._valueOf(item),
    )

  @staticmethod
  def _surfaceDataKinds() -> Tuple[type, type]:
    """
    Gives the cute classes of Qt's 'QSurfaceDataRow', its
    'QList<QSurfaceDataItem>', and of its 'QSurfaceDataArray', its
    'QList<QSurfaceDataRow *>', completing them at the first call. Python
    names them 'QList[QSurfaceDataItem]' and
    'QList[QList[QSurfaceDataItem]]', with the QSurfaceDataItem of
    QtDataVisualization. Their rituals are written by hand in
    'q_list_of_data_rows.cpp'. Written by hand on 2026-12-07: no class
    file of the part completes them, as the file of QSurfaceDataItem
    completes the lists of other classes.

    Raises
    ------

    TypeError
      'QList[QList[QSurfaceDataItem]]' was completed elsewhere as a list
      of rows by value, which is not Qt's QSurfaceDataArray.
    """
    from ..QtCore import QList
    from . import QSurfaceDataItem
    try:
      rowKind = QList[QSurfaceDataItem]
    except TypeError:
      rowKind = QList.createSpecialization(
          QSurfaceDataItem, 'value',
          name='QSurfaceDataRow',
          make='ritual_list_make_QSurfaceDataItem',
          add='ritual_list_add_QSurfaceDataItem',
          size='ritual_list_size_QSurfaceDataItem',
          at='ritual_list_at_QSurfaceDataItem',
          drop='ritual_list_drop_QSurfaceDataItem',
      )
    try:
      arrayKind = QList[rowKind]
    except TypeError:
      arrayKind = QList.createSpecialization(
          rowKind, 'address',
          name='QSurfaceDataArray',
          make='ritual_list_make_QList_QSurfaceDataItem_ptr',
          add='ritual_list_add_QList_QSurfaceDataItem_ptr',
          size='ritual_list_size_QList_QSurfaceDataItem_ptr',
          at='ritual_list_at_QList_QSurfaceDataItem_ptr',
          drop='ritual_list_drop_QList_QSurfaceDataItem_ptr',
      )
    if arrayKind.__element_crossing__ != 'address':
      infoSpec = """'%s' holds rows by value, but Qt's QSurfaceDataArray
      holds the addresses of rows."""
      raise TypeError(' '.join((infoSpec % arrayKind.__name__).split()))
    return rowKind, arrayKind

  def _surfaceDataArrayOf(
      self,
      rows: Any,
      rowIndex: Optional[int] = None,
      setting: bool = False,
  ) -> Any:
    """
    Gives the QSurfaceDataArray to hand Qt for 'rows', checked, and for
    'insertRows' and 'setRows' checks the place; see
    '_refuseSurfaceRowPlace'. Written by hand on 2026-12-07.

    Qt takes each row of the array for its own and removes it when the
    row leaves the proxy. So a row handed twice, or a row the proxy holds
    already, would be removed twice, and is refused here. A row of
    'setRows' set to the very place the proxy holds it is taken, as Qt
    then leaves it as it is.

    Every row of a surface is as long as every other: Qt asserts it, and
    a build of Qt without assertions draws from outside a shorter row. So
    a row of another length than the rows the proxy holds, or, in an
    empty proxy, than the first row handed, is refused here.

    Parameters
    ----------

    rows : Any
      What the cute function was handed: a QSurfaceDataArray, or a list or
      tuple whose every element is a QSurfaceDataRow, or a list or tuple
      of QSurfaceDataItem, which a QSurfaceDataRow is made of.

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
      A row of Python holds something else than QSurfaceDataItem.

    ValueError
      A row is handed twice, or the proxy holds it already, or a row is
      of another length than the others.

    IndexError
      The place has no room for the rows; see '_refuseSurfaceRowPlace'.
    """
    from worktoy.waitaminute import TypeException
    rowKind, arrayKind = self._surfaceDataKinds()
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
      self._refuseSurfaceRowPlace(rowIndex, len(given), not setting)
    width = self.columnCount() if self.rowCount() else None
    for index, row in enumerate(given):
      if width is None:
        width = len(row)
      if len(row) != width:
        infoSpec = """The row at place %d holds %d items, but every row
        of the surface holds %d."""
        info = infoSpec % (index, len(row), width)
        raise ValueError(' '.join(info.split()))
    held = arrayKind._cuteAt(self.array())
    heldAddresses = [] if held is None else [
        None if row is None else self._valueOf(row) for row in held]
    seen = set()
    for index, row in enumerate(given):
      address = self._valueOf(row)
      if address in seen:
        infoSpec = """The row at place %d is handed twice: Qt takes each
        row for its own, and would remove it twice."""
        raise ValueError(' '.join((infoSpec % index).split()))
      seen.add(address)
      if address not in heldAddresses:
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

  def _refuseSurfaceRowPlace(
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
    rowCount = self.rowCount()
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

  @overload(QSurfaceDataProxyPrivate)
  @overload(QSurfaceDataProxyPrivate, QObject)
  @overload(QSurfaceDataProxyPrivate, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      d: Optional[QSurfaceDataProxyPrivate],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSurfaceDataProxy::QSurfaceDataProxy(QSurfaceDataProxyPrivate *d,
    QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxy.html#QSurfaceDataProxy

    Parameters
    ----------

    d : Optional[QSurfaceDataProxyPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QSurfaceDataProxy::QSurfaceDataProxy(QSurfaceDataProxyPrivate *d,
    #      QObject *parent)
    self._noteCreation(QSurfaceDataProxy, lambda: Rituals.callFrom(
        'QtDataVisualization',
        'ritual_ZN17QSurfaceDataProxyC1EP24QSurfaceDataProxyPrivateP7QObjec'
        't',
        self._addressOf(d), self._addressOf(parent, 'QObject'),
    ))

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QSurfaceDataProxy::QSurfaceDataProxy(QObject *parent)', which is called
    at the first use.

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
        'QtDataVisualization', 'ritual_ZN17QSurfaceDataProxyC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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
  @overload(NoneType)
  def resetArray(self, newArray: Optional[int]) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::resetArray(QSurfaceDataArray
    *newArray)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#resetArray

    Parameters
    ----------

    newArray : Optional[int]
      The address of a 'QSurfaceDataArray', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  void QSurfaceDataProxy::resetArray(QSurfaceDataArray *newArray)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy10resetArrayEP5QListIPS0_I16QSurfaceDa'
        'taItemEE',
        newArray,
    )

  @overload(int)
  @overload(NoneType)
  def addRow(self, row: Optional[int]) -> int:
    """
    Calls Qt's 'int QSurfaceDataProxy::addRow(QSurfaceDataRow *row)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#addRow

    Parameters
    ----------

    row : Optional[int]
      The address of a 'QSurfaceDataRow', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  int QSurfaceDataProxy::addRow(QSurfaceDataRow *row)
    return self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy6addRowEP5QListI16QSurfaceDataItemE',
        row,
    )

  @overload(int, int)
  @overload(int, NoneType)
  def insertRow(self, rowIndex: int, row: Optional[int]) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::insertRow(int rowIndex,
    QSurfaceDataRow *row)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#insertRow

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    row : Optional[int]
      The address of a 'QSurfaceDataRow', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QSurfaceDataProxy::insertRow(int rowIndex, QSurfaceDataRow *row)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy9insertRowEiP5QListI16QSurfaceDataItem'
        'E',
        rowIndex, row,
    )

  @overload(int, int)
  def removeRows(self, rowIndex: int, removeCount: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::removeRows(int rowIndex, int
    removeCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#removeRows

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    removeCount : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::removeRows(int rowIndex, int removeCount)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy10removeRowsEii', rowIndex, removeCount,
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
    Calls Qt's 'void QSurfaceDataProxy::rowsAdded(int startIndex, int
    count)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#rowsAdded

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::rowsAdded(int startIndex, int count)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy9rowsAddedEii', startIndex, count,
    )

  @overload(int, int)
  def rowsChanged(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::rowsChanged(int startIndex, int
    count)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#rowsChanged

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::rowsChanged(int startIndex, int count)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy11rowsChangedEii', startIndex, count,
    )

  @overload(int, int)
  def rowsRemoved(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::rowsRemoved(int startIndex, int
    count)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#rowsRemoved

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::rowsRemoved(int startIndex, int count)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy11rowsRemovedEii', startIndex, count,
    )

  @overload(int, int)
  def rowsInserted(self, startIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::rowsInserted(int startIndex, int
    count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxy.html#rowsInserted

    Parameters
    ----------

    startIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::rowsInserted(int startIndex, int count)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy12rowsInsertedEii', startIndex, count,
    )

  @overload(int, int)
  def itemChanged(self, rowIndex: int, columnIndex: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::itemChanged(int rowIndex, int
    columnIndex)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#itemChanged

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    columnIndex : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::itemChanged(int rowIndex, int columnIndex)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy11itemChangedEii',
        rowIndex, columnIndex,
    )

  @overload(int)
  def rowCountChanged(self, count: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::rowCountChanged(int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxy.html#rowCountChanged

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::rowCountChanged(int count)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy15rowCountChangedEi', count,
    )

  @overload(int)
  def columnCountChanged(self, count: int) -> None:
    """
    Calls Qt's 'void QSurfaceDataProxy::columnCountChanged(int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsurfacedataproxy.html#columnCountChanged

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QSurfaceDataProxy::columnCountChanged(int count)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy18columnCountChangedEi', count,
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

  def dptr(self) -> Optional[QSurfaceDataProxyPrivate]:
    """
    Calls Qt's 'QSurfaceDataProxyPrivate *QSurfaceDataProxy::dptr()'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#dptr

    Returns
    -------

    Optional[QSurfaceDataProxyPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSurfaceDataProxyPrivate *QSurfaceDataProxy::dptr()
    address = self.uglySide.call('ritual_ZN17QSurfaceDataProxy4dptrEv')
    from . import QSurfaceDataProxyPrivate
    return QSurfaceDataProxyPrivate._cuteAt(address)

  @overload(list)
  @overload(tuple)
  @overload(CuteMixin)
  def addRows(self, rows: Union[QList, list, tuple]) -> int:
    """
    Calls Qt's 'int QSurfaceDataProxy::addRows(const QSurfaceDataArray
    &rows)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#addRows

    Parameters
    ----------

    rows : Union[QList, list, tuple]
      The rows: a QSurfaceDataArray, 'QList[QList[QSurfaceDataItem]]', or
      a list or tuple whose every element is a QSurfaceDataRow,
      'QList[QSurfaceDataItem]', or a list or tuple of QSurfaceDataItem,
      which a QSurfaceDataRow is made of. Every row is as long as the rows
      of the proxy. Qt takes each row for its own, as in C++: a
      QSurfaceDataRow handed over stands at the row Qt holds from then on,
      and is not to be used once Qt removed the row.

    Returns
    -------

    int
      The place of the first row added.

    Raises
    ------

    TypeException
      'rows', or one row in it, is of another type.

    TypeError
      A row of Python holds something else than QSurfaceDataItem.

    ValueError
      A row is handed twice, or the proxy holds it already: Qt would
      remove it twice. Or a row is of another length than the rows of the
      proxy, or, in an empty proxy, than the first row.
    """
    #  int QSurfaceDataProxy::addRows(const QSurfaceDataArray &rows)
    array = self._surfaceDataArrayOf(rows)
    return self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy7addRowsERK5QListIPS0_I16QSurfaceDataI'
        'temEE',
        self._valueOf(array),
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
    Calls Qt's 'void QSurfaceDataProxy::insertRows(int rowIndex, const
    QSurfaceDataArray &rows)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#insertRows

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    rows : Union[QList, list, tuple]
      The rows: a QSurfaceDataArray, 'QList[QList[QSurfaceDataItem]]', or
      a list or tuple whose every element is a QSurfaceDataRow,
      'QList[QSurfaceDataItem]', or a list or tuple of QSurfaceDataItem,
      which a QSurfaceDataRow is made of. Every row is as long as the rows
      of the proxy. Qt takes each row for its own, as in C++: a
      QSurfaceDataRow handed over stands at the row Qt holds from then on,
      and is not to be used once Qt removed the row.

    Raises
    ------

    TypeException
      'rows', or one row in it, is of another type.

    TypeError
      A row of Python holds something else than QSurfaceDataItem.

    ValueError
      A row is handed twice, or the proxy holds it already: Qt would
      remove it twice. Or a row is of another length than the rows of the
      proxy, or, in an empty proxy, than the first row.

    IndexError
      'rowIndex' is before the first row or after the last.
    """
    #  void QSurfaceDataProxy::insertRows(int rowIndex, const
    #      QSurfaceDataArray &rows)
    array = self._surfaceDataArrayOf(rows, rowIndex, False)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy10insertRowsEiRK5QListIPS0_I16QSur'
        'faceDataItemEE',
        rowIndex, self._valueOf(array),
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
    Calls Qt's 'void QSurfaceDataProxy::setRows(int rowIndex, const
    QSurfaceDataArray &rows)'.

    Qt's own words: https://doc.qt.io/qt-6/qsurfacedataproxy.html#setRows

    Parameters
    ----------

    rowIndex : int
      Passed on as it is.

    rows : Union[QList, list, tuple]
      The rows: a QSurfaceDataArray, 'QList[QList[QSurfaceDataItem]]', or
      a list or tuple whose every element is a QSurfaceDataRow,
      'QList[QSurfaceDataItem]', or a list or tuple of QSurfaceDataItem,
      which a QSurfaceDataRow is made of. Every row is as long as the rows
      of the proxy. Qt takes each row for its own, as in C++: a
      QSurfaceDataRow handed over stands at the row Qt holds from then on,
      and is not to be used once Qt removed the row.

    Raises
    ------

    TypeException
      'rows', or one row in it, is of another type.

    TypeError
      A row of Python holds something else than QSurfaceDataItem.

    ValueError
      A row is handed twice, or the proxy holds it already: Qt would
      remove it twice. Or a row is of another length than the rows of the
      proxy, or, in an empty proxy, than the first row.

    IndexError
      The rows set from 'rowIndex' run past the last row.
    """
    #  void QSurfaceDataProxy::setRows(int rowIndex, const
    #      QSurfaceDataArray &rows)
    array = self._surfaceDataArrayOf(rows, rowIndex, True)
    self.uglySide.call(
        'ritual_ZN17QSurfaceDataProxy7setRowsEiRK5QListIPS0_I16QSurfaceD'
        'ataItemEE',
        rowIndex, self._valueOf(array),
    )
