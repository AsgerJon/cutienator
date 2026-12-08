"""
QCandlestickSetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qcandlestickset_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QCandlestickSetPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QCandlestickSet
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCandlestickSet = WAIT['QCandlestickSet']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCandlestickSetPrivate(QObject):
  """
  The cute side of Qt's QCandlestickSetPrivate: a plain Python object
  standing in front of one C++ QCandlestickSetPrivate.

  It is built on the cute 'QObject', as Qt's QCandlestickSetPrivate is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCandlestickSetPrivate that has a ritual and that
  Python can call so far, 6 names in all: 'metaObject', 'tr', 'setTimestamp',
  'updatedLayout', 'updatedCandlestick', 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QCandlestickSetPrivate that Python can read are attributes, 9 in all:
  'q_ptr', 'm_timestamp', 'm_open', 'm_high', 'm_low', 'm_close', 'm_brush',
  'm_pen', 'm_series'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QCandlestickSetPrivate::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QCandlestickSetPrivate::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QCandlestickSetPrivate::~QCandlestickSetPrivate()': the destructor:
    Python never removes a C++ QCandlestickSetPrivate.
  - Qt's 'const QCandlestickSet *QCandlestickSetPrivate::q_func() const':
    takes in Python what 'QCandlestickSet *QCandlestickSetPrivate::q_func()'
    takes.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QCandlestickSetPrivate is created at the first use, not by
    'QCandlestickSetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCandlestickSetPrivate.
  - Qt tells when it has removed the C++ QCandlestickSetPrivate. Every call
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
    Calls Qt's 'QString QCandlestickSetPrivate::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qcandlesticksetprivate.html#tr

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
    #  QString QCandlestickSetPrivate::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN22QCandlestickSetPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCandlestickSetPrivate'
  #  The signals Qt declares in QCandlestickSetPrivate, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('updatedLayout', 'updatedCandlestick')

  #  A C++ QCandlestickSetPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCandlestickSetPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCandlestickSetPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_timestamp = Field()
  m_open = Field()
  m_high = Field()
  m_low = Field()
  m_close = Field()
  m_brush = Field()
  m_pen = Field()
  m_series = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QCandlestickSet]:
    """
    Reads Qt's data member 'QCandlestickSet * QCandlestickSetPrivate::q_ptr'.
    """
    #  reads the data member QCandlestickSet * QCandlestickSetPrivate::q_ptr
    address = self.uglySide.call('ritual_get_22QCandlestickSetPrivate5q_ptr')
    from . import QCandlestickSet
    return QCandlestickSet._cuteAt(address)

  @m_timestamp.GET
  def _getM_timestamp(self) -> float:
    """
    Reads Qt's data member 'qreal QCandlestickSetPrivate::m_timestamp'.
    """
    #  reads the data member qreal QCandlestickSetPrivate::m_timestamp
    return self.uglySide.call(
        'ritual_get_22QCandlestickSetPrivate11m_timestamp',
    )

  @m_open.GET
  def _getM_open(self) -> float:
    """
    Reads Qt's data member 'qreal QCandlestickSetPrivate::m_open'.
    """
    #  reads the data member qreal QCandlestickSetPrivate::m_open
    return self.uglySide.call('ritual_get_22QCandlestickSetPrivate6m_open')

  @m_high.GET
  def _getM_high(self) -> float:
    """
    Reads Qt's data member 'qreal QCandlestickSetPrivate::m_high'.
    """
    #  reads the data member qreal QCandlestickSetPrivate::m_high
    return self.uglySide.call('ritual_get_22QCandlestickSetPrivate6m_high')

  @m_low.GET
  def _getM_low(self) -> float:
    """
    Reads Qt's data member 'qreal QCandlestickSetPrivate::m_low'.
    """
    #  reads the data member qreal QCandlestickSetPrivate::m_low
    return self.uglySide.call('ritual_get_22QCandlestickSetPrivate5m_low')

  @m_close.GET
  def _getM_close(self) -> float:
    """
    Reads Qt's data member 'qreal QCandlestickSetPrivate::m_close'.
    """
    #  reads the data member qreal QCandlestickSetPrivate::m_close
    return self.uglySide.call('ritual_get_22QCandlestickSetPrivate7m_close')

  @m_brush.GET
  def _getM_brush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QCandlestickSetPrivate::m_brush' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCandlestickSetPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QBrush QCandlestickSetPrivate::m_brush
    address = self.uglySide.call(
        'ritual_get_22QCandlestickSetPrivate7m_brush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_pen.GET
  def _getM_pen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QCandlestickSetPrivate::m_pen' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCandlestickSetPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QPen QCandlestickSetPrivate::m_pen
    address = self.uglySide.call('ritual_get_22QCandlestickSetPrivate5m_pen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_series.GET
  def _getM_series(self) -> Optional[QCandlestickSeriesPrivate]:
    """
    Reads Qt's data member 'QCandlestickSeriesPrivate *
    QCandlestickSetPrivate::m_series'.
    """
    #  reads the data member QCandlestickSeriesPrivate *
    #      QCandlestickSetPrivate::m_series
    address = self.uglySide.call(
        'ritual_get_22QCandlestickSetPrivate8m_series',
    )
    from . import QCandlestickSeriesPrivate
    return QCandlestickSeriesPrivate._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QCandlestickSetPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlesticksetprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QCandlestickSetPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QCandlestickSetPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QCandlestickSet) -> None:
    """
    Writes Qt's data member 'QCandlestickSet *
    QCandlestickSetPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCandlestickSet
    if not isinstance(value, (QCandlestickSet, NoneType)):
      raise TypeException('q_ptr', value, QCandlestickSet, NoneType)
    #  writes the data member QCandlestickSet * QCandlestickSetPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_22QCandlestickSetPrivate5q_ptr', self._addressOf(value),
    )

  @m_timestamp.SET
  def _setM_timestamp(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCandlestickSetPrivate::m_timestamp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_timestamp', value, int, float)
    #  writes the data member qreal QCandlestickSetPrivate::m_timestamp
    self.uglySide.call(
        'ritual_set_22QCandlestickSetPrivate11m_timestamp', value,
    )

  @m_open.SET
  def _setM_open(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCandlestickSetPrivate::m_open'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_open', value, int, float)
    #  writes the data member qreal QCandlestickSetPrivate::m_open
    self.uglySide.call('ritual_set_22QCandlestickSetPrivate6m_open', value)

  @m_high.SET
  def _setM_high(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCandlestickSetPrivate::m_high'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_high', value, int, float)
    #  writes the data member qreal QCandlestickSetPrivate::m_high
    self.uglySide.call('ritual_set_22QCandlestickSetPrivate6m_high', value)

  @m_low.SET
  def _setM_low(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCandlestickSetPrivate::m_low'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_low', value, int, float)
    #  writes the data member qreal QCandlestickSetPrivate::m_low
    self.uglySide.call('ritual_set_22QCandlestickSetPrivate5m_low', value)

  @m_close.SET
  def _setM_close(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCandlestickSetPrivate::m_close'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_close', value, int, float)
    #  writes the data member qreal QCandlestickSetPrivate::m_close
    self.uglySide.call('ritual_set_22QCandlestickSetPrivate7m_close', value)

  @m_brush.SET
  def _setM_brush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QCandlestickSetPrivate::m_brush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_brush', value, QBrush)
    #  writes the data member QBrush QCandlestickSetPrivate::m_brush
    self.uglySide.call(
        'ritual_set_22QCandlestickSetPrivate7m_brush', self._valueOf(value),
    )

  @m_pen.SET
  def _setM_pen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QCandlestickSetPrivate::m_pen'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_pen', value, QPen)
    #  writes the data member QPen QCandlestickSetPrivate::m_pen
    self.uglySide.call(
        'ritual_set_22QCandlestickSetPrivate5m_pen', self._valueOf(value),
    )

  @m_series.SET
  def _setM_series(self, value: QCandlestickSeriesPrivate) -> None:
    """
    Writes Qt's data member 'QCandlestickSeriesPrivate *
    QCandlestickSetPrivate::m_series'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCandlestickSeriesPrivate
    if not isinstance(value, (QCandlestickSeriesPrivate, NoneType)):
      raise TypeException(
          'm_series', value, QCandlestickSeriesPrivate, NoneType)
    #  writes the data member QCandlestickSeriesPrivate *
    #      QCandlestickSetPrivate::m_series
    self.uglySide.call(
        'ritual_set_22QCandlestickSetPrivate8m_series',
        self._addressOf(value),
    )

  @overload(float)
  def setTimestamp(self, timestamp: float) -> bool:
    """
    Calls Qt's 'bool QCandlestickSetPrivate::setTimestamp(qreal timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlesticksetprivate.html#setTimestamp

    Parameters
    ----------

    timestamp : float
      Passed on as it is.
    """
    #  bool QCandlestickSetPrivate::setTimestamp(qreal timestamp)
    return self.uglySide.call(
        'ritual_ZN22QCandlestickSetPrivate12setTimestampEd', timestamp,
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

  @overload(float, QCandlestickSet)
  @overload(float, NoneType)
  def __init__(
      self,
      timestamp: float,
      parent: Optional[QCandlestickSet],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QCandlestickSetPrivate::QCandlestickSetPrivate(qreal timestamp,
    QCandlestickSet *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlesticksetprivate.html#QCandlestickSetPrivate

    Parameters
    ----------

    timestamp : float
      Passed on as it is.

    parent : Optional[QCandlestickSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QCandlestickSetPrivate::QCandlestickSetPrivate(qreal timestamp,
    #      QCandlestickSet *parent)
    self._noteCreation(QCandlestickSetPrivate, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN22QCandlestickSetPrivateC1EdP15QCandlestickSet',
        timestamp, self._addressOf(parent),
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

  def updatedLayout(self) -> None:
    """
    Calls Qt's 'void QCandlestickSetPrivate::updatedLayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlesticksetprivate.html#updatedLayout
    """
    #  void QCandlestickSetPrivate::updatedLayout()
    self.uglySide.call('ritual_ZN22QCandlestickSetPrivate13updatedLayoutEv')

  def updatedCandlestick(self) -> None:
    """
    Calls Qt's 'void QCandlestickSetPrivate::updatedCandlestick()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcandlesticksetprivate.html#updatedCandlestick
    """
    #  void QCandlestickSetPrivate::updatedCandlestick()
    self.uglySide.call(
        'ritual_ZN22QCandlestickSetPrivate18updatedCandlestickEv',
    )

  def q_func(self) -> Optional[QCandlestickSet]:
    """
    Calls Qt's 'QCandlestickSet *QCandlestickSetPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qcandlesticksetprivate.html#q_func

    Returns
    -------

    Optional[QCandlestickSet]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCandlestickSet *QCandlestickSetPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QCandlestickSetPrivate6q_funcEv',
    )
    from . import QCandlestickSet
    return QCandlestickSet._cuteAt(address)
