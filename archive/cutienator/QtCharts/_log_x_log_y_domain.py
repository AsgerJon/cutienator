"""
LogXLogYDomain binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/logxlogydomain_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means LogXLogYDomain to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import AbstractDomain

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QMetaObject, QPointF, QRectF
  from . import QAbstractAxis
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractAxis = WAIT['QtCharts:QAbstractAxis']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class LogXLogYDomain(AbstractDomain):
  """
  The cute side of Qt's LogXLogYDomain: a plain Python object standing in
  front of one C++ LogXLogYDomain.

  It is built on the cute 'AbstractDomain', as Qt's LogXLogYDomain is built
  on Qt's AbstractDomain, and has everything that class has.

  What exists
  -----------

  Every function of Qt's LogXLogYDomain that has a ritual and that Python can
  call so far, 14 names in all: 'metaObject', 'tr', 'type', 'setRange',
  'zoomIn', 'zoomOut', 'move', 'calculateGeometryPoint',
  'calculateDomainPoint', 'calculateGeometryPoints', 'attachAxis',
  'detachAxis', 'handleVerticalAxisBaseChanged',
  'handleHorizontalAxisBaseChanged'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's LogXLogYDomain that Python can
  read are attributes, 6 in all: 'm_logLeftX', 'm_logRightX', 'm_logBaseX',
  'm_logLeftY', 'm_logRightY', 'm_logBaseY'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *LogXLogYDomain::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int LogXLogYDomain::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'LogXLogYDomain::~LogXLogYDomain()': the destructor: Python never
    removes a C++ LogXLogYDomain.

  What has no ritual
  ------------------

  5 of the 23 functions Qt declares: 2 not a gap; 1 leans on
  'operator==(LogXLogYDomain const&, LogXLogYDomain const&)', which Qt's
  source does not mark for use from outside Qt and has no code for that could
  be taken; 1 leans on 'operator!=(LogXLogYDomain const&, LogXLogYDomain
  const&)', which Qt's source does not mark for use from outside Qt and has
  no code for that could be taken; 1 leans on 'operator<<(QDebug,
  LogXLogYDomain const&)', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ LogXLogYDomain is created at the first use, not by
    'LogXLogYDomain(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ LogXLogYDomain.
  - Qt tells when it has removed the C++ LogXLogYDomain. Every call on the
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
    Calls Qt's 'QString LogXLogYDomain::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/logxlogydomain.html#tr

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
    #  QString LogXLogYDomain::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN14LogXLogYDomain2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'LogXLogYDomain'

  #  A C++ LogXLogYDomain Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_LogXLogYDomain'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's LogXLogYDomain, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_logLeftX = Field()
  m_logRightX = Field()
  m_logBaseX = Field()
  m_logLeftY = Field()
  m_logRightY = Field()
  m_logBaseY = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_logLeftX.GET
  def _getM_logLeftX(self) -> float:
    """
    Reads Qt's data member 'qreal LogXLogYDomain::m_logLeftX'.
    """
    #  reads the data member qreal LogXLogYDomain::m_logLeftX
    return self.uglySide.call('ritual_get_14LogXLogYDomain10m_logLeftX')

  @m_logRightX.GET
  def _getM_logRightX(self) -> float:
    """
    Reads Qt's data member 'qreal LogXLogYDomain::m_logRightX'.
    """
    #  reads the data member qreal LogXLogYDomain::m_logRightX
    return self.uglySide.call('ritual_get_14LogXLogYDomain11m_logRightX')

  @m_logBaseX.GET
  def _getM_logBaseX(self) -> float:
    """
    Reads Qt's data member 'qreal LogXLogYDomain::m_logBaseX'.
    """
    #  reads the data member qreal LogXLogYDomain::m_logBaseX
    return self.uglySide.call('ritual_get_14LogXLogYDomain10m_logBaseX')

  @m_logLeftY.GET
  def _getM_logLeftY(self) -> float:
    """
    Reads Qt's data member 'qreal LogXLogYDomain::m_logLeftY'.
    """
    #  reads the data member qreal LogXLogYDomain::m_logLeftY
    return self.uglySide.call('ritual_get_14LogXLogYDomain10m_logLeftY')

  @m_logRightY.GET
  def _getM_logRightY(self) -> float:
    """
    Reads Qt's data member 'qreal LogXLogYDomain::m_logRightY'.
    """
    #  reads the data member qreal LogXLogYDomain::m_logRightY
    return self.uglySide.call('ritual_get_14LogXLogYDomain11m_logRightY')

  @m_logBaseY.GET
  def _getM_logBaseY(self) -> float:
    """
    Reads Qt's data member 'qreal LogXLogYDomain::m_logBaseY'.
    """
    #  reads the data member qreal LogXLogYDomain::m_logBaseY
    return self.uglySide.call('ritual_get_14LogXLogYDomain10m_logBaseY')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *LogXLogYDomain::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/logxlogydomain.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *LogXLogYDomain::metaObject() const
    address = self.uglySide.call('ritual_ZNK14LogXLogYDomain10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QPointF, bool)
  def calculateGeometryPoint(
      self,
      point: QPointF,
      ok: bool,
  ) -> Tuple[QPointF, bool]:
    """
    Calls Qt's 'QPointF LogXLogYDomain::calculateGeometryPoint(const QPointF
    &point, bool &ok) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/logxlogydomain.html#calculateGeometryPoint

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    ok : bool
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[QPointF, bool]
      A new cute QPointF around the copy Qt gave back. Python owns it. Then
      what Qt left in 'ok'.
    """
    #  QPointF LogXLogYDomain::calculateGeometryPoint(const QPointF &point,
    #      bool &ok) const
    ok = ctypes.c_bool(ok)
    ritual = (
        'ritual_ZNK14LogXLogYDomain22calculateGeometryPointERK7QPointFRb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK14LogXLogYDomain22calculateGeometryPointERK7QPoint'
          'FRb')
    address = self.uglySide.call(
        ritual, self._valueOf(point, 'QPointF'), ctypes.addressof(ok),
    )
    from ..QtCore import QPointF
    given = QPointF._cuteOwning(address)
    return given, ok.value

  @overload(QPointF)
  def calculateDomainPoint(self, point: QPointF) -> QPointF:
    """
    Calls Qt's 'QPointF LogXLogYDomain::calculateDomainPoint(const QPointF
    &point) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/logxlogydomain.html#calculateDomainPoint

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF LogXLogYDomain::calculateDomainPoint(const QPointF &point)
    #      const
    ritual = 'ritual_ZNK14LogXLogYDomain20calculateDomainPointERK7QPointF'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK14LogXLogYDomain20calculateDomainPointERK7QPointF')
    address = self.uglySide.call(ritual, self._valueOf(point, 'QPointF'))
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(QList[QPointF])
  def calculateGeometryPoints(self, list: QList[QPointF]) -> QList[QPointF]:
    """
    Calls Qt's 'QList<QPointF> LogXLogYDomain::calculateGeometryPoints(const
    QList<QPointF> &list) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/logxlogydomain.html#calculateGeometryPoints

    Parameters
    ----------

    list : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[QPointF]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPointF> LogXLogYDomain::calculateGeometryPoints(const
    #      QList<QPointF> &list) const
    ritual = (
        'ritual_ZNK14LogXLogYDomain23calculateGeometryPointsERK5QListI7QPoi'
        'ntFE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK14LogXLogYDomain23calculateGeometryPointsERK5QList'
          'I7QPointFE')
    address = self.uglySide.call(ritual, self._valueOf(list))
    from ..QtCore import QPointF
    return QList[QPointF]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_logLeftX.SET
  def _setM_logLeftX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LogXLogYDomain::m_logLeftX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logLeftX', value, int, float)
    #  writes the data member qreal LogXLogYDomain::m_logLeftX
    self.uglySide.call('ritual_set_14LogXLogYDomain10m_logLeftX', value)

  @m_logRightX.SET
  def _setM_logRightX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LogXLogYDomain::m_logRightX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logRightX', value, int, float)
    #  writes the data member qreal LogXLogYDomain::m_logRightX
    self.uglySide.call('ritual_set_14LogXLogYDomain11m_logRightX', value)

  @m_logBaseX.SET
  def _setM_logBaseX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LogXLogYDomain::m_logBaseX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logBaseX', value, int, float)
    #  writes the data member qreal LogXLogYDomain::m_logBaseX
    self.uglySide.call('ritual_set_14LogXLogYDomain10m_logBaseX', value)

  @m_logLeftY.SET
  def _setM_logLeftY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LogXLogYDomain::m_logLeftY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logLeftY', value, int, float)
    #  writes the data member qreal LogXLogYDomain::m_logLeftY
    self.uglySide.call('ritual_set_14LogXLogYDomain10m_logLeftY', value)

  @m_logRightY.SET
  def _setM_logRightY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LogXLogYDomain::m_logRightY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logRightY', value, int, float)
    #  writes the data member qreal LogXLogYDomain::m_logRightY
    self.uglySide.call('ritual_set_14LogXLogYDomain11m_logRightY', value)

  @m_logBaseY.SET
  def _setM_logBaseY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LogXLogYDomain::m_logBaseY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logBaseY', value, int, float)
    #  writes the data member qreal LogXLogYDomain::m_logBaseY
    self.uglySide.call('ritual_set_14LogXLogYDomain10m_logBaseY', value)

  @overload(float, float, float, float)
  def setRange(
      self,
      minX: float,
      maxX: float,
      minY: float,
      maxY: float,
  ) -> None:
    """
    Calls Qt's 'void LogXLogYDomain::setRange(qreal minX, qreal maxX, qreal
    minY, qreal maxY)'.

    Qt's own words: https://doc.qt.io/qt-6/logxlogydomain.html#setRange

    Parameters
    ----------

    minX : float
      Passed on as it is.

    maxX : float
      Passed on as it is.

    minY : float
      Passed on as it is.

    maxY : float
      Passed on as it is.
    """
    #  void LogXLogYDomain::setRange(qreal minX, qreal maxX, qreal minY,
    #      qreal maxY)
    ritual = 'ritual_ZN14LogXLogYDomain8setRangeEdddd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14LogXLogYDomain8setRangeEdddd'
    self.uglySide.call(ritual, minX, maxX, minY, maxY)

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
  def __init__(self, object: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'LogXLogYDomain::LogXLogYDomain(QObject
    *object)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/logxlogydomain.html#LogXLogYDomain

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  LogXLogYDomain::LogXLogYDomain(QObject *object)
    self._noteCreation(LogXLogYDomain, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN14LogXLogYDomainC1EP7QObject',
        self._addressOf(object, 'QObject'),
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

  def type(self) -> AbstractDomain.DomainType:
    """
    Calls Qt's 'DomainType LogXLogYDomain::type()'.

    Qt's own words: https://doc.qt.io/qt-6/logxlogydomain.html#type

    Returns
    -------

    AbstractDomain.DomainType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'AbstractDomain.DomainType(number)' gives.
    """
    #  DomainType LogXLogYDomain::type()
    ritual = 'ritual_ZN14LogXLogYDomain4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14LogXLogYDomain4typeEv'
    return AbstractDomain.DomainType(self.uglySide.call(ritual))

  @overload(QRectF)
  def zoomIn(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void LogXLogYDomain::zoomIn(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/logxlogydomain.html#zoomIn

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void LogXLogYDomain::zoomIn(const QRectF &rect)
    ritual = 'ritual_ZN14LogXLogYDomain6zoomInERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14LogXLogYDomain6zoomInERK6QRectF'
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QRectF)
  def zoomOut(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void LogXLogYDomain::zoomOut(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/logxlogydomain.html#zoomOut

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void LogXLogYDomain::zoomOut(const QRectF &rect)
    ritual = 'ritual_ZN14LogXLogYDomain7zoomOutERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14LogXLogYDomain7zoomOutERK6QRectF'
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(float, float)
  def move(self, dx: float, dy: float) -> None:
    """
    Calls Qt's 'void LogXLogYDomain::move(qreal dx, qreal dy)'.

    Qt's own words: https://doc.qt.io/qt-6/logxlogydomain.html#move

    Parameters
    ----------

    dx : float
      Passed on as it is.

    dy : float
      Passed on as it is.
    """
    #  void LogXLogYDomain::move(qreal dx, qreal dy)
    ritual = 'ritual_ZN14LogXLogYDomain4moveEdd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14LogXLogYDomain4moveEdd'
    self.uglySide.call(ritual, dx, dy)

  @overload(QAbstractAxis)
  @overload(NoneType)
  def attachAxis(self, axis: Optional[QAbstractAxis]) -> bool:
    """
    Calls Qt's 'bool LogXLogYDomain::attachAxis(QAbstractAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/logxlogydomain.html#attachAxis

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool LogXLogYDomain::attachAxis(QAbstractAxis *axis)
    ritual = 'ritual_ZN14LogXLogYDomain10attachAxisEP13QAbstractAxis'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14LogXLogYDomain10attachAxisEP13QAbstractAxis'
    return self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstractAxis)
  @overload(NoneType)
  def detachAxis(self, axis: Optional[QAbstractAxis]) -> bool:
    """
    Calls Qt's 'bool LogXLogYDomain::detachAxis(QAbstractAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/logxlogydomain.html#detachAxis

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool LogXLogYDomain::detachAxis(QAbstractAxis *axis)
    ritual = 'ritual_ZN14LogXLogYDomain10detachAxisEP13QAbstractAxis'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14LogXLogYDomain10detachAxisEP13QAbstractAxis'
    return self.uglySide.call(ritual, self._addressOf(axis))

  @overload(float)
  def handleVerticalAxisBaseChanged(self, baseY: float) -> None:
    """
    Calls Qt's 'void LogXLogYDomain::handleVerticalAxisBaseChanged(qreal
    baseY)'.

    Qt's own words:
    https://doc.qt.io/qt-6/logxlogydomain.html#handleVerticalAxisBaseChanged

    Parameters
    ----------

    baseY : float
      Passed on as it is.
    """
    #  void LogXLogYDomain::handleVerticalAxisBaseChanged(qreal baseY)
    self.uglySide.call(
        'ritual_ZN14LogXLogYDomain29handleVerticalAxisBaseChangedEd', baseY,
    )

  @overload(float)
  def handleHorizontalAxisBaseChanged(self, baseX: float) -> None:
    """
    Calls Qt's 'void LogXLogYDomain::handleHorizontalAxisBaseChanged(qreal
    baseX)'.

    Qt's own words:
    https://doc.qt.io/qt-6/logxlogydomain.html

    Parameters
    ----------

    baseX : float
      Passed on as it is.
    """
    #  void LogXLogYDomain::handleHorizontalAxisBaseChanged(qreal baseX)
    self.uglySide.call(
        'ritual_ZN14LogXLogYDomain31handleHorizontalAxisBaseChangedEd',
        baseX,
    )
