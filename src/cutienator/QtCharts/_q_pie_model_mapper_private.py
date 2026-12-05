"""
QPieModelMapperPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qpiemodelmapper_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPieModelMapperPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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
  from . import QPieModelMapper, QPieSlice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']
  QPieModelMapper = WAIT['QtCharts:QPieModelMapper']
  QPieSlice = WAIT['QtCharts:QPieSlice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPieModelMapperPrivate(QObject):
  """
  The cute side of Qt's QPieModelMapperPrivate: a plain Python object
  standing in front of one C++ QPieModelMapperPrivate.

  It is built on the cute 'QObject', as Qt's QPieModelMapperPrivate is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPieModelMapperPrivate that has a ritual and that
  Python can call so far, 24 names in all: 'metaObject', 'tr',
  'modelUpdated', 'modelRowsAdded', 'modelRowsRemoved', 'modelColumnsAdded',
  'modelColumnsRemoved', 'handleModelDestroyed', 'slicesAdded',
  'slicesRemoved', 'sliceLabelChanged', 'sliceValueChanged',
  'handleSeriesDestroyed', 'initializePieFromModel', 'pieSlice',
  'isLabelIndex', 'isValueIndex', 'valueModelIndex', 'labelModelIndex',
  'insertData', 'removeData', 'blockModelSignals', 'blockSeriesSignals',
  'q_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QPieModelMapperPrivate that Python can read are attributes,
  11 in all: 'm_series', 'm_slices', 'm_model', 'm_first', 'm_count',
  'm_orientation', 'm_valuesSection', 'm_labelsSection',
  'm_seriesSignalsBlock', 'm_modelSignalsBlock', 'q_ptr'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPieModelMapperPrivate::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QPieModelMapperPrivate::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QPieModelMapper *QPieModelMapperPrivate::q_func() const':
    takes in Python what 'QPieModelMapper *QPieModelMapperPrivate::q_func()'
    takes.

  What has no ritual
  ------------------

  2 of the 30 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QPieModelMapperPrivate is created at the first use, not by
    'QPieModelMapperPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPieModelMapperPrivate.
  - Qt tells when it has removed the C++ QPieModelMapperPrivate. Every call
    on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QPieModelMapperPrivate::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#tr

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
    #  QString QPieModelMapperPrivate::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN22QPieModelMapperPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPieModelMapperPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtCharts'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPieModelMapperPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_series = Field()
  m_slices = Field()
  m_model = Field()
  m_first = Field()
  m_count = Field()
  m_orientation = Field()
  m_valuesSection = Field()
  m_labelsSection = Field()
  m_seriesSignalsBlock = Field()
  m_modelSignalsBlock = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_series.GET
  def _getM_series(self) -> Optional[QPieSeries]:
    """
    Reads Qt's data member 'QPieSeries * QPieModelMapperPrivate::m_series'.
    """
    #  reads the data member QPieSeries * QPieModelMapperPrivate::m_series
    address = self.uglySide.call(
        'ritual_get_22QPieModelMapperPrivate8m_series',
    )
    from . import QPieSeries
    return QPieSeries._cuteAt(address)

  @m_slices.GET
  def _getM_slices(self) -> QList[QPieSlice]:
    """
    Reads Qt's data member 'QList<QPieSlice *>
    QPieModelMapperPrivate::m_slices' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QPieModelMapperPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QPieSlice *>
    #      QPieModelMapperPrivate::m_slices
    address = self.uglySide.call(
        'ritual_get_22QPieModelMapperPrivate8m_slices',
    )
    from . import QPieSlice
    return QList[QPieSlice]._cuteInside(address, self)

  @m_model.GET
  def _getM_model(self) -> Optional[QAbstractItemModel]:
    """
    Reads Qt's data member 'QAbstractItemModel *
    QPieModelMapperPrivate::m_model'.
    """
    #  reads the data member QAbstractItemModel *
    #      QPieModelMapperPrivate::m_model
    address = self.uglySide.call(
        'ritual_get_22QPieModelMapperPrivate7m_model',
    )
    from ..QtCore import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  @m_first.GET
  def _getM_first(self) -> int:
    """
    Reads Qt's data member 'int QPieModelMapperPrivate::m_first'.
    """
    #  reads the data member int QPieModelMapperPrivate::m_first
    return self.uglySide.call('ritual_get_22QPieModelMapperPrivate7m_first')

  @m_count.GET
  def _getM_count(self) -> int:
    """
    Reads Qt's data member 'int QPieModelMapperPrivate::m_count'.
    """
    #  reads the data member int QPieModelMapperPrivate::m_count
    return self.uglySide.call('ritual_get_22QPieModelMapperPrivate7m_count')

  @m_orientation.GET
  def _getM_orientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation
    QPieModelMapperPrivate::m_orientation'.
    """
    #  reads the data member Qt::Orientation
    #      QPieModelMapperPrivate::m_orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_22QPieModelMapperPrivate13m_orientation',
    ))

  @m_valuesSection.GET
  def _getM_valuesSection(self) -> int:
    """
    Reads Qt's data member 'int QPieModelMapperPrivate::m_valuesSection'.
    """
    #  reads the data member int QPieModelMapperPrivate::m_valuesSection
    return self.uglySide.call(
        'ritual_get_22QPieModelMapperPrivate15m_valuesSection',
    )

  @m_labelsSection.GET
  def _getM_labelsSection(self) -> int:
    """
    Reads Qt's data member 'int QPieModelMapperPrivate::m_labelsSection'.
    """
    #  reads the data member int QPieModelMapperPrivate::m_labelsSection
    return self.uglySide.call(
        'ritual_get_22QPieModelMapperPrivate15m_labelsSection',
    )

  @m_seriesSignalsBlock.GET
  def _getM_seriesSignalsBlock(self) -> bool:
    """
    Reads Qt's data member 'bool
    QPieModelMapperPrivate::m_seriesSignalsBlock'.
    """
    #  reads the data member bool
    #      QPieModelMapperPrivate::m_seriesSignalsBlock
    return self.uglySide.call(
        'ritual_get_22QPieModelMapperPrivate20m_seriesSignalsBlock',
    )

  @m_modelSignalsBlock.GET
  def _getM_modelSignalsBlock(self) -> bool:
    """
    Reads Qt's data member 'bool
    QPieModelMapperPrivate::m_modelSignalsBlock'.
    """
    #  reads the data member bool QPieModelMapperPrivate::m_modelSignalsBlock
    return self.uglySide.call(
        'ritual_get_22QPieModelMapperPrivate19m_modelSignalsBlock',
    )

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QPieModelMapper]:
    """
    Reads Qt's data member 'QPieModelMapper * QPieModelMapperPrivate::q_ptr'.
    """
    #  reads the data member QPieModelMapper * QPieModelMapperPrivate::q_ptr
    address = self.uglySide.call('ritual_get_22QPieModelMapperPrivate5q_ptr')
    from . import QPieModelMapper
    return QPieModelMapper._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPieModelMapperPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPieModelMapperPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QPieModelMapperPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QModelIndex)
  def pieSlice(self, index: QModelIndex) -> Optional[QPieSlice]:
    """
    Calls Qt's 'QPieSlice *QPieModelMapperPrivate::pieSlice(QModelIndex
    index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#pieSlice

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Optional[QPieSlice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPieSlice *QPieModelMapperPrivate::pieSlice(QModelIndex index) const
    address = self.uglySide.call(
        'ritual_ZNK22QPieModelMapperPrivate8pieSliceE11QModelIndex',
        self._valueOf(index),
    )
    from . import QPieSlice
    return QPieSlice._cuteAt(address)

  @overload(QModelIndex)
  def isLabelIndex(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QPieModelMapperPrivate::isLabelIndex(QModelIndex index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#isLabelIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QPieModelMapperPrivate::isLabelIndex(QModelIndex index) const
    return self.uglySide.call(
        'ritual_ZNK22QPieModelMapperPrivate12isLabelIndexE11QModelIndex',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def isValueIndex(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QPieModelMapperPrivate::isValueIndex(QModelIndex index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#isValueIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QPieModelMapperPrivate::isValueIndex(QModelIndex index) const
    return self.uglySide.call(
        'ritual_ZNK22QPieModelMapperPrivate12isValueIndexE11QModelIndex',
        self._valueOf(index),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_series.SET
  def _setM_series(self, value: QPieSeries) -> None:
    """
    Writes Qt's data member 'QPieSeries * QPieModelMapperPrivate::m_series'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPieSeries
    if not isinstance(value, (QPieSeries, NoneType)):
      raise TypeException('m_series', value, QPieSeries, NoneType)
    #  writes the data member QPieSeries * QPieModelMapperPrivate::m_series
    self.uglySide.call(
        'ritual_set_22QPieModelMapperPrivate8m_series',
        self._addressOf(value),
    )

  @m_slices.SET
  def _setM_slices(self, value: QList[QPieSlice]) -> None:
    """
    Writes Qt's data member 'QList<QPieSlice *>
    QPieModelMapperPrivate::m_slices'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPieSlice
    if isinstance(value, (list, tuple)):
      value = QList[QPieSlice](value)
    if not isinstance(value, QList[QPieSlice]):
      raise TypeException('m_slices', value, QList[QPieSlice])
    #  writes the data member QList<QPieSlice *>
    #      QPieModelMapperPrivate::m_slices
    self.uglySide.call(
        'ritual_set_22QPieModelMapperPrivate8m_slices', self._valueOf(value),
    )

  @m_model.SET
  def _setM_model(self, value: QAbstractItemModel) -> None:
    """
    Writes Qt's data member 'QAbstractItemModel *
    QPieModelMapperPrivate::m_model'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QAbstractItemModel
    if not isinstance(value, (QAbstractItemModel, NoneType)):
      raise TypeException('m_model', value, QAbstractItemModel, NoneType)
    #  writes the data member QAbstractItemModel *
    #      QPieModelMapperPrivate::m_model
    self.uglySide.call(
        'ritual_set_22QPieModelMapperPrivate7m_model',
        self._addressOf(value),
    )

  @m_first.SET
  def _setM_first(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPieModelMapperPrivate::m_first'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_first', value, int)
    #  writes the data member int QPieModelMapperPrivate::m_first
    self.uglySide.call('ritual_set_22QPieModelMapperPrivate7m_first', value)

  @m_count.SET
  def _setM_count(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPieModelMapperPrivate::m_count'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_count', value, int)
    #  writes the data member int QPieModelMapperPrivate::m_count
    self.uglySide.call('ritual_set_22QPieModelMapperPrivate7m_count', value)

  @m_orientation.SET
  def _setM_orientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QPieModelMapperPrivate::m_orientation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('m_orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation
    #      QPieModelMapperPrivate::m_orientation
    self.uglySide.call(
        'ritual_set_22QPieModelMapperPrivate13m_orientation', value.value,
    )

  @m_valuesSection.SET
  def _setM_valuesSection(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPieModelMapperPrivate::m_valuesSection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_valuesSection', value, int)
    #  writes the data member int QPieModelMapperPrivate::m_valuesSection
    self.uglySide.call(
        'ritual_set_22QPieModelMapperPrivate15m_valuesSection', value,
    )

  @m_labelsSection.SET
  def _setM_labelsSection(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPieModelMapperPrivate::m_labelsSection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_labelsSection', value, int)
    #  writes the data member int QPieModelMapperPrivate::m_labelsSection
    self.uglySide.call(
        'ritual_set_22QPieModelMapperPrivate15m_labelsSection', value,
    )

  @m_seriesSignalsBlock.SET
  def _setM_seriesSignalsBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QPieModelMapperPrivate::m_seriesSignalsBlock'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_seriesSignalsBlock', value, bool)
    #  writes the data member bool
    #      QPieModelMapperPrivate::m_seriesSignalsBlock
    self.uglySide.call(
        'ritual_set_22QPieModelMapperPrivate20m_seriesSignalsBlock', value,
    )

  @m_modelSignalsBlock.SET
  def _setM_modelSignalsBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QPieModelMapperPrivate::m_modelSignalsBlock'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_modelSignalsBlock', value, bool)
    #  writes the data member bool
    #      QPieModelMapperPrivate::m_modelSignalsBlock
    self.uglySide.call(
        'ritual_set_22QPieModelMapperPrivate19m_modelSignalsBlock', value,
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QPieModelMapper) -> None:
    """
    Writes Qt's data member 'QPieModelMapper *
    QPieModelMapperPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPieModelMapper
    if not isinstance(value, (QPieModelMapper, NoneType)):
      raise TypeException('q_ptr', value, QPieModelMapper, NoneType)
    #  writes the data member QPieModelMapper * QPieModelMapperPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_22QPieModelMapperPrivate5q_ptr', self._addressOf(value),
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

  @overload(QPieModelMapper)
  @overload(NoneType)
  def __init__(self, q: Optional[QPieModelMapper]) -> None:
    """
    Notes what was given, for Qt's
    'QPieModelMapperPrivate::QPieModelMapperPrivate(QPieModelMapper *q)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#QPieModelMapperPrivate

    Parameters
    ----------

    q : Optional[QPieModelMapper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPieModelMapperPrivate::QPieModelMapperPrivate(QPieModelMapper *q)
    self._noteCreation(QPieModelMapperPrivate, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN22QPieModelMapperPrivateC1EP15QPieModelMapper',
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

  @overload(QModelIndex, QModelIndex)
  def modelUpdated(
      self,
      topLeft: QModelIndex,
      bottomRight: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::modelUpdated(QModelIndex
    topLeft, QModelIndex bottomRight)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#modelUpdated

    Parameters
    ----------

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QPieModelMapperPrivate::modelUpdated(QModelIndex topLeft,
    #      QModelIndex bottomRight)
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate12modelUpdatedE11QModelIndexS0_',
        self._valueOf(topLeft), self._valueOf(bottomRight),
    )

  @overload(QModelIndex, int, int)
  def modelRowsAdded(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::modelRowsAdded(QModelIndex
    parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#modelRowsAdded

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
    #  void QPieModelMapperPrivate::modelRowsAdded(QModelIndex parent, int
    #      start, int end)
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate14modelRowsAddedE11QModelIndexii',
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
    Calls Qt's 'void QPieModelMapperPrivate::modelRowsRemoved(QModelIndex
    parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#modelRowsRemoved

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
    #  void QPieModelMapperPrivate::modelRowsRemoved(QModelIndex parent, int
    #      start, int end)
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate16modelRowsRemovedE11QModelIndexi'
        'i',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def modelColumnsAdded(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::modelColumnsAdded(QModelIndex
    parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#modelColumnsAdded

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
    #  void QPieModelMapperPrivate::modelColumnsAdded(QModelIndex parent, int
    #      start, int end)
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate17modelColumnsAddedE11QModelIndex'
        'ii',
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
    Calls Qt's 'void QPieModelMapperPrivate::modelColumnsRemoved(QModelIndex
    parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#modelColumnsRemoved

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
    #  void QPieModelMapperPrivate::modelColumnsRemoved(QModelIndex parent,
    #      int start, int end)
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate19modelColumnsRemovedE11QModelInd'
        'exii',
        self._valueOf(parent), start, end,
    )

  def handleModelDestroyed(self) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::handleModelDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#handleModelDestroyed
    """
    #  void QPieModelMapperPrivate::handleModelDestroyed()
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate20handleModelDestroyedEv',
    )

  @overload(QList[QPieSlice])
  def slicesAdded(self, slices: QList[QPieSlice]) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::slicesAdded(const
    QList<QPieSlice *> &slices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#slicesAdded

    Parameters
    ----------

    slices : QList[QPieSlice]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QPieModelMapperPrivate::slicesAdded(const QList<QPieSlice *>
    #      &slices)
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate11slicesAddedERK5QListIP9QPieSlic'
        'eE',
        self._valueOf(slices),
    )

  @overload(QList[QPieSlice])
  def slicesRemoved(self, slices: QList[QPieSlice]) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::slicesRemoved(const
    QList<QPieSlice *> &slices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#slicesRemoved

    Parameters
    ----------

    slices : QList[QPieSlice]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QPieModelMapperPrivate::slicesRemoved(const QList<QPieSlice *>
    #      &slices)
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate13slicesRemovedERK5QListIP9QPieSl'
        'iceE',
        self._valueOf(slices),
    )

  def sliceLabelChanged(self) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::sliceLabelChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#sliceLabelChanged
    """
    #  void QPieModelMapperPrivate::sliceLabelChanged()
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate17sliceLabelChangedEv',
    )

  def sliceValueChanged(self) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::sliceValueChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#sliceValueChanged
    """
    #  void QPieModelMapperPrivate::sliceValueChanged()
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate17sliceValueChangedEv',
    )

  def handleSeriesDestroyed(self) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::handleSeriesDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#handleSeriesDestroyed
    """
    #  void QPieModelMapperPrivate::handleSeriesDestroyed()
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate21handleSeriesDestroyedEv',
    )

  def initializePieFromModel(self) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::initializePieFromModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#initializePieFromModel
    """
    #  void QPieModelMapperPrivate::initializePieFromModel()
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate22initializePieFromModelEv',
    )

  @overload(int)
  def valueModelIndex(self, slicePos: int) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QPieModelMapperPrivate::valueModelIndex(int
    slicePos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#valueModelIndex

    Parameters
    ----------

    slicePos : int
      Passed on as it is.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QPieModelMapperPrivate::valueModelIndex(int slicePos)
    address = self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate15valueModelIndexEi', slicePos,
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int)
  def labelModelIndex(self, slicePos: int) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QPieModelMapperPrivate::labelModelIndex(int
    slicePos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#labelModelIndex

    Parameters
    ----------

    slicePos : int
      Passed on as it is.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QPieModelMapperPrivate::labelModelIndex(int slicePos)
    address = self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate15labelModelIndexEi', slicePos,
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int, int)
  def insertData(self, start: int, end: int) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::insertData(int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#insertData

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QPieModelMapperPrivate::insertData(int start, int end)
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate10insertDataEii', start, end,
    )

  @overload(int, int)
  def removeData(self, start: int, end: int) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::removeData(int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#removeData

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QPieModelMapperPrivate::removeData(int start, int end)
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate10removeDataEii', start, end,
    )

  @overload()
  @overload(bool)
  def blockModelSignals(self, block: bool = True) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::blockModelSignals(bool block)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#blockModelSignals

    Parameters
    ----------

    block : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QPieModelMapperPrivate::blockModelSignals(bool block)
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate17blockModelSignalsEb', block,
    )

  @overload()
  @overload(bool)
  def blockSeriesSignals(self, block: bool = True) -> None:
    """
    Calls Qt's 'void QPieModelMapperPrivate::blockSeriesSignals(bool block)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#blockSeriesSignals

    Parameters
    ----------

    block : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QPieModelMapperPrivate::blockSeriesSignals(bool block)
    self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate18blockSeriesSignalsEb', block,
    )

  def q_func(self) -> Optional[QPieModelMapper]:
    """
    Calls Qt's 'QPieModelMapper *QPieModelMapperPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qpiemodelmapperprivate.html#q_func

    Returns
    -------

    Optional[QPieModelMapper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPieModelMapper *QPieModelMapperPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QPieModelMapperPrivate6q_funcEv',
    )
    from . import QPieModelMapper
    return QPieModelMapper._cuteAt(address)
