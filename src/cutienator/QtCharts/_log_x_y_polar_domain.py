"""
LogXYPolarDomain binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/logxypolardomain_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means LogXYPolarDomain to be private: it declares the class in a header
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
from ..QtCore import QObject
from . import AbstractDomain, PolarDomain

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


class LogXYPolarDomain(PolarDomain):
  """
  The cute side of Qt's LogXYPolarDomain: a plain Python object standing in
  front of one C++ LogXYPolarDomain.

  It is built on the cute 'PolarDomain', as Qt's LogXYPolarDomain is built on
  Qt's PolarDomain, and has everything that class has.

  What exists
  -----------

  Every function of Qt's LogXYPolarDomain that has a ritual and that Python
  can call so far, 13 names in all: 'metaObject', 'tr', 'type', 'setRange',
  'zoomIn', 'zoomOut', 'move', 'calculateDomainPoint', 'attachAxis',
  'detachAxis', 'handleHorizontalAxisBaseChanged', 'toAngularCoordinate',
  'toRadialCoordinate'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's LogXYPolarDomain that Python can read are
  attributes, 3 in all: 'm_logLeftX', 'm_logRightX', 'm_logBaseX'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *LogXYPolarDomain::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int LogXYPolarDomain::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'LogXYPolarDomain::~LogXYPolarDomain()': the destructor: Python
    never removes a C++ LogXYPolarDomain.

  What has no ritual
  ------------------

  5 of the 22 functions Qt declares: 2 not a gap; 1 leans on
  'operator==(LogXYPolarDomain const&, LogXYPolarDomain const&)', which Qt's
  source does not mark for use from outside Qt and has no code for that could
  be taken; 1 leans on 'operator!=(LogXYPolarDomain const&, LogXYPolarDomain
  const&)', which Qt's source does not mark for use from outside Qt and has
  no code for that could be taken; 1 leans on 'operator<<(QDebug,
  LogXYPolarDomain const&)', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ LogXYPolarDomain is created at the first use, not by
    'LogXYPolarDomain(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ LogXYPolarDomain.
  - Qt tells when it has removed the C++ LogXYPolarDomain. Every call on the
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
    Calls Qt's 'QString LogXYPolarDomain::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/logxypolardomain.html#tr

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
    #  QString LogXYPolarDomain::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN16LogXYPolarDomain2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'LogXYPolarDomain'

  #  A C++ LogXYPolarDomain Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_LogXYPolarDomain'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's LogXYPolarDomain, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_logLeftX = Field()
  m_logRightX = Field()
  m_logBaseX = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_logLeftX.GET
  def _getM_logLeftX(self) -> float:
    """
    Reads Qt's data member 'qreal LogXYPolarDomain::m_logLeftX'.
    """
    #  reads the data member qreal LogXYPolarDomain::m_logLeftX
    return self.uglySide.call('ritual_get_16LogXYPolarDomain10m_logLeftX')

  @m_logRightX.GET
  def _getM_logRightX(self) -> float:
    """
    Reads Qt's data member 'qreal LogXYPolarDomain::m_logRightX'.
    """
    #  reads the data member qreal LogXYPolarDomain::m_logRightX
    return self.uglySide.call('ritual_get_16LogXYPolarDomain11m_logRightX')

  @m_logBaseX.GET
  def _getM_logBaseX(self) -> float:
    """
    Reads Qt's data member 'qreal LogXYPolarDomain::m_logBaseX'.
    """
    #  reads the data member qreal LogXYPolarDomain::m_logBaseX
    return self.uglySide.call('ritual_get_16LogXYPolarDomain10m_logBaseX')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *LogXYPolarDomain::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/logxypolardomain.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *LogXYPolarDomain::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16LogXYPolarDomain10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QPointF)
  def calculateDomainPoint(self, point: QPointF) -> QPointF:
    """
    Calls Qt's 'QPointF LogXYPolarDomain::calculateDomainPoint(const QPointF
    &point) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/logxypolardomain.html#calculateDomainPoint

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
    #  QPointF LogXYPolarDomain::calculateDomainPoint(const QPointF &point)
    #      const
    ritual = 'ritual_ZNK16LogXYPolarDomain20calculateDomainPointERK7QPointF'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16LogXYPolarDomain20calculateDomainPointERK7QPoint'
          'F')
    address = self.uglySide.call(ritual, self._valueOf(point, 'QPointF'))
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(float, bool)
  def toAngularCoordinate(
      self,
      value: float,
      ok: bool,
  ) -> Tuple[float, bool]:
    """
    Calls Qt's 'qreal LogXYPolarDomain::toAngularCoordinate(qreal value, bool
    &ok) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/logxypolardomain.html#toAngularCoordinate

    Parameters
    ----------

    value : float
      Passed on as it is.

    ok : bool
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  qreal LogXYPolarDomain::toAngularCoordinate(qreal value, bool &ok)
    #      const
    ok = ctypes.c_bool(ok)
    ritual = 'ritual_ZNK16LogXYPolarDomain19toAngularCoordinateEdRb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16LogXYPolarDomain19toAngularCoordinateEdRb'
    given = self.uglySide.call(ritual, value, ctypes.addressof(ok))
    return given, ok.value

  @overload(float, bool)
  def toRadialCoordinate(self, value: float, ok: bool) -> Tuple[float, bool]:
    """
    Calls Qt's 'qreal LogXYPolarDomain::toRadialCoordinate(qreal value, bool
    &ok) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/logxypolardomain.html#toRadialCoordinate

    Parameters
    ----------

    value : float
      Passed on as it is.

    ok : bool
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  qreal LogXYPolarDomain::toRadialCoordinate(qreal value, bool &ok)
    #      const
    ok = ctypes.c_bool(ok)
    ritual = 'ritual_ZNK16LogXYPolarDomain18toRadialCoordinateEdRb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16LogXYPolarDomain18toRadialCoordinateEdRb'
    given = self.uglySide.call(ritual, value, ctypes.addressof(ok))
    return given, ok.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_logLeftX.SET
  def _setM_logLeftX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LogXYPolarDomain::m_logLeftX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logLeftX', value, int, float)
    #  writes the data member qreal LogXYPolarDomain::m_logLeftX
    self.uglySide.call('ritual_set_16LogXYPolarDomain10m_logLeftX', value)

  @m_logRightX.SET
  def _setM_logRightX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LogXYPolarDomain::m_logRightX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logRightX', value, int, float)
    #  writes the data member qreal LogXYPolarDomain::m_logRightX
    self.uglySide.call('ritual_set_16LogXYPolarDomain11m_logRightX', value)

  @m_logBaseX.SET
  def _setM_logBaseX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal LogXYPolarDomain::m_logBaseX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logBaseX', value, int, float)
    #  writes the data member qreal LogXYPolarDomain::m_logBaseX
    self.uglySide.call('ritual_set_16LogXYPolarDomain10m_logBaseX', value)

  @overload(float, float, float, float)
  def setRange(
      self,
      minX: float,
      maxX: float,
      minY: float,
      maxY: float,
  ) -> None:
    """
    Calls Qt's 'void LogXYPolarDomain::setRange(qreal minX, qreal maxX, qreal
    minY, qreal maxY)'.

    Qt's own words: https://doc.qt.io/qt-6/logxypolardomain.html#setRange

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
    #  void LogXYPolarDomain::setRange(qreal minX, qreal maxX, qreal minY,
    #      qreal maxY)
    ritual = 'ritual_ZN16LogXYPolarDomain8setRangeEdddd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16LogXYPolarDomain8setRangeEdddd'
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
    Notes what was given, for Qt's
    'LogXYPolarDomain::LogXYPolarDomain(QObject *object)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/logxypolardomain.html#LogXYPolarDomain

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  LogXYPolarDomain::LogXYPolarDomain(QObject *object)
    self._noteCreation(LogXYPolarDomain, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN16LogXYPolarDomainC1EP7QObject',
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
    Calls Qt's 'DomainType LogXYPolarDomain::type()'.

    Qt's own words: https://doc.qt.io/qt-6/logxypolardomain.html#type

    Returns
    -------

    AbstractDomain.DomainType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'AbstractDomain.DomainType(number)' gives.
    """
    #  DomainType LogXYPolarDomain::type()
    ritual = 'ritual_ZN16LogXYPolarDomain4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16LogXYPolarDomain4typeEv'
    return AbstractDomain.DomainType(self.uglySide.call(ritual))

  @overload(QRectF)
  def zoomIn(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void LogXYPolarDomain::zoomIn(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/logxypolardomain.html#zoomIn

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void LogXYPolarDomain::zoomIn(const QRectF &rect)
    ritual = 'ritual_ZN16LogXYPolarDomain6zoomInERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16LogXYPolarDomain6zoomInERK6QRectF'
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QRectF)
  def zoomOut(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void LogXYPolarDomain::zoomOut(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/logxypolardomain.html#zoomOut

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void LogXYPolarDomain::zoomOut(const QRectF &rect)
    ritual = 'ritual_ZN16LogXYPolarDomain7zoomOutERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16LogXYPolarDomain7zoomOutERK6QRectF'
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(float, float)
  def move(self, dx: float, dy: float) -> None:
    """
    Calls Qt's 'void LogXYPolarDomain::move(qreal dx, qreal dy)'.

    Qt's own words: https://doc.qt.io/qt-6/logxypolardomain.html#move

    Parameters
    ----------

    dx : float
      Passed on as it is.

    dy : float
      Passed on as it is.
    """
    #  void LogXYPolarDomain::move(qreal dx, qreal dy)
    ritual = 'ritual_ZN16LogXYPolarDomain4moveEdd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16LogXYPolarDomain4moveEdd'
    self.uglySide.call(ritual, dx, dy)

  @overload(QAbstractAxis)
  @overload(NoneType)
  def attachAxis(self, axis: Optional[QAbstractAxis]) -> bool:
    """
    Calls Qt's 'bool LogXYPolarDomain::attachAxis(QAbstractAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/logxypolardomain.html#attachAxis

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool LogXYPolarDomain::attachAxis(QAbstractAxis *axis)
    ritual = 'ritual_ZN16LogXYPolarDomain10attachAxisEP13QAbstractAxis'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16LogXYPolarDomain10attachAxisEP13QAbstractAxis'
    return self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstractAxis)
  @overload(NoneType)
  def detachAxis(self, axis: Optional[QAbstractAxis]) -> bool:
    """
    Calls Qt's 'bool LogXYPolarDomain::detachAxis(QAbstractAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/logxypolardomain.html#detachAxis

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool LogXYPolarDomain::detachAxis(QAbstractAxis *axis)
    ritual = 'ritual_ZN16LogXYPolarDomain10detachAxisEP13QAbstractAxis'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16LogXYPolarDomain10detachAxisEP13QAbstractAxis'
    return self.uglySide.call(ritual, self._addressOf(axis))

  @overload(float)
  def handleHorizontalAxisBaseChanged(self, baseX: float) -> None:
    """
    Calls Qt's 'void LogXYPolarDomain::handleHorizontalAxisBaseChanged(qreal
    baseX)'.

    Qt's own words:
    https://doc.qt.io/qt-6/logxypolardomain.html

    Parameters
    ----------

    baseX : float
      Passed on as it is.
    """
    #  void LogXYPolarDomain::handleHorizontalAxisBaseChanged(qreal baseX)
    self.uglySide.call(
        'ritual_ZN16LogXYPolarDomain31handleHorizontalAxisBaseChangedEd',
        baseX,
    )
