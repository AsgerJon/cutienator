"""
XLogYPolarDomain binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/xlogypolardomain_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means XLogYPolarDomain to be private: it declares the class in a header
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


class XLogYPolarDomain(PolarDomain):
  """
  The cute side of Qt's XLogYPolarDomain: a plain Python object standing in
  front of one C++ XLogYPolarDomain.

  It is built on the cute 'PolarDomain', as Qt's XLogYPolarDomain is built on
  Qt's PolarDomain, and has everything that class has.

  What exists
  -----------

  Every function of Qt's XLogYPolarDomain that has a ritual and that Python
  can call so far, 13 names in all: 'metaObject', 'tr', 'type', 'setRange',
  'zoomIn', 'zoomOut', 'move', 'calculateDomainPoint', 'attachAxis',
  'detachAxis', 'handleVerticalAxisBaseChanged', 'toAngularCoordinate',
  'toRadialCoordinate'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's XLogYPolarDomain that Python can read are
  attributes, 3 in all: 'm_logInnerY', 'm_logOuterY', 'm_logBaseY'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *XLogYPolarDomain::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int XLogYPolarDomain::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'XLogYPolarDomain::~XLogYPolarDomain()': the destructor: Python
    never removes a C++ XLogYPolarDomain.

  What has no ritual
  ------------------

  5 of the 22 functions Qt declares: 2 not a gap; 1 leans on
  'operator==(XLogYPolarDomain const&, XLogYPolarDomain const&)', which Qt's
  source does not mark for use from outside Qt and has no code for that could
  be taken; 1 leans on 'operator!=(XLogYPolarDomain const&, XLogYPolarDomain
  const&)', which Qt's source does not mark for use from outside Qt and has
  no code for that could be taken; 1 leans on 'operator<<(QDebug,
  XLogYPolarDomain const&)', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ XLogYPolarDomain is created at the first use, not by
    'XLogYPolarDomain(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ XLogYPolarDomain.
  - Qt tells when it has removed the C++ XLogYPolarDomain. Every call on the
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
    Calls Qt's 'QString XLogYPolarDomain::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/xlogypolardomain.html#tr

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
    #  QString XLogYPolarDomain::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN16XLogYPolarDomain2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'XLogYPolarDomain'

  #  A C++ XLogYPolarDomain Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_XLogYPolarDomain'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's XLogYPolarDomain, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_logInnerY = Field()
  m_logOuterY = Field()
  m_logBaseY = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_logInnerY.GET
  def _getM_logInnerY(self) -> float:
    """
    Reads Qt's data member 'qreal XLogYPolarDomain::m_logInnerY'.
    """
    #  reads the data member qreal XLogYPolarDomain::m_logInnerY
    return self.uglySide.call('ritual_get_16XLogYPolarDomain11m_logInnerY')

  @m_logOuterY.GET
  def _getM_logOuterY(self) -> float:
    """
    Reads Qt's data member 'qreal XLogYPolarDomain::m_logOuterY'.
    """
    #  reads the data member qreal XLogYPolarDomain::m_logOuterY
    return self.uglySide.call('ritual_get_16XLogYPolarDomain11m_logOuterY')

  @m_logBaseY.GET
  def _getM_logBaseY(self) -> float:
    """
    Reads Qt's data member 'qreal XLogYPolarDomain::m_logBaseY'.
    """
    #  reads the data member qreal XLogYPolarDomain::m_logBaseY
    return self.uglySide.call('ritual_get_16XLogYPolarDomain10m_logBaseY')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *XLogYPolarDomain::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/xlogypolardomain.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *XLogYPolarDomain::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16XLogYPolarDomain10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QPointF)
  def calculateDomainPoint(self, point: QPointF) -> QPointF:
    """
    Calls Qt's 'QPointF XLogYPolarDomain::calculateDomainPoint(const QPointF
    &point) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/xlogypolardomain.html#calculateDomainPoint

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
    #  QPointF XLogYPolarDomain::calculateDomainPoint(const QPointF &point)
    #      const
    ritual = 'ritual_ZNK16XLogYPolarDomain20calculateDomainPointERK7QPointF'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK16XLogYPolarDomain20calculateDomainPointERK7QPoint'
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
    Calls Qt's 'qreal XLogYPolarDomain::toAngularCoordinate(qreal value, bool
    &ok) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/xlogypolardomain.html#toAngularCoordinate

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
    #  qreal XLogYPolarDomain::toAngularCoordinate(qreal value, bool &ok)
    #      const
    ok = ctypes.c_bool(ok)
    ritual = 'ritual_ZNK16XLogYPolarDomain19toAngularCoordinateEdRb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16XLogYPolarDomain19toAngularCoordinateEdRb'
    given = self.uglySide.call(ritual, value, ctypes.addressof(ok))
    return given, ok.value

  @overload(float, bool)
  def toRadialCoordinate(self, value: float, ok: bool) -> Tuple[float, bool]:
    """
    Calls Qt's 'qreal XLogYPolarDomain::toRadialCoordinate(qreal value, bool
    &ok) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/xlogypolardomain.html#toRadialCoordinate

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
    #  qreal XLogYPolarDomain::toRadialCoordinate(qreal value, bool &ok)
    #      const
    ok = ctypes.c_bool(ok)
    ritual = 'ritual_ZNK16XLogYPolarDomain18toRadialCoordinateEdRb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16XLogYPolarDomain18toRadialCoordinateEdRb'
    given = self.uglySide.call(ritual, value, ctypes.addressof(ok))
    return given, ok.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_logInnerY.SET
  def _setM_logInnerY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal XLogYPolarDomain::m_logInnerY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logInnerY', value, int, float)
    #  writes the data member qreal XLogYPolarDomain::m_logInnerY
    self.uglySide.call('ritual_set_16XLogYPolarDomain11m_logInnerY', value)

  @m_logOuterY.SET
  def _setM_logOuterY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal XLogYPolarDomain::m_logOuterY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logOuterY', value, int, float)
    #  writes the data member qreal XLogYPolarDomain::m_logOuterY
    self.uglySide.call('ritual_set_16XLogYPolarDomain11m_logOuterY', value)

  @m_logBaseY.SET
  def _setM_logBaseY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal XLogYPolarDomain::m_logBaseY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logBaseY', value, int, float)
    #  writes the data member qreal XLogYPolarDomain::m_logBaseY
    self.uglySide.call('ritual_set_16XLogYPolarDomain10m_logBaseY', value)

  @overload(float, float, float, float)
  def setRange(
      self,
      minX: float,
      maxX: float,
      minY: float,
      maxY: float,
  ) -> None:
    """
    Calls Qt's 'void XLogYPolarDomain::setRange(qreal minX, qreal maxX, qreal
    minY, qreal maxY)'.

    Qt's own words: https://doc.qt.io/qt-6/xlogypolardomain.html#setRange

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
    #  void XLogYPolarDomain::setRange(qreal minX, qreal maxX, qreal minY,
    #      qreal maxY)
    ritual = 'ritual_ZN16XLogYPolarDomain8setRangeEdddd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16XLogYPolarDomain8setRangeEdddd'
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
    'XLogYPolarDomain::XLogYPolarDomain(QObject *object)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/xlogypolardomain.html#XLogYPolarDomain

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  XLogYPolarDomain::XLogYPolarDomain(QObject *object)
    self._noteCreation(XLogYPolarDomain, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN16XLogYPolarDomainC1EP7QObject',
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
    Calls Qt's 'DomainType XLogYPolarDomain::type()'.

    Qt's own words: https://doc.qt.io/qt-6/xlogypolardomain.html#type

    Returns
    -------

    AbstractDomain.DomainType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'AbstractDomain.DomainType(number)' gives.
    """
    #  DomainType XLogYPolarDomain::type()
    ritual = 'ritual_ZN16XLogYPolarDomain4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16XLogYPolarDomain4typeEv'
    return AbstractDomain.DomainType(self.uglySide.call(ritual))

  @overload(QRectF)
  def zoomIn(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void XLogYPolarDomain::zoomIn(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/xlogypolardomain.html#zoomIn

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void XLogYPolarDomain::zoomIn(const QRectF &rect)
    ritual = 'ritual_ZN16XLogYPolarDomain6zoomInERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16XLogYPolarDomain6zoomInERK6QRectF'
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QRectF)
  def zoomOut(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void XLogYPolarDomain::zoomOut(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/xlogypolardomain.html#zoomOut

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void XLogYPolarDomain::zoomOut(const QRectF &rect)
    ritual = 'ritual_ZN16XLogYPolarDomain7zoomOutERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16XLogYPolarDomain7zoomOutERK6QRectF'
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(float, float)
  def move(self, dx: float, dy: float) -> None:
    """
    Calls Qt's 'void XLogYPolarDomain::move(qreal dx, qreal dy)'.

    Qt's own words: https://doc.qt.io/qt-6/xlogypolardomain.html#move

    Parameters
    ----------

    dx : float
      Passed on as it is.

    dy : float
      Passed on as it is.
    """
    #  void XLogYPolarDomain::move(qreal dx, qreal dy)
    ritual = 'ritual_ZN16XLogYPolarDomain4moveEdd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16XLogYPolarDomain4moveEdd'
    self.uglySide.call(ritual, dx, dy)

  @overload(QAbstractAxis)
  @overload(NoneType)
  def attachAxis(self, axis: Optional[QAbstractAxis]) -> bool:
    """
    Calls Qt's 'bool XLogYPolarDomain::attachAxis(QAbstractAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/xlogypolardomain.html#attachAxis

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool XLogYPolarDomain::attachAxis(QAbstractAxis *axis)
    ritual = 'ritual_ZN16XLogYPolarDomain10attachAxisEP13QAbstractAxis'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16XLogYPolarDomain10attachAxisEP13QAbstractAxis'
    return self.uglySide.call(ritual, self._addressOf(axis))

  @overload(QAbstractAxis)
  @overload(NoneType)
  def detachAxis(self, axis: Optional[QAbstractAxis]) -> bool:
    """
    Calls Qt's 'bool XLogYPolarDomain::detachAxis(QAbstractAxis *axis)'.

    Qt's own words: https://doc.qt.io/qt-6/xlogypolardomain.html#detachAxis

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool XLogYPolarDomain::detachAxis(QAbstractAxis *axis)
    ritual = 'ritual_ZN16XLogYPolarDomain10detachAxisEP13QAbstractAxis'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16XLogYPolarDomain10detachAxisEP13QAbstractAxis'
    return self.uglySide.call(ritual, self._addressOf(axis))

  @overload(float)
  def handleVerticalAxisBaseChanged(self, baseY: float) -> None:
    """
    Calls Qt's 'void XLogYPolarDomain::handleVerticalAxisBaseChanged(qreal
    baseY)'.

    Qt's own words:
    https://doc.qt.io/qt-6/xlogypolardomain.html

    Parameters
    ----------

    baseY : float
      Passed on as it is.
    """
    #  void XLogYPolarDomain::handleVerticalAxisBaseChanged(qreal baseY)
    self.uglySide.call(
        'ritual_ZN16XLogYPolarDomain29handleVerticalAxisBaseChangedEd',
        baseY,
    )
