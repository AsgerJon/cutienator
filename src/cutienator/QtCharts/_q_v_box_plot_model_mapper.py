"""
QVBoxPlotModelMapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/qvboxplotmodelmapper.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QBoxPlotModelMapper

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QAbstractItemModel, QMetaObject
  from . import QBoxPlotSeries
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractItemModel = WAIT['QAbstractItemModel']
  QBoxPlotSeries = WAIT['QBoxPlotSeries']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVBoxPlotModelMapper(QBoxPlotModelMapper):
  """
  The cute side of Qt's QVBoxPlotModelMapper: a plain Python object standing
  in front of one C++ QVBoxPlotModelMapper.

  It is built on the cute 'QBoxPlotModelMapper', as Qt's QVBoxPlotModelMapper
  is built on Qt's QBoxPlotModelMapper, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QVBoxPlotModelMapper that has a ritual and that
  Python can call so far, 20 names in all: 'metaObject', 'tr', 'model',
  'setModel', 'series', 'setSeries', 'firstBoxSetColumn',
  'setFirstBoxSetColumn', 'lastBoxSetColumn', 'setLastBoxSetColumn',
  'firstRow', 'setFirstRow', 'rowCount', 'setRowCount', 'seriesReplaced',
  'modelReplaced', 'firstBoxSetColumnChanged', 'lastBoxSetColumnChanged',
  'firstRowChanged', 'rowCountChanged'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QVBoxPlotModelMapper::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QVBoxPlotModelMapper::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 25 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QVBoxPlotModelMapper is created at the first use, not by
    'QVBoxPlotModelMapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVBoxPlotModelMapper.
  - Qt tells when it has removed the C++ QVBoxPlotModelMapper. Every call on
    the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QVBoxPlotModelMapper::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#tr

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
    #  QString QVBoxPlotModelMapper::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN20QVBoxPlotModelMapper2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVBoxPlotModelMapper'
  #  The signals Qt declares in QVBoxPlotModelMapper, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'seriesReplaced', 'modelReplaced', 'firstBoxSetColumnChanged',
      'lastBoxSetColumnChanged', 'firstRowChanged', 'rowCountChanged',
  )

  #  A C++ QVBoxPlotModelMapper Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVBoxPlotModelMapper'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QVBoxPlotModelMapper::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QVBoxPlotModelMapper::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QVBoxPlotModelMapper10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def model(self) -> Optional[QAbstractItemModel]:
    """
    Calls Qt's 'QAbstractItemModel *QVBoxPlotModelMapper::model() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#model

    Returns
    -------

    Optional[QAbstractItemModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractItemModel *QVBoxPlotModelMapper::model() const
    address = self.uglySide.call('ritual_ZNK20QVBoxPlotModelMapper5modelEv')
    from ..QtCore import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  def series(self) -> Optional[QBoxPlotSeries]:
    """
    Calls Qt's 'QBoxPlotSeries *QVBoxPlotModelMapper::series() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#series

    Returns
    -------

    Optional[QBoxPlotSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBoxPlotSeries *QVBoxPlotModelMapper::series() const
    address = self.uglySide.call('ritual_ZNK20QVBoxPlotModelMapper6seriesEv')
    from . import QBoxPlotSeries
    return QBoxPlotSeries._cuteAt(address)

  def firstBoxSetColumn(self) -> int:
    """
    Calls Qt's 'int QVBoxPlotModelMapper::firstBoxSetColumn() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#firstBoxSetColumn
    """
    #  int QVBoxPlotModelMapper::firstBoxSetColumn() const
    return self.uglySide.call(
        'ritual_ZNK20QVBoxPlotModelMapper17firstBoxSetColumnEv',
    )

  def lastBoxSetColumn(self) -> int:
    """
    Calls Qt's 'int QVBoxPlotModelMapper::lastBoxSetColumn() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#lastBoxSetColumn
    """
    #  int QVBoxPlotModelMapper::lastBoxSetColumn() const
    return self.uglySide.call(
        'ritual_ZNK20QVBoxPlotModelMapper16lastBoxSetColumnEv',
    )

  def firstRow(self) -> int:
    """
    Calls Qt's 'int QVBoxPlotModelMapper::firstRow() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#firstRow
    """
    #  int QVBoxPlotModelMapper::firstRow() const
    return self.uglySide.call('ritual_ZNK20QVBoxPlotModelMapper8firstRowEv')

  def rowCount(self) -> int:
    """
    Calls Qt's 'int QVBoxPlotModelMapper::rowCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#rowCount
    """
    #  int QVBoxPlotModelMapper::rowCount() const
    return self.uglySide.call('ritual_ZNK20QVBoxPlotModelMapper8rowCountEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAbstractItemModel)
  @overload(NoneType)
  def setModel(self, model: Optional[QAbstractItemModel]) -> None:
    """
    Calls Qt's 'void QVBoxPlotModelMapper::setModel(QAbstractItemModel
    *model)'.

    Qt's own words: https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#setModel

    Parameters
    ----------

    model : Optional[QAbstractItemModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QVBoxPlotModelMapper::setModel(QAbstractItemModel *model)
    self.uglySide.call(
        'ritual_ZN20QVBoxPlotModelMapper8setModelEP18QAbstractItemModel',
        self._addressOf(model),
    )

  @overload(QBoxPlotSeries)
  @overload(NoneType)
  def setSeries(self, series: Optional[QBoxPlotSeries]) -> None:
    """
    Calls Qt's 'void QVBoxPlotModelMapper::setSeries(QBoxPlotSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#setSeries

    Parameters
    ----------

    series : Optional[QBoxPlotSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QVBoxPlotModelMapper::setSeries(QBoxPlotSeries *series)
    self.uglySide.call(
        'ritual_ZN20QVBoxPlotModelMapper9setSeriesEP14QBoxPlotSeries',
        self._addressOf(series),
    )

  @overload(int)
  def setFirstBoxSetColumn(self, firstBoxSetColumn: int) -> None:
    """
    Calls Qt's 'void QVBoxPlotModelMapper::setFirstBoxSetColumn(int
    firstBoxSetColumn)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#setFirstBoxSetColumn

    Parameters
    ----------

    firstBoxSetColumn : int
      Passed on as it is.
    """
    #  void QVBoxPlotModelMapper::setFirstBoxSetColumn(int firstBoxSetColumn)
    self.uglySide.call(
        'ritual_ZN20QVBoxPlotModelMapper20setFirstBoxSetColumnEi',
        firstBoxSetColumn,
    )

  @overload(int)
  def setLastBoxSetColumn(self, lastBoxSetColumn: int) -> None:
    """
    Calls Qt's 'void QVBoxPlotModelMapper::setLastBoxSetColumn(int
    lastBoxSetColumn)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#setLastBoxSetColumn

    Parameters
    ----------

    lastBoxSetColumn : int
      Passed on as it is.
    """
    #  void QVBoxPlotModelMapper::setLastBoxSetColumn(int lastBoxSetColumn)
    self.uglySide.call(
        'ritual_ZN20QVBoxPlotModelMapper19setLastBoxSetColumnEi',
        lastBoxSetColumn,
    )

  @overload(int)
  def setFirstRow(self, firstRow: int) -> None:
    """
    Calls Qt's 'void QVBoxPlotModelMapper::setFirstRow(int firstRow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#setFirstRow

    Parameters
    ----------

    firstRow : int
      Passed on as it is.
    """
    #  void QVBoxPlotModelMapper::setFirstRow(int firstRow)
    self.uglySide.call(
        'ritual_ZN20QVBoxPlotModelMapper11setFirstRowEi', firstRow,
    )

  @overload(int)
  def setRowCount(self, rowCount: int) -> None:
    """
    Calls Qt's 'void QVBoxPlotModelMapper::setRowCount(int rowCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#setRowCount

    Parameters
    ----------

    rowCount : int
      Passed on as it is.
    """
    #  void QVBoxPlotModelMapper::setRowCount(int rowCount)
    self.uglySide.call(
        'ritual_ZN20QVBoxPlotModelMapper11setRowCountEi', rowCount,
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
    Notes what was given, for Qt's
    'QVBoxPlotModelMapper::QVBoxPlotModelMapper(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#QVBoxPlotModelMapper

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QVBoxPlotModelMapper::QVBoxPlotModelMapper(QObject *parent)
    self._noteCreation(QVBoxPlotModelMapper, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN20QVBoxPlotModelMapperC1EP7QObject',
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

  def seriesReplaced(self) -> None:
    """
    Calls Qt's 'void QVBoxPlotModelMapper::seriesReplaced()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#seriesReplaced
    """
    #  void QVBoxPlotModelMapper::seriesReplaced()
    self.uglySide.call('ritual_ZN20QVBoxPlotModelMapper14seriesReplacedEv')

  def modelReplaced(self) -> None:
    """
    Calls Qt's 'void QVBoxPlotModelMapper::modelReplaced()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#modelReplaced
    """
    #  void QVBoxPlotModelMapper::modelReplaced()
    self.uglySide.call('ritual_ZN20QVBoxPlotModelMapper13modelReplacedEv')

  def firstBoxSetColumnChanged(self) -> None:
    """
    Calls Qt's 'void QVBoxPlotModelMapper::firstBoxSetColumnChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#firstBoxSetColumnChanged
    """
    #  void QVBoxPlotModelMapper::firstBoxSetColumnChanged()
    self.uglySide.call(
        'ritual_ZN20QVBoxPlotModelMapper24firstBoxSetColumnChangedEv',
    )

  def lastBoxSetColumnChanged(self) -> None:
    """
    Calls Qt's 'void QVBoxPlotModelMapper::lastBoxSetColumnChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#lastBoxSetColumnChanged
    """
    #  void QVBoxPlotModelMapper::lastBoxSetColumnChanged()
    self.uglySide.call(
        'ritual_ZN20QVBoxPlotModelMapper23lastBoxSetColumnChangedEv',
    )

  def firstRowChanged(self) -> None:
    """
    Calls Qt's 'void QVBoxPlotModelMapper::firstRowChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#firstRowChanged
    """
    #  void QVBoxPlotModelMapper::firstRowChanged()
    self.uglySide.call('ritual_ZN20QVBoxPlotModelMapper15firstRowChangedEv')

  def rowCountChanged(self) -> None:
    """
    Calls Qt's 'void QVBoxPlotModelMapper::rowCountChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvboxplotmodelmapper.html#rowCountChanged
    """
    #  void QVBoxPlotModelMapper::rowCountChanged()
    self.uglySide.call('ritual_ZN20QVBoxPlotModelMapper15rowCountChangedEv')
