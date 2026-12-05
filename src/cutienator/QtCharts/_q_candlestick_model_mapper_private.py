"""
QCandlestickModelMapperPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qcandlestickmodelmapper_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QCandlestickModelMapperPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QModelIndex
  from . import QCandlestickModelMapper, QCandlestickSet
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCandlestickModelMapper = WAIT['QCandlestickModelMapper']
  QCandlestickSet = WAIT['QCandlestickSet']
  QModelIndex = WAIT['QModelIndex']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCandlestickModelMapperPrivate(QObject):
  """
  The cute side of Qt's QCandlestickModelMapperPrivate: a plain Python object
  standing in front of one C++ QCandlestickModelMapperPrivate.

  It is built on the cute 'QObject', as Qt's QCandlestickModelMapperPrivate
  is built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCandlestickModelMapperPrivate that has a ritual and
  that Python can call so far, 28 names in all: 'metaObject', 'tr',
  'timestampChanged', 'openChanged', 'highChanged', 'lowChanged',
  'closeChanged', 'firstSetSectionChanged', 'lastSetSectionChanged',
  'initializeCandlestickFromModel', 'modelDataUpdated',
  'modelHeaderDataUpdated', 'modelRowsInserted', 'modelRowsRemoved',
  'modelColumnsInserted', 'modelColumnsRemoved', 'modelDestroyed',
  'candlestickSetsAdded', 'candlestickSetsRemoved', 'candlestickSetChanged',
  'seriesDestroyed', 'candlestickSet', 'candlestickModelIndex', 'insertData',
  'removeData', 'blockModelSignals', 'blockSeriesSignals', 'q_func'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QCandlestickModelMapperPrivate that Python can read are attributes, 13 in
  all: 'm_model', 'm_series', 'm_timestamp', 'm_open', 'm_high', 'm_low',
  'm_close', 'm_firstSetSection', 'm_lastSetSection', 'm_sets',
  'm_modelSignalsBlock', 'm_seriesSignalsBlock', 'q_ptr'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QCandlestickModelMapperPrivate::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QCandlestickModelMapperPrivate::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QCandlestickModelMapper
    *QCandlestickModelMapperPrivate::q_func() const': takes in Python what
    'QCandlestickModelMapper *QCandlestickModelMapperPrivate::q_func()'
    takes.

  What has no ritual
  ------------------

  2 of the 34 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QCandlestickModelMapperPrivate is created at the first use, not
    by 'QCandlestickModelMapperPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCandlestickModelMapperPrivate.
  - Qt tells when it has removed the C++ QCandlestickModelMapperPrivate.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QCandlestickModelMapperPrivate::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html#tr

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
    #  QString QCandlestickModelMapperPrivate::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN30QCandlestickModelMapperPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCandlestickModelMapperPrivate'
  #  The signals Qt declares in QCandlestickModelMapperPrivate, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'timestampChanged', 'openChanged', 'highChanged', 'lowChanged',
      'closeChanged', 'firstSetSectionChanged', 'lastSetSectionChanged',
  )

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCandlestickModelMapperPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_model = Field()
  m_series = Field()
  m_timestamp = Field()
  m_open = Field()
  m_high = Field()
  m_low = Field()
  m_close = Field()
  m_firstSetSection = Field()
  m_lastSetSection = Field()
  m_sets = Field()
  m_modelSignalsBlock = Field()
  m_seriesSignalsBlock = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_model.GET
  def _getM_model(self) -> Optional[QAbstractItemModel]:
    """
    Reads Qt's data member 'QAbstractItemModel *
    QCandlestickModelMapperPrivate::m_model'.
    """
    #  reads the data member QAbstractItemModel *
    #      QCandlestickModelMapperPrivate::m_model
    address = self.uglySide.call(
        'ritual_get_30QCandlestickModelMapperPrivate7m_model',
    )
    from ..QtCore import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  @m_series.GET
  def _getM_series(self) -> Optional[QCandlestickSeries]:
    """
    Reads Qt's data member 'QCandlestickSeries *
    QCandlestickModelMapperPrivate::m_series'.
    """
    #  reads the data member QCandlestickSeries *
    #      QCandlestickModelMapperPrivate::m_series
    address = self.uglySide.call(
        'ritual_get_30QCandlestickModelMapperPrivate8m_series',
    )
    from . import QCandlestickSeries
    return QCandlestickSeries._cuteAt(address)

  @m_timestamp.GET
  def _getM_timestamp(self) -> int:
    """
    Reads Qt's data member 'int QCandlestickModelMapperPrivate::m_timestamp'.
    """
    #  reads the data member int QCandlestickModelMapperPrivate::m_timestamp
    return self.uglySide.call(
        'ritual_get_30QCandlestickModelMapperPrivate11m_timestamp',
    )

  @m_open.GET
  def _getM_open(self) -> int:
    """
    Reads Qt's data member 'int QCandlestickModelMapperPrivate::m_open'.
    """
    #  reads the data member int QCandlestickModelMapperPrivate::m_open
    return self.uglySide.call(
        'ritual_get_30QCandlestickModelMapperPrivate6m_open',
    )

  @m_high.GET
  def _getM_high(self) -> int:
    """
    Reads Qt's data member 'int QCandlestickModelMapperPrivate::m_high'.
    """
    #  reads the data member int QCandlestickModelMapperPrivate::m_high
    return self.uglySide.call(
        'ritual_get_30QCandlestickModelMapperPrivate6m_high',
    )

  @m_low.GET
  def _getM_low(self) -> int:
    """
    Reads Qt's data member 'int QCandlestickModelMapperPrivate::m_low'.
    """
    #  reads the data member int QCandlestickModelMapperPrivate::m_low
    return self.uglySide.call(
        'ritual_get_30QCandlestickModelMapperPrivate5m_low',
    )

  @m_close.GET
  def _getM_close(self) -> int:
    """
    Reads Qt's data member 'int QCandlestickModelMapperPrivate::m_close'.
    """
    #  reads the data member int QCandlestickModelMapperPrivate::m_close
    return self.uglySide.call(
        'ritual_get_30QCandlestickModelMapperPrivate7m_close',
    )

  @m_firstSetSection.GET
  def _getM_firstSetSection(self) -> int:
    """
    Reads Qt's data member 'int
    QCandlestickModelMapperPrivate::m_firstSetSection'.
    """
    #  reads the data member int
    #      QCandlestickModelMapperPrivate::m_firstSetSection
    return self.uglySide.call(
        'ritual_get_30QCandlestickModelMapperPrivate17m_firstSetSection',
    )

  @m_lastSetSection.GET
  def _getM_lastSetSection(self) -> int:
    """
    Reads Qt's data member 'int
    QCandlestickModelMapperPrivate::m_lastSetSection'.
    """
    #  reads the data member int
    #      QCandlestickModelMapperPrivate::m_lastSetSection
    return self.uglySide.call(
        'ritual_get_30QCandlestickModelMapperPrivate16m_lastSetSection',
    )

  @m_sets.GET
  def _getM_sets(self) -> QList[QCandlestickSet]:
    """
    Reads Qt's data member 'QList<QCandlestickSet *>
    QCandlestickModelMapperPrivate::m_sets' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QCandlestickModelMapperPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QCandlestickSet *>
    #      QCandlestickModelMapperPrivate::m_sets
    address = self.uglySide.call(
        'ritual_get_30QCandlestickModelMapperPrivate6m_sets',
    )
    from . import QCandlestickSet
    return QList[QCandlestickSet]._cuteInside(address, self)

  @m_modelSignalsBlock.GET
  def _getM_modelSignalsBlock(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCandlestickModelMapperPrivate::m_modelSignalsBlock'.
    """
    #  reads the data member bool
    #      QCandlestickModelMapperPrivate::m_modelSignalsBlock
    return self.uglySide.call(
        'ritual_get_30QCandlestickModelMapperPrivate19m_modelSignalsBlock',
    )

  @m_seriesSignalsBlock.GET
  def _getM_seriesSignalsBlock(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCandlestickModelMapperPrivate::m_seriesSignalsBlock'.
    """
    #  reads the data member bool
    #      QCandlestickModelMapperPrivate::m_seriesSignalsBlock
    return self.uglySide.call(
        'ritual_get_30QCandlestickModelMapperPrivate20m_seriesSignalsBlock',
    )

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QCandlestickModelMapper]:
    """
    Reads Qt's data member 'QCandlestickModelMapper *
    QCandlestickModelMapperPrivate::q_ptr'.
    """
    #  reads the data member QCandlestickModelMapper *
    #      QCandlestickModelMapperPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_30QCandlestickModelMapperPrivate5q_ptr',
    )
    from . import QCandlestickModelMapper
    return QCandlestickModelMapper._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QCandlestickModelMapperPrivate::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QCandlestickModelMapperPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK30QCandlestickModelMapperPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_model.SET
  def _setM_model(self, value: QAbstractItemModel) -> None:
    """
    Writes Qt's data member 'QAbstractItemModel *
    QCandlestickModelMapperPrivate::m_model'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QAbstractItemModel
    if not isinstance(value, (QAbstractItemModel, NoneType)):
      raise TypeException('m_model', value, QAbstractItemModel, NoneType)
    #  writes the data member QAbstractItemModel *
    #      QCandlestickModelMapperPrivate::m_model
    self.uglySide.call(
        'ritual_set_30QCandlestickModelMapperPrivate7m_model',
        self._addressOf(value),
    )

  @m_series.SET
  def _setM_series(self, value: QCandlestickSeries) -> None:
    """
    Writes Qt's data member 'QCandlestickSeries *
    QCandlestickModelMapperPrivate::m_series'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCandlestickSeries
    if not isinstance(value, (QCandlestickSeries, NoneType)):
      raise TypeException('m_series', value, QCandlestickSeries, NoneType)
    #  writes the data member QCandlestickSeries *
    #      QCandlestickModelMapperPrivate::m_series
    self.uglySide.call(
        'ritual_set_30QCandlestickModelMapperPrivate8m_series',
        self._addressOf(value),
    )

  @m_timestamp.SET
  def _setM_timestamp(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QCandlestickModelMapperPrivate::m_timestamp'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_timestamp', value, int)
    #  writes the data member int QCandlestickModelMapperPrivate::m_timestamp
    self.uglySide.call(
        'ritual_set_30QCandlestickModelMapperPrivate11m_timestamp', value,
    )

  @m_open.SET
  def _setM_open(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCandlestickModelMapperPrivate::m_open'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_open', value, int)
    #  writes the data member int QCandlestickModelMapperPrivate::m_open
    self.uglySide.call(
        'ritual_set_30QCandlestickModelMapperPrivate6m_open', value,
    )

  @m_high.SET
  def _setM_high(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCandlestickModelMapperPrivate::m_high'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_high', value, int)
    #  writes the data member int QCandlestickModelMapperPrivate::m_high
    self.uglySide.call(
        'ritual_set_30QCandlestickModelMapperPrivate6m_high', value,
    )

  @m_low.SET
  def _setM_low(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCandlestickModelMapperPrivate::m_low'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_low', value, int)
    #  writes the data member int QCandlestickModelMapperPrivate::m_low
    self.uglySide.call(
        'ritual_set_30QCandlestickModelMapperPrivate5m_low', value,
    )

  @m_close.SET
  def _setM_close(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCandlestickModelMapperPrivate::m_close'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_close', value, int)
    #  writes the data member int QCandlestickModelMapperPrivate::m_close
    self.uglySide.call(
        'ritual_set_30QCandlestickModelMapperPrivate7m_close', value,
    )

  @m_firstSetSection.SET
  def _setM_firstSetSection(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QCandlestickModelMapperPrivate::m_firstSetSection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_firstSetSection', value, int)
    #  writes the data member int
    #      QCandlestickModelMapperPrivate::m_firstSetSection
    self.uglySide.call(
        'ritual_set_30QCandlestickModelMapperPrivate17m_firstSetSection',
        value,
    )

  @m_lastSetSection.SET
  def _setM_lastSetSection(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QCandlestickModelMapperPrivate::m_lastSetSection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lastSetSection', value, int)
    #  writes the data member int
    #      QCandlestickModelMapperPrivate::m_lastSetSection
    self.uglySide.call(
        'ritual_set_30QCandlestickModelMapperPrivate16m_lastSetSection',
        value,
    )

  @m_sets.SET
  def _setM_sets(self, value: QList[QCandlestickSet]) -> None:
    """
    Writes Qt's data member 'QList<QCandlestickSet *>
    QCandlestickModelMapperPrivate::m_sets'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCandlestickSet
    if isinstance(value, (list, tuple)):
      value = QList[QCandlestickSet](value)
    if not isinstance(value, QList[QCandlestickSet]):
      raise TypeException('m_sets', value, QList[QCandlestickSet])
    #  writes the data member QList<QCandlestickSet *>
    #      QCandlestickModelMapperPrivate::m_sets
    self.uglySide.call(
        'ritual_set_30QCandlestickModelMapperPrivate6m_sets',
        self._valueOf(value),
    )

  @m_modelSignalsBlock.SET
  def _setM_modelSignalsBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCandlestickModelMapperPrivate::m_modelSignalsBlock'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_modelSignalsBlock', value, bool)
    #  writes the data member bool
    #      QCandlestickModelMapperPrivate::m_modelSignalsBlock
    self.uglySide.call(
        'ritual_set_30QCandlestickModelMapperPrivate19m_modelSignalsBlock',
        value,
    )

  @m_seriesSignalsBlock.SET
  def _setM_seriesSignalsBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCandlestickModelMapperPrivate::m_seriesSignalsBlock'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_seriesSignalsBlock', value, bool)
    #  writes the data member bool
    #      QCandlestickModelMapperPrivate::m_seriesSignalsBlock
    self.uglySide.call(
        'ritual_set_30QCandlestickModelMapperPrivate20m_seriesSignalsBlock',
        value,
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QCandlestickModelMapper) -> None:
    """
    Writes Qt's data member 'QCandlestickModelMapper *
    QCandlestickModelMapperPrivate::q_ptr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCandlestickModelMapper
    if not isinstance(value, (QCandlestickModelMapper, NoneType)):
      raise TypeException('q_ptr', value, QCandlestickModelMapper, NoneType)
    #  writes the data member QCandlestickModelMapper *
    #      QCandlestickModelMapperPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_30QCandlestickModelMapperPrivate5q_ptr',
        self._addressOf(value),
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

  @overload(QCandlestickModelMapper)
  @overload(NoneType)
  def __init__(self, q: Optional[QCandlestickModelMapper]) -> None:
    """
    Notes what was given, for Qt's
    'QCandlestickModelMapperPrivate::QCandlestickModelMapperPrivate(
    QCandlestickModelMapper *q)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html

    Parameters
    ----------

    q : Optional[QCandlestickModelMapper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QCandlestickModelMapperPrivate::QCandlestickModelMapperPrivate(
    #      QCandlestickModelMapper *q)
    self._noteCreation(
        QCandlestickModelMapperPrivate, lambda: Rituals.callFrom(
            'QtCharts',
            'ritual_ZN30QCandlestickModelMapperPrivateC1EP23QCandlestickMod'
            'elMapper',
            self._addressOf(q),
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

  def timestampChanged(self) -> None:
    """
    Calls Qt's 'void QCandlestickModelMapperPrivate::timestampChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html
    """
    #  void QCandlestickModelMapperPrivate::timestampChanged()
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate16timestampChangedEv',
    )

  def openChanged(self) -> None:
    """
    Calls Qt's 'void QCandlestickModelMapperPrivate::openChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html#openChanged
    """
    #  void QCandlestickModelMapperPrivate::openChanged()
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate11openChangedEv',
    )

  def highChanged(self) -> None:
    """
    Calls Qt's 'void QCandlestickModelMapperPrivate::highChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html#highChanged
    """
    #  void QCandlestickModelMapperPrivate::highChanged()
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate11highChangedEv',
    )

  def lowChanged(self) -> None:
    """
    Calls Qt's 'void QCandlestickModelMapperPrivate::lowChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html#lowChanged
    """
    #  void QCandlestickModelMapperPrivate::lowChanged()
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate10lowChangedEv',
    )

  def closeChanged(self) -> None:
    """
    Calls Qt's 'void QCandlestickModelMapperPrivate::closeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html#closeChanged
    """
    #  void QCandlestickModelMapperPrivate::closeChanged()
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate12closeChangedEv',
    )

  def firstSetSectionChanged(self) -> None:
    """
    Calls Qt's 'void
    QCandlestickModelMapperPrivate::firstSetSectionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html
    """
    #  void QCandlestickModelMapperPrivate::firstSetSectionChanged()
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate22firstSetSectionChangedE'
        'v',
    )

  def lastSetSectionChanged(self) -> None:
    """
    Calls Qt's 'void
    QCandlestickModelMapperPrivate::lastSetSectionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html
    """
    #  void QCandlestickModelMapperPrivate::lastSetSectionChanged()
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate21lastSetSectionChangedEv',
    )

  def initializeCandlestickFromModel(self) -> None:
    """
    Calls Qt's 'void
    QCandlestickModelMapperPrivate::initializeCandlestickFromModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html
    """
    #  void QCandlestickModelMapperPrivate::initializeCandlestickFromModel()
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate30initializeCandlestickFr'
        'omModelEv',
    )

  @overload(QModelIndex, QModelIndex)
  def modelDataUpdated(
      self,
      topLeft: QModelIndex,
      bottomRight: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void
    QCandlestickModelMapperPrivate::modelDataUpdated(QModelIndex topLeft,
    QModelIndex bottomRight)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html

    Parameters
    ----------

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QCandlestickModelMapperPrivate::modelDataUpdated(QModelIndex
    #      topLeft, QModelIndex bottomRight)
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate16modelDataUpdatedE11QMod'
        'elIndexS0_',
        self._valueOf(topLeft), self._valueOf(bottomRight),
    )

  @overload(Qt.Orientation, int, int)
  def modelHeaderDataUpdated(
      self,
      orientation: Qt.Orientation,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void
    QCandlestickModelMapperPrivate::modelHeaderDataUpdated(Qt::Orientation
    orientation, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QCandlestickModelMapperPrivate::modelHeaderDataUpdated(Qt::
    #      Orientation orientation, int first, int last)
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate22modelHeaderDataUpdatedE'
        'N2Qt11OrientationEii',
        orientation.value, first, last,
    )

  @overload(QModelIndex, int, int)
  def modelRowsInserted(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QCandlestickModelMapperPrivate::modelRowsInserted(QModelIndex parent, int
    start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QCandlestickModelMapperPrivate::modelRowsInserted(QModelIndex
    #      parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate17modelRowsInsertedE11QMo'
        'delIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def modelRowsRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QCandlestickModelMapperPrivate::modelRowsRemoved(QModelIndex parent, int
    start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QCandlestickModelMapperPrivate::modelRowsRemoved(QModelIndex
    #      parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate16modelRowsRemovedE11QMod'
        'elIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def modelColumnsInserted(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QCandlestickModelMapperPrivate::modelColumnsInserted(QModelIndex parent,
    int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QCandlestickModelMapperPrivate::modelColumnsInserted(QModelIndex
    #      parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate20modelColumnsInsertedE11'
        'QModelIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def modelColumnsRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QCandlestickModelMapperPrivate::modelColumnsRemoved(QModelIndex parent,
    int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QCandlestickModelMapperPrivate::modelColumnsRemoved(QModelIndex
    #      parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate19modelColumnsRemovedE11Q'
        'ModelIndexii',
        self._valueOf(parent), start, end,
    )

  def modelDestroyed(self) -> None:
    """
    Calls Qt's 'void QCandlestickModelMapperPrivate::modelDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html#modelDestroyed
    """
    #  void QCandlestickModelMapperPrivate::modelDestroyed()
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate14modelDestroyedEv',
    )

  @overload(QList[QCandlestickSet])
  def candlestickSetsAdded(self, sets: QList[QCandlestickSet]) -> None:
    """
    Calls Qt's 'void
    QCandlestickModelMapperPrivate::candlestickSetsAdded(const
    QList<QCandlestickSet *> &sets)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html

    Parameters
    ----------

    sets : QList[QCandlestickSet]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QCandlestickModelMapperPrivate::candlestickSetsAdded(const
    #      QList<QCandlestickSet *> &sets)
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate20candlestickSetsAddedERK'
        '5QListIP15QCandlestickSetE',
        self._valueOf(sets),
    )

  @overload(QList[QCandlestickSet])
  def candlestickSetsRemoved(self, sets: QList[QCandlestickSet]) -> None:
    """
    Calls Qt's 'void
    QCandlestickModelMapperPrivate::candlestickSetsRemoved(const
    QList<QCandlestickSet *> &sets)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html

    Parameters
    ----------

    sets : QList[QCandlestickSet]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QCandlestickModelMapperPrivate::candlestickSetsRemoved(const
    #      QList<QCandlestickSet *> &sets)
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate22candlestickSetsRemovedE'
        'RK5QListIP15QCandlestickSetE',
        self._valueOf(sets),
    )

  def candlestickSetChanged(self) -> None:
    """
    Calls Qt's 'void
    QCandlestickModelMapperPrivate::candlestickSetChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html
    """
    #  void QCandlestickModelMapperPrivate::candlestickSetChanged()
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate21candlestickSetChangedEv',
    )

  def seriesDestroyed(self) -> None:
    """
    Calls Qt's 'void QCandlestickModelMapperPrivate::seriesDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html
    """
    #  void QCandlestickModelMapperPrivate::seriesDestroyed()
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate15seriesDestroyedEv',
    )

  @overload(QModelIndex)
  def candlestickSet(self, index: QModelIndex) -> Optional[QCandlestickSet]:
    """
    Calls Qt's 'QCandlestickSet
    *QCandlestickModelMapperPrivate::candlestickSet(QModelIndex index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html#candlestickSet

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Optional[QCandlestickSet]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCandlestickSet
    #      *QCandlestickModelMapperPrivate::candlestickSet(QModelIndex index)
    address = self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate14candlestickSetE11QModel'
        'Index',
        self._valueOf(index),
    )
    from . import QCandlestickSet
    return QCandlestickSet._cuteAt(address)

  @overload(int, int)
  def candlestickModelIndex(self, section: int, pos: int) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex
    QCandlestickModelMapperPrivate::candlestickModelIndex(int section, int
    pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html

    Parameters
    ----------

    section : int
      Passed on as it is.

    pos : int
      Passed on as it is.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QCandlestickModelMapperPrivate::candlestickModelIndex(int
    #      section, int pos)
    address = self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate21candlestickModelIndexEi'
        'i',
        section, pos,
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int, int)
  def insertData(self, start: int, end: int) -> None:
    """
    Calls Qt's 'void QCandlestickModelMapperPrivate::insertData(int start,
    int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html#insertData

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QCandlestickModelMapperPrivate::insertData(int start, int end)
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate10insertDataEii',
        start, end,
    )

  @overload(int, int)
  def removeData(self, start: int, end: int) -> None:
    """
    Calls Qt's 'void QCandlestickModelMapperPrivate::removeData(int start,
    int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html#removeData

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QCandlestickModelMapperPrivate::removeData(int start, int end)
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate10removeDataEii',
        start, end,
    )

  @overload()
  @overload(bool)
  def blockModelSignals(self, block: bool = True) -> None:
    """
    Calls Qt's 'void QCandlestickModelMapperPrivate::blockModelSignals(bool
    block)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html

    Parameters
    ----------

    block : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QCandlestickModelMapperPrivate::blockModelSignals(bool block)
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate17blockModelSignalsEb',
        block,
    )

  @overload()
  @overload(bool)
  def blockSeriesSignals(self, block: bool = True) -> None:
    """
    Calls Qt's 'void QCandlestickModelMapperPrivate::blockSeriesSignals(bool
    block)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html

    Parameters
    ----------

    block : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QCandlestickModelMapperPrivate::blockSeriesSignals(bool block)
    self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate18blockSeriesSignalsEb',
        block,
    )

  def q_func(self) -> Optional[QCandlestickModelMapper]:
    """
    Calls Qt's 'QCandlestickModelMapper
    *QCandlestickModelMapperPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlestickmodelmapperprivate.html#q_func

    Returns
    -------

    Optional[QCandlestickModelMapper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCandlestickModelMapper *QCandlestickModelMapperPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN30QCandlestickModelMapperPrivate6q_funcEv',
    )
    from . import QCandlestickModelMapper
    return QCandlestickModelMapper._cuteAt(address)
