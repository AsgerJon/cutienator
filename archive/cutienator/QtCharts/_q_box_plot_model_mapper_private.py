"""
QBoxPlotModelMapperPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qboxplotmodelmapper_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QBoxPlotModelMapperPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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
  from . import QBoxPlotModelMapper, QBoxSet
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBoxPlotModelMapper = WAIT['QBoxPlotModelMapper']
  QBoxSet = WAIT['QBoxSet']
  QModelIndex = WAIT['QModelIndex']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBoxPlotModelMapperPrivate(QObject):
  """
  The cute side of Qt's QBoxPlotModelMapperPrivate: a plain Python object
  standing in front of one C++ QBoxPlotModelMapperPrivate.

  It is built on the cute 'QObject', as Qt's QBoxPlotModelMapperPrivate is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QBoxPlotModelMapperPrivate that has a ritual and
  that Python can call so far, 21 names in all: 'metaObject', 'tr',
  'modelUpdated', 'modelHeaderDataUpdated', 'modelRowsAdded',
  'modelRowsRemoved', 'modelColumnsAdded', 'modelColumnsRemoved',
  'handleModelDestroyed', 'boxSetsAdded', 'boxSetsRemoved',
  'boxValueChanged', 'handleSeriesDestroyed', 'initializeBoxFromModel',
  'boxSet', 'boxModelIndex', 'insertData', 'removeData', 'blockModelSignals',
  'blockSeriesSignals', 'q_func'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QBoxPlotModelMapperPrivate that Python
  can read are attributes, 11 in all: 'm_series', 'm_boxSets', 'm_model',
  'm_first', 'm_count', 'm_orientation', 'm_firstBoxSetSection',
  'm_lastBoxSetSection', 'm_seriesSignalsBlock', 'm_modelSignalsBlock',
  'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QBoxPlotModelMapperPrivate::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QBoxPlotModelMapperPrivate::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QBoxPlotModelMapper *QBoxPlotModelMapperPrivate::q_func()
    const': takes in Python what 'QBoxPlotModelMapper
    *QBoxPlotModelMapperPrivate::q_func()' takes.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QBoxPlotModelMapperPrivate is created at the first use, not by
    'QBoxPlotModelMapperPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBoxPlotModelMapperPrivate.
  - Qt tells when it has removed the C++ QBoxPlotModelMapperPrivate. Every
    call on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QBoxPlotModelMapperPrivate::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#tr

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
    #  QString QBoxPlotModelMapperPrivate::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN26QBoxPlotModelMapperPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBoxPlotModelMapperPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBoxPlotModelMapperPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_series = Field()
  m_boxSets = Field()
  m_model = Field()
  m_first = Field()
  m_count = Field()
  m_orientation = Field()
  m_firstBoxSetSection = Field()
  m_lastBoxSetSection = Field()
  m_seriesSignalsBlock = Field()
  m_modelSignalsBlock = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_series.GET
  def _getM_series(self) -> Optional[QBoxPlotSeries]:
    """
    Reads Qt's data member 'QBoxPlotSeries *
    QBoxPlotModelMapperPrivate::m_series'.
    """
    #  reads the data member QBoxPlotSeries *
    #      QBoxPlotModelMapperPrivate::m_series
    address = self.uglySide.call(
        'ritual_get_26QBoxPlotModelMapperPrivate8m_series',
    )
    from . import QBoxPlotSeries
    return QBoxPlotSeries._cuteAt(address)

  @m_boxSets.GET
  def _getM_boxSets(self) -> QList[QBoxSet]:
    """
    Reads Qt's data member 'QList<QBoxSet *>
    QBoxPlotModelMapperPrivate::m_boxSets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QBoxPlotModelMapperPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QBoxSet *>
    #      QBoxPlotModelMapperPrivate::m_boxSets
    address = self.uglySide.call(
        'ritual_get_26QBoxPlotModelMapperPrivate9m_boxSets',
    )
    from . import QBoxSet
    return QList[QBoxSet]._cuteInside(address, self)

  @m_model.GET
  def _getM_model(self) -> Optional[QAbstractItemModel]:
    """
    Reads Qt's data member 'QAbstractItemModel *
    QBoxPlotModelMapperPrivate::m_model'.
    """
    #  reads the data member QAbstractItemModel *
    #      QBoxPlotModelMapperPrivate::m_model
    address = self.uglySide.call(
        'ritual_get_26QBoxPlotModelMapperPrivate7m_model',
    )
    from ..QtCore import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  @m_first.GET
  def _getM_first(self) -> int:
    """
    Reads Qt's data member 'int QBoxPlotModelMapperPrivate::m_first'.
    """
    #  reads the data member int QBoxPlotModelMapperPrivate::m_first
    return self.uglySide.call(
        'ritual_get_26QBoxPlotModelMapperPrivate7m_first',
    )

  @m_count.GET
  def _getM_count(self) -> int:
    """
    Reads Qt's data member 'int QBoxPlotModelMapperPrivate::m_count'.
    """
    #  reads the data member int QBoxPlotModelMapperPrivate::m_count
    return self.uglySide.call(
        'ritual_get_26QBoxPlotModelMapperPrivate7m_count',
    )

  @m_orientation.GET
  def _getM_orientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation
    QBoxPlotModelMapperPrivate::m_orientation'.
    """
    #  reads the data member Qt::Orientation
    #      QBoxPlotModelMapperPrivate::m_orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_26QBoxPlotModelMapperPrivate13m_orientation',
    ))

  @m_firstBoxSetSection.GET
  def _getM_firstBoxSetSection(self) -> int:
    """
    Reads Qt's data member 'int
    QBoxPlotModelMapperPrivate::m_firstBoxSetSection'.
    """
    #  reads the data member int
    #      QBoxPlotModelMapperPrivate::m_firstBoxSetSection
    return self.uglySide.call(
        'ritual_get_26QBoxPlotModelMapperPrivate20m_firstBoxSetSection',
    )

  @m_lastBoxSetSection.GET
  def _getM_lastBoxSetSection(self) -> int:
    """
    Reads Qt's data member 'int
    QBoxPlotModelMapperPrivate::m_lastBoxSetSection'.
    """
    #  reads the data member int
    #      QBoxPlotModelMapperPrivate::m_lastBoxSetSection
    return self.uglySide.call(
        'ritual_get_26QBoxPlotModelMapperPrivate19m_lastBoxSetSection',
    )

  @m_seriesSignalsBlock.GET
  def _getM_seriesSignalsBlock(self) -> bool:
    """
    Reads Qt's data member 'bool
    QBoxPlotModelMapperPrivate::m_seriesSignalsBlock'.
    """
    #  reads the data member bool
    #      QBoxPlotModelMapperPrivate::m_seriesSignalsBlock
    return self.uglySide.call(
        'ritual_get_26QBoxPlotModelMapperPrivate20m_seriesSignalsBlock',
    )

  @m_modelSignalsBlock.GET
  def _getM_modelSignalsBlock(self) -> bool:
    """
    Reads Qt's data member 'bool
    QBoxPlotModelMapperPrivate::m_modelSignalsBlock'.
    """
    #  reads the data member bool
    #      QBoxPlotModelMapperPrivate::m_modelSignalsBlock
    return self.uglySide.call(
        'ritual_get_26QBoxPlotModelMapperPrivate19m_modelSignalsBlock',
    )

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QBoxPlotModelMapper]:
    """
    Reads Qt's data member 'QBoxPlotModelMapper *
    QBoxPlotModelMapperPrivate::q_ptr'.
    """
    #  reads the data member QBoxPlotModelMapper *
    #      QBoxPlotModelMapperPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_26QBoxPlotModelMapperPrivate5q_ptr',
    )
    from . import QBoxPlotModelMapper
    return QBoxPlotModelMapper._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QBoxPlotModelMapperPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QBoxPlotModelMapperPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK26QBoxPlotModelMapperPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_series.SET
  def _setM_series(self, value: QBoxPlotSeries) -> None:
    """
    Writes Qt's data member 'QBoxPlotSeries *
    QBoxPlotModelMapperPrivate::m_series'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QBoxPlotSeries
    if not isinstance(value, (QBoxPlotSeries, NoneType)):
      raise TypeException('m_series', value, QBoxPlotSeries, NoneType)
    #  writes the data member QBoxPlotSeries *
    #      QBoxPlotModelMapperPrivate::m_series
    self.uglySide.call(
        'ritual_set_26QBoxPlotModelMapperPrivate8m_series',
        self._addressOf(value),
    )

  @m_boxSets.SET
  def _setM_boxSets(self, value: QList[QBoxSet]) -> None:
    """
    Writes Qt's data member 'QList<QBoxSet *>
    QBoxPlotModelMapperPrivate::m_boxSets'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QBoxSet
    if isinstance(value, (list, tuple)):
      value = QList[QBoxSet](value)
    if not isinstance(value, QList[QBoxSet]):
      raise TypeException('m_boxSets', value, QList[QBoxSet])
    #  writes the data member QList<QBoxSet *>
    #      QBoxPlotModelMapperPrivate::m_boxSets
    self.uglySide.call(
        'ritual_set_26QBoxPlotModelMapperPrivate9m_boxSets',
        self._valueOf(value),
    )

  @m_model.SET
  def _setM_model(self, value: QAbstractItemModel) -> None:
    """
    Writes Qt's data member 'QAbstractItemModel *
    QBoxPlotModelMapperPrivate::m_model'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QAbstractItemModel
    if not isinstance(value, (QAbstractItemModel, NoneType)):
      raise TypeException('m_model', value, QAbstractItemModel, NoneType)
    #  writes the data member QAbstractItemModel *
    #      QBoxPlotModelMapperPrivate::m_model
    self.uglySide.call(
        'ritual_set_26QBoxPlotModelMapperPrivate7m_model',
        self._addressOf(value),
    )

  @m_first.SET
  def _setM_first(self, value: int) -> None:
    """
    Writes Qt's data member 'int QBoxPlotModelMapperPrivate::m_first'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_first', value, int)
    #  writes the data member int QBoxPlotModelMapperPrivate::m_first
    self.uglySide.call(
        'ritual_set_26QBoxPlotModelMapperPrivate7m_first', value,
    )

  @m_count.SET
  def _setM_count(self, value: int) -> None:
    """
    Writes Qt's data member 'int QBoxPlotModelMapperPrivate::m_count'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_count', value, int)
    #  writes the data member int QBoxPlotModelMapperPrivate::m_count
    self.uglySide.call(
        'ritual_set_26QBoxPlotModelMapperPrivate7m_count', value,
    )

  @m_orientation.SET
  def _setM_orientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QBoxPlotModelMapperPrivate::m_orientation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('m_orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation
    #      QBoxPlotModelMapperPrivate::m_orientation
    self.uglySide.call(
        'ritual_set_26QBoxPlotModelMapperPrivate13m_orientation',
        value.value,
    )

  @m_firstBoxSetSection.SET
  def _setM_firstBoxSetSection(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QBoxPlotModelMapperPrivate::m_firstBoxSetSection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_firstBoxSetSection', value, int)
    #  writes the data member int
    #      QBoxPlotModelMapperPrivate::m_firstBoxSetSection
    self.uglySide.call(
        'ritual_set_26QBoxPlotModelMapperPrivate20m_firstBoxSetSection',
        value,
    )

  @m_lastBoxSetSection.SET
  def _setM_lastBoxSetSection(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QBoxPlotModelMapperPrivate::m_lastBoxSetSection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lastBoxSetSection', value, int)
    #  writes the data member int
    #      QBoxPlotModelMapperPrivate::m_lastBoxSetSection
    self.uglySide.call(
        'ritual_set_26QBoxPlotModelMapperPrivate19m_lastBoxSetSection',
        value,
    )

  @m_seriesSignalsBlock.SET
  def _setM_seriesSignalsBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QBoxPlotModelMapperPrivate::m_seriesSignalsBlock'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_seriesSignalsBlock', value, bool)
    #  writes the data member bool
    #      QBoxPlotModelMapperPrivate::m_seriesSignalsBlock
    self.uglySide.call(
        'ritual_set_26QBoxPlotModelMapperPrivate20m_seriesSignalsBlock',
        value,
    )

  @m_modelSignalsBlock.SET
  def _setM_modelSignalsBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QBoxPlotModelMapperPrivate::m_modelSignalsBlock'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_modelSignalsBlock', value, bool)
    #  writes the data member bool
    #      QBoxPlotModelMapperPrivate::m_modelSignalsBlock
    self.uglySide.call(
        'ritual_set_26QBoxPlotModelMapperPrivate19m_modelSignalsBlock',
        value,
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QBoxPlotModelMapper) -> None:
    """
    Writes Qt's data member 'QBoxPlotModelMapper *
    QBoxPlotModelMapperPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QBoxPlotModelMapper
    if not isinstance(value, (QBoxPlotModelMapper, NoneType)):
      raise TypeException('q_ptr', value, QBoxPlotModelMapper, NoneType)
    #  writes the data member QBoxPlotModelMapper *
    #      QBoxPlotModelMapperPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_26QBoxPlotModelMapperPrivate5q_ptr',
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

  @overload(QBoxPlotModelMapper)
  @overload(NoneType)
  def __init__(self, q: Optional[QBoxPlotModelMapper]) -> None:
    """
    Notes what was given, for Qt's
    'QBoxPlotModelMapperPrivate::QBoxPlotModelMapperPrivate(
    QBoxPlotModelMapper *q)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html

    Parameters
    ----------

    q : Optional[QBoxPlotModelMapper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QBoxPlotModelMapperPrivate::QBoxPlotModelMapperPrivate(
    #      QBoxPlotModelMapper *q)
    self._noteCreation(QBoxPlotModelMapperPrivate, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN26QBoxPlotModelMapperPrivateC1EP19QBoxPlotModelMapper',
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
    Calls Qt's 'void QBoxPlotModelMapperPrivate::modelUpdated(QModelIndex
    topLeft, QModelIndex bottomRight)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#modelUpdated

    Parameters
    ----------

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QBoxPlotModelMapperPrivate::modelUpdated(QModelIndex topLeft,
    #      QModelIndex bottomRight)
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate12modelUpdatedE11QModelIndexS'
        '0_',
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
    QBoxPlotModelMapperPrivate::modelHeaderDataUpdated(Qt::Orientation
    orientation, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void
    #      QBoxPlotModelMapperPrivate::modelHeaderDataUpdated(Qt::Orientation
    #      orientation, int first, int last)
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate22modelHeaderDataUpdatedEN2Qt'
        '11OrientationEii',
        orientation.value, first, last,
    )

  @overload(QModelIndex, int, int)
  def modelRowsAdded(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QBoxPlotModelMapperPrivate::modelRowsAdded(QModelIndex
    parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#modelRowsAdded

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
    #  void QBoxPlotModelMapperPrivate::modelRowsAdded(QModelIndex parent,
    #      int start, int end)
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate14modelRowsAddedE11QModelInde'
        'xii',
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
    Calls Qt's 'void QBoxPlotModelMapperPrivate::modelRowsRemoved(QModelIndex
    parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#modelRowsRemoved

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
    #  void QBoxPlotModelMapperPrivate::modelRowsRemoved(QModelIndex parent,
    #      int start, int end)
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate16modelRowsRemovedE11QModelIn'
        'dexii',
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
    Calls Qt's 'void
    QBoxPlotModelMapperPrivate::modelColumnsAdded(QModelIndex parent, int
    start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#modelColumnsAdded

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
    #  void QBoxPlotModelMapperPrivate::modelColumnsAdded(QModelIndex parent,
    #      int start, int end)
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate17modelColumnsAddedE11QModelI'
        'ndexii',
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
    QBoxPlotModelMapperPrivate::modelColumnsRemoved(QModelIndex parent, int
    start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html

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
    #  void QBoxPlotModelMapperPrivate::modelColumnsRemoved(QModelIndex
    #      parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate19modelColumnsRemovedE11QMode'
        'lIndexii',
        self._valueOf(parent), start, end,
    )

  def handleModelDestroyed(self) -> None:
    """
    Calls Qt's 'void QBoxPlotModelMapperPrivate::handleModelDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html
    """
    #  void QBoxPlotModelMapperPrivate::handleModelDestroyed()
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate20handleModelDestroyedEv',
    )

  @overload(QList[QBoxSet])
  def boxSetsAdded(self, sets: QList[QBoxSet]) -> None:
    """
    Calls Qt's 'void QBoxPlotModelMapperPrivate::boxSetsAdded(const
    QList<QBoxSet *> &sets)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#boxSetsAdded

    Parameters
    ----------

    sets : QList[QBoxSet]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QBoxPlotModelMapperPrivate::boxSetsAdded(const QList<QBoxSet *>
    #      &sets)
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate12boxSetsAddedERK5QListIP7QBo'
        'xSetE',
        self._valueOf(sets),
    )

  @overload(QList[QBoxSet])
  def boxSetsRemoved(self, sets: QList[QBoxSet]) -> None:
    """
    Calls Qt's 'void QBoxPlotModelMapperPrivate::boxSetsRemoved(const
    QList<QBoxSet *> &sets)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#boxSetsRemoved

    Parameters
    ----------

    sets : QList[QBoxSet]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QBoxPlotModelMapperPrivate::boxSetsRemoved(const QList<QBoxSet *>
    #      &sets)
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate14boxSetsRemovedERK5QListIP7Q'
        'BoxSetE',
        self._valueOf(sets),
    )

  @overload(int)
  def boxValueChanged(self, index: int) -> None:
    """
    Calls Qt's 'void QBoxPlotModelMapperPrivate::boxValueChanged(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#boxValueChanged

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QBoxPlotModelMapperPrivate::boxValueChanged(int index)
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate15boxValueChangedEi', index,
    )

  def handleSeriesDestroyed(self) -> None:
    """
    Calls Qt's 'void QBoxPlotModelMapperPrivate::handleSeriesDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html
    """
    #  void QBoxPlotModelMapperPrivate::handleSeriesDestroyed()
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate21handleSeriesDestroyedEv',
    )

  def initializeBoxFromModel(self) -> None:
    """
    Calls Qt's 'void QBoxPlotModelMapperPrivate::initializeBoxFromModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html
    """
    #  void QBoxPlotModelMapperPrivate::initializeBoxFromModel()
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate22initializeBoxFromModelEv',
    )

  @overload(QModelIndex)
  def boxSet(self, index: QModelIndex) -> Optional[QBoxSet]:
    """
    Calls Qt's 'QBoxSet *QBoxPlotModelMapperPrivate::boxSet(QModelIndex
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#boxSet

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Optional[QBoxSet]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBoxSet *QBoxPlotModelMapperPrivate::boxSet(QModelIndex index)
    address = self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate6boxSetE11QModelIndex',
        self._valueOf(index),
    )
    from . import QBoxSet
    return QBoxSet._cuteAt(address)

  @overload(int, int)
  def boxModelIndex(self, boxSection: int, posInBox: int) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QBoxPlotModelMapperPrivate::boxModelIndex(int
    boxSection, int posInBox)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#boxModelIndex

    Parameters
    ----------

    boxSection : int
      Passed on as it is.

    posInBox : int
      Passed on as it is.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QBoxPlotModelMapperPrivate::boxModelIndex(int boxSection,
    #      int posInBox)
    address = self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate13boxModelIndexEii',
        boxSection, posInBox,
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int, int)
  def insertData(self, start: int, end: int) -> None:
    """
    Calls Qt's 'void QBoxPlotModelMapperPrivate::insertData(int start, int
    end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#insertData

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QBoxPlotModelMapperPrivate::insertData(int start, int end)
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate10insertDataEii', start, end,
    )

  @overload(int, int)
  def removeData(self, start: int, end: int) -> None:
    """
    Calls Qt's 'void QBoxPlotModelMapperPrivate::removeData(int start, int
    end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#removeData

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QBoxPlotModelMapperPrivate::removeData(int start, int end)
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate10removeDataEii', start, end,
    )

  @overload()
  @overload(bool)
  def blockModelSignals(self, block: bool = True) -> None:
    """
    Calls Qt's 'void QBoxPlotModelMapperPrivate::blockModelSignals(bool
    block)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#blockModelSignals

    Parameters
    ----------

    block : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QBoxPlotModelMapperPrivate::blockModelSignals(bool block)
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate17blockModelSignalsEb', block,
    )

  @overload()
  @overload(bool)
  def blockSeriesSignals(self, block: bool = True) -> None:
    """
    Calls Qt's 'void QBoxPlotModelMapperPrivate::blockSeriesSignals(bool
    block)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#blockSeriesSignals

    Parameters
    ----------

    block : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QBoxPlotModelMapperPrivate::blockSeriesSignals(bool block)
    self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate18blockSeriesSignalsEb', block,
    )

  def q_func(self) -> Optional[QBoxPlotModelMapper]:
    """
    Calls Qt's 'QBoxPlotModelMapper *QBoxPlotModelMapperPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxplotmodelmapperprivate.html#q_func

    Returns
    -------

    Optional[QBoxPlotModelMapper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBoxPlotModelMapper *QBoxPlotModelMapperPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QBoxPlotModelMapperPrivate6q_funcEv',
    )
    from . import QBoxPlotModelMapper
    return QBoxPlotModelMapper._cuteAt(address)
