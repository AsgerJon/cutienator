"""
QBarModelMapperPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qbarmodelmapper_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QBarModelMapperPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QModelIndex
  from . import QBarModelMapper, QBarSet
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBarModelMapperPrivate(QObjectPrivate):
  """
  The cute side of Qt's QBarModelMapperPrivate: a plain Python object
  standing in front of one C++ QBarModelMapperPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QBarModelMapperPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QBarModelMapperPrivate that has a ritual and that
  Python can call so far, 9 names in all: 'q_func', 'barModelIndex',
  'blockSeriesSignals', 'blockModelSignals', 'barSet', 'modelUpdated',
  'modelHeaderDataUpdated', 'handleModelDestroyed', 'handleSeriesDestroyed'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QBarModelMapperPrivate that Python can read are attributes, 10 in all:
  'm_model', 'm_series', 'm_barSets', 'm_firstBarSetSection',
  'm_lastBarSetSection', 'm_count', 'm_first', 'm_orientation',
  'm_seriesSignalsBlock', 'm_modelSignalsBlock'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QBarModelMapper *QBarModelMapperPrivate::q_func() const':
    takes in Python what 'QBarModelMapper *QBarModelMapperPrivate::q_func()'
    takes.
  - Qt's 'QBarModelMapperPrivate::~QBarModelMapperPrivate()': the destructor:
    Python never removes a C++ QBarModelMapperPrivate.

  What has no ritual
  ------------------

  17 of the 29 functions Qt declares: 12 leans on 'QBarModelMapperPrivate; 4
  forbidden; 1 Qt's library has no name for it, and its code in Qt's source
  does not compile apart from its file.

  What to expect
  --------------

  - The C++ QBarModelMapperPrivate is created at the first use, not by
    'QBarModelMapperPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBarModelMapperPrivate.
  - Each name of Qt's QBarModelMapperPrivate that has no cute function yet,
    'barSetsAdded', 'barSetsRemoved', 'handleBarLabelChanged',
    'handleBarValueChanged', 'handleValuesAdded', 'initializeBarsFromModel',
    'insertData', 'modelColumnsAdded', 'modelColumnsRemoved',
    'modelRowsAdded', 'modelRowsRemoved', 'removeData', 'valuesRemoved',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBarModelMapperPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ QBarModelMapperPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QBarModelMapperPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBarModelMapperPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_model = Field()
  m_series = Field()
  m_barSets = Field()
  m_firstBarSetSection = Field()
  m_lastBarSetSection = Field()
  m_count = Field()
  m_first = Field()
  m_orientation = Field()
  m_seriesSignalsBlock = Field()
  m_modelSignalsBlock = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_model.GET
  def _getM_model(self) -> Optional[QAbstractItemModel]:
    """
    Reads Qt's data member 'QAbstractItemModel *
    QBarModelMapperPrivate::m_model'.
    """
    #  reads the data member QAbstractItemModel *
    #      QBarModelMapperPrivate::m_model
    address = self.uglySide.call(
        'ritual_get_22QBarModelMapperPrivate7m_model',
    )
    from ..QtCore import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  @m_series.GET
  def _getM_series(self) -> Optional[QBarSeries]:
    """
    Reads Qt's data member 'QBarSeries * QBarModelMapperPrivate::m_series'.
    """
    #  reads the data member QBarSeries * QBarModelMapperPrivate::m_series
    address = self.uglySide.call(
        'ritual_get_22QBarModelMapperPrivate8m_series',
    )
    from . import QBarSeries
    return QBarSeries._cuteAt(address)

  @m_barSets.GET
  def _getM_barSets(self) -> QList[QBarSet]:
    """
    Reads Qt's data member 'QList<QBarSet *>
    QBarModelMapperPrivate::m_barSets' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QBarModelMapperPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QBarSet *>
    #      QBarModelMapperPrivate::m_barSets
    address = self.uglySide.call(
        'ritual_get_22QBarModelMapperPrivate9m_barSets',
    )
    from . import QBarSet
    return QList[QBarSet]._cuteInside(address, self)

  @m_firstBarSetSection.GET
  def _getM_firstBarSetSection(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QBarModelMapperPrivate::m_firstBarSetSection'.
    """
    #  reads the data member qsizetype
    #      QBarModelMapperPrivate::m_firstBarSetSection
    return self.uglySide.call(
        'ritual_get_22QBarModelMapperPrivate20m_firstBarSetSection',
    )

  @m_lastBarSetSection.GET
  def _getM_lastBarSetSection(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QBarModelMapperPrivate::m_lastBarSetSection'.
    """
    #  reads the data member qsizetype
    #      QBarModelMapperPrivate::m_lastBarSetSection
    return self.uglySide.call(
        'ritual_get_22QBarModelMapperPrivate19m_lastBarSetSection',
    )

  @m_count.GET
  def _getM_count(self) -> int:
    """
    Reads Qt's data member 'qsizetype QBarModelMapperPrivate::m_count'.
    """
    #  reads the data member qsizetype QBarModelMapperPrivate::m_count
    return self.uglySide.call('ritual_get_22QBarModelMapperPrivate7m_count')

  @m_first.GET
  def _getM_first(self) -> int:
    """
    Reads Qt's data member 'qsizetype QBarModelMapperPrivate::m_first'.
    """
    #  reads the data member qsizetype QBarModelMapperPrivate::m_first
    return self.uglySide.call('ritual_get_22QBarModelMapperPrivate7m_first')

  @m_orientation.GET
  def _getM_orientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation
    QBarModelMapperPrivate::m_orientation'.
    """
    #  reads the data member Qt::Orientation
    #      QBarModelMapperPrivate::m_orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_22QBarModelMapperPrivate13m_orientation',
    ))

  @m_seriesSignalsBlock.GET
  def _getM_seriesSignalsBlock(self) -> bool:
    """
    Reads Qt's data member 'bool
    QBarModelMapperPrivate::m_seriesSignalsBlock'.
    """
    #  reads the data member bool
    #      QBarModelMapperPrivate::m_seriesSignalsBlock
    return self.uglySide.call(
        'ritual_get_22QBarModelMapperPrivate20m_seriesSignalsBlock',
    )

  @m_modelSignalsBlock.GET
  def _getM_modelSignalsBlock(self) -> bool:
    """
    Reads Qt's data member 'bool
    QBarModelMapperPrivate::m_modelSignalsBlock'.
    """
    #  reads the data member bool QBarModelMapperPrivate::m_modelSignalsBlock
    return self.uglySide.call(
        'ritual_get_22QBarModelMapperPrivate19m_modelSignalsBlock',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_model.SET
  def _setM_model(self, value: QAbstractItemModel) -> None:
    """
    Writes Qt's data member 'QAbstractItemModel *
    QBarModelMapperPrivate::m_model'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QAbstractItemModel
    if not isinstance(value, (QAbstractItemModel, NoneType)):
      raise TypeException('m_model', value, QAbstractItemModel, NoneType)
    #  writes the data member QAbstractItemModel *
    #      QBarModelMapperPrivate::m_model
    self.uglySide.call(
        'ritual_set_22QBarModelMapperPrivate7m_model',
        self._addressOf(value),
    )

  @m_series.SET
  def _setM_series(self, value: QBarSeries) -> None:
    """
    Writes Qt's data member 'QBarSeries * QBarModelMapperPrivate::m_series'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QBarSeries
    if not isinstance(value, (QBarSeries, NoneType)):
      raise TypeException('m_series', value, QBarSeries, NoneType)
    #  writes the data member QBarSeries * QBarModelMapperPrivate::m_series
    self.uglySide.call(
        'ritual_set_22QBarModelMapperPrivate8m_series',
        self._addressOf(value),
    )

  @m_barSets.SET
  def _setM_barSets(self, value: QList[QBarSet]) -> None:
    """
    Writes Qt's data member 'QList<QBarSet *>
    QBarModelMapperPrivate::m_barSets'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QBarSet
    if isinstance(value, (list, tuple)):
      value = QList[QBarSet](value)
    if not isinstance(value, QList[QBarSet]):
      raise TypeException('m_barSets', value, QList[QBarSet])
    #  writes the data member QList<QBarSet *>
    #      QBarModelMapperPrivate::m_barSets
    self.uglySide.call(
        'ritual_set_22QBarModelMapperPrivate9m_barSets',
        self._valueOf(value),
    )

  @m_firstBarSetSection.SET
  def _setM_firstBarSetSection(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QBarModelMapperPrivate::m_firstBarSetSection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_firstBarSetSection', value, int)
    #  writes the data member qsizetype
    #      QBarModelMapperPrivate::m_firstBarSetSection
    self.uglySide.call(
        'ritual_set_22QBarModelMapperPrivate20m_firstBarSetSection', value,
    )

  @m_lastBarSetSection.SET
  def _setM_lastBarSetSection(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QBarModelMapperPrivate::m_lastBarSetSection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lastBarSetSection', value, int)
    #  writes the data member qsizetype
    #      QBarModelMapperPrivate::m_lastBarSetSection
    self.uglySide.call(
        'ritual_set_22QBarModelMapperPrivate19m_lastBarSetSection', value,
    )

  @m_count.SET
  def _setM_count(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QBarModelMapperPrivate::m_count'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_count', value, int)
    #  writes the data member qsizetype QBarModelMapperPrivate::m_count
    self.uglySide.call('ritual_set_22QBarModelMapperPrivate7m_count', value)

  @m_first.SET
  def _setM_first(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QBarModelMapperPrivate::m_first'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_first', value, int)
    #  writes the data member qsizetype QBarModelMapperPrivate::m_first
    self.uglySide.call('ritual_set_22QBarModelMapperPrivate7m_first', value)

  @m_orientation.SET
  def _setM_orientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QBarModelMapperPrivate::m_orientation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('m_orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation
    #      QBarModelMapperPrivate::m_orientation
    self.uglySide.call(
        'ritual_set_22QBarModelMapperPrivate13m_orientation', value.value,
    )

  @m_seriesSignalsBlock.SET
  def _setM_seriesSignalsBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QBarModelMapperPrivate::m_seriesSignalsBlock'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_seriesSignalsBlock', value, bool)
    #  writes the data member bool
    #      QBarModelMapperPrivate::m_seriesSignalsBlock
    self.uglySide.call(
        'ritual_set_22QBarModelMapperPrivate20m_seriesSignalsBlock', value,
    )

  @m_modelSignalsBlock.SET
  def _setM_modelSignalsBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QBarModelMapperPrivate::m_modelSignalsBlock'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_modelSignalsBlock', value, bool)
    #  writes the data member bool
    #      QBarModelMapperPrivate::m_modelSignalsBlock
    self.uglySide.call(
        'ritual_set_22QBarModelMapperPrivate19m_modelSignalsBlock', value,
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
    Notes what was given, for Qt's
    'QBarModelMapperPrivate::QBarModelMapperPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarmodelmapperprivate.html#QBarModelMapperPrivate
    """
    #  QBarModelMapperPrivate::QBarModelMapperPrivate()
    self._noteCreation(QBarModelMapperPrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN22QBarModelMapperPrivateC1Ev',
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

  def q_func(self) -> Optional[QBarModelMapper]:
    """
    Calls Qt's 'QBarModelMapper *QBarModelMapperPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qbarmodelmapperprivate.html#q_func

    Returns
    -------

    Optional[QBarModelMapper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBarModelMapper *QBarModelMapperPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QBarModelMapperPrivate6q_funcEv',
    )
    from . import QBarModelMapper
    return QBarModelMapper._cuteAt(address)

  @overload(int, int)
  def barModelIndex(self, barSection: int, posInBar: int) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QBarModelMapperPrivate::barModelIndex(qsizetype
    barSection, qsizetype posInBar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarmodelmapperprivate.html#barModelIndex

    Parameters
    ----------

    barSection : int
      Passed on as it is.

    posInBar : int
      Passed on as it is.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QBarModelMapperPrivate::barModelIndex(qsizetype
    #      barSection, qsizetype posInBar)
    address = self.uglySide.call(
        'ritual_ZN22QBarModelMapperPrivate13barModelIndexExx',
        barSection, posInBar,
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload()
  @overload(bool)
  def blockSeriesSignals(self, block: bool = True) -> None:
    """
    Calls Qt's 'void QBarModelMapperPrivate::blockSeriesSignals(const bool
    block)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarmodelmapperprivate.html#blockSeriesSignals

    Parameters
    ----------

    block : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QBarModelMapperPrivate::blockSeriesSignals(const bool block)
    self.uglySide.call(
        'ritual_ZN22QBarModelMapperPrivate18blockSeriesSignalsEb', block,
    )

  @overload()
  @overload(bool)
  def blockModelSignals(self, block: bool = True) -> None:
    """
    Calls Qt's 'void QBarModelMapperPrivate::blockModelSignals(const bool
    block)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarmodelmapperprivate.html#blockModelSignals

    Parameters
    ----------

    block : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QBarModelMapperPrivate::blockModelSignals(const bool block)
    self.uglySide.call(
        'ritual_ZN22QBarModelMapperPrivate17blockModelSignalsEb', block,
    )

  @overload(QModelIndex)
  def barSet(self, index: QModelIndex) -> Optional[QBarSet]:
    """
    Calls Qt's 'QBarSet *QBarModelMapperPrivate::barSet(QModelIndex index)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarmodelmapperprivate.html#barSet

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Optional[QBarSet]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBarSet *QBarModelMapperPrivate::barSet(QModelIndex index)
    address = self.uglySide.call(
        'ritual_ZN22QBarModelMapperPrivate6barSetE11QModelIndex',
        self._valueOf(index),
    )
    from . import QBarSet
    return QBarSet._cuteAt(address)

  @overload(QModelIndex, QModelIndex)
  def modelUpdated(
      self,
      topLeft: QModelIndex,
      bottomRight: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void QBarModelMapperPrivate::modelUpdated(QModelIndex
    topLeft, QModelIndex bottomRight)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarmodelmapperprivate.html#modelUpdated

    Parameters
    ----------

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QBarModelMapperPrivate::modelUpdated(QModelIndex topLeft,
    #      QModelIndex bottomRight)
    self.uglySide.call(
        'ritual_ZN22QBarModelMapperPrivate12modelUpdatedE11QModelIndexS0_',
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
    QBarModelMapperPrivate::modelHeaderDataUpdated(Qt::Orientation
    orientation, qsizetype first, qsizetype last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarmodelmapperprivate.html#modelHeaderDataUpdated

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QBarModelMapperPrivate::modelHeaderDataUpdated(Qt::Orientation
    #      orientation, qsizetype first, qsizetype last)
    self.uglySide.call(
        'ritual_ZN22QBarModelMapperPrivate22modelHeaderDataUpdatedEN2Qt11Or'
        'ientationExx',
        orientation.value, first, last,
    )

  def handleModelDestroyed(self) -> None:
    """
    Calls Qt's 'void QBarModelMapperPrivate::handleModelDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarmodelmapperprivate.html#handleModelDestroyed
    """
    #  void QBarModelMapperPrivate::handleModelDestroyed()
    self.uglySide.call(
        'ritual_ZN22QBarModelMapperPrivate20handleModelDestroyedEv',
    )

  def handleSeriesDestroyed(self) -> None:
    """
    Calls Qt's 'void QBarModelMapperPrivate::handleSeriesDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarmodelmapperprivate.html#handleSeriesDestroyed
    """
    #  void QBarModelMapperPrivate::handleSeriesDestroyed()
    self.uglySide.call(
        'ritual_ZN22QBarModelMapperPrivate21handleSeriesDestroyedEv',
    )

  @staticmethod
  def barSetsAdded(*__, **_) -> Never:
    """
    Qt's 'void QBarModelMapperPrivate::barSetsAdded(const QList<QBarSet *>
    &sets)': leans on 'QBarModelMapperPrivate::initializeBarsFromModel()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QBarModelMapperPrivate.barSetsAdded' has no cute function yet. "
        "Qt's 'void QBarModelMapperPrivate::barSetsAdded(const "
        "QList<QBarSet *> &sets)': leans on "
        "'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def barSetsRemoved(*__, **_) -> Never:
    """
    Qt's 'void QBarModelMapperPrivate::barSetsRemoved(const QList<QBarSet *>
    &sets)': leans on 'QBarModelMapperPrivate::initializeBarsFromModel()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QBarModelMapperPrivate.barSetsRemoved' has no cute function yet. "
        "Qt's 'void QBarModelMapperPrivate::barSetsRemoved(const "
        "QList<QBarSet *> &sets)': leans on "
        "'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def handleBarLabelChanged(*__, **_) -> Never:
    """
    Qt's 'void QBarModelMapperPrivate::handleBarLabelChanged(QBarSet *set)':
    leans on 'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QBarModelMapperPrivate.handleBarLabelChanged' has no cute "
        "function yet. Qt's 'void "
        "QBarModelMapperPrivate::handleBarLabelChanged(QBarSet *set)': "
        "leans on 'QBarModelMapperPrivate::initializeBarsFromModel()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def handleBarValueChanged(*__, **_) -> Never:
    """
    Qt's 'void QBarModelMapperPrivate::handleBarValueChanged(QBarSet *set,
    qsizetype index)': leans on
    'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QBarModelMapperPrivate.handleBarValueChanged' has no cute "
        "function yet. Qt's 'void "
        "QBarModelMapperPrivate::handleBarValueChanged(QBarSet *set, "
        "qsizetype index)': leans on "
        "'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def handleValuesAdded(*__, **_) -> Never:
    """
    Qt's 'void QBarModelMapperPrivate::handleValuesAdded(QBarSet *set,
    qsizetype index, qsizetype count)': leans on
    'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QBarModelMapperPrivate.handleValuesAdded' has no cute function "
        "yet. Qt's 'void QBarModelMapperPrivate::handleValuesAdded(QBarSet "
        "*set, qsizetype index, qsizetype count)': leans on "
        "'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def initializeBarsFromModel(*__, **_) -> Never:
    """
    Qt's 'void QBarModelMapperPrivate::initializeBarsFromModel()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'QGraphs2DBarModelMapperInitBarsFromModel'.
    """
    raise NotImplementedError(
        "'QBarModelMapperPrivate.initializeBarsFromModel' has no cute "
        "function yet. Qt's 'void "
        "QBarModelMapperPrivate::initializeBarsFromModel()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QGraphs2DBarModelMapperInitBarsFromModel'.")

  @staticmethod
  def insertData(*__, **_) -> Never:
    """
    Qt's 'void QBarModelMapperPrivate::insertData(qsizetype start, qsizetype
    end)': leans on 'QBarModelMapperPrivate::initializeBarsFromModel()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QBarModelMapperPrivate.insertData' has no cute function yet. Qt's "
        "'void QBarModelMapperPrivate::insertData(qsizetype start, "
        "qsizetype end)': leans on "
        "'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def modelColumnsAdded(*__, **_) -> Never:
    """
    Qt's 'void QBarModelMapperPrivate::modelColumnsAdded(QModelIndex parent,
    qsizetype start, qsizetype end)': leans on
    'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QBarModelMapperPrivate.modelColumnsAdded' has no cute function "
        "yet. Qt's 'void "
        "QBarModelMapperPrivate::modelColumnsAdded(QModelIndex parent, "
        "qsizetype start, qsizetype end)': leans on "
        "'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def modelColumnsRemoved(*__, **_) -> Never:
    """
    Qt's 'void QBarModelMapperPrivate::modelColumnsRemoved(QModelIndex
    parent, qsizetype start, qsizetype end)': leans on
    'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QBarModelMapperPrivate.modelColumnsRemoved' has no cute function "
        "yet. Qt's 'void "
        "QBarModelMapperPrivate::modelColumnsRemoved(QModelIndex parent, "
        "qsizetype start, qsizetype end)': leans on "
        "'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def modelRowsAdded(*__, **_) -> Never:
    """
    Qt's 'void QBarModelMapperPrivate::modelRowsAdded(QModelIndex parent,
    qsizetype start, qsizetype end)': leans on
    'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QBarModelMapperPrivate.modelRowsAdded' has no cute function yet. "
        "Qt's 'void QBarModelMapperPrivate::modelRowsAdded(QModelIndex "
        "parent, qsizetype start, qsizetype end)': leans on "
        "'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def modelRowsRemoved(*__, **_) -> Never:
    """
    Qt's 'void QBarModelMapperPrivate::modelRowsRemoved(QModelIndex parent,
    qsizetype start, qsizetype end)': leans on
    'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QBarModelMapperPrivate.modelRowsRemoved' has no cute function "
        "yet. Qt's 'void "
        "QBarModelMapperPrivate::modelRowsRemoved(QModelIndex parent, "
        "qsizetype start, qsizetype end)': leans on "
        "'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def removeData(*__, **_) -> Never:
    """
    Qt's 'void QBarModelMapperPrivate::removeData(qsizetype start, qsizetype
    end)': leans on 'QBarModelMapperPrivate::initializeBarsFromModel()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QBarModelMapperPrivate.removeData' has no cute function yet. Qt's "
        "'void QBarModelMapperPrivate::removeData(qsizetype start, "
        "qsizetype end)': leans on "
        "'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def valuesRemoved(*__, **_) -> Never:
    """
    Qt's 'void QBarModelMapperPrivate::valuesRemoved(qsizetype index,
    qsizetype count)': leans on
    'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QBarModelMapperPrivate.valuesRemoved' has no cute function yet. "
        "Qt's 'void QBarModelMapperPrivate::valuesRemoved(qsizetype index, "
        "qsizetype count)': leans on "
        "'QBarModelMapperPrivate::initializeBarsFromModel()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
