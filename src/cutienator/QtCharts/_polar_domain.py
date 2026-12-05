"""
PolarDomain binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/polardomain_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means PolarDomain to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import AbstractDomain

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QMetaObject, QPointF, QSizeF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PolarDomain(AbstractDomain):
  """
  The cute side of Qt's PolarDomain: a plain Python object standing in front
  of one C++ PolarDomain.

  It is built on the cute 'AbstractDomain', as Qt's PolarDomain is built on
  Qt's AbstractDomain, and has everything that class has.

  What exists
  -----------

  Every function of Qt's PolarDomain that has a ritual and that Python can
  call so far, 8 names in all: 'metaObject', 'tr', 'setSize',
  'calculateGeometryPoint', 'calculateGeometryPoints', 'toAngularCoordinate',
  'toRadialCoordinate', 'polarCoordinateToPoint'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's PolarDomain that Python
  can read are attributes, 2 in all: 'm_center', 'm_radius'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *PolarDomain::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int PolarDomain::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'PolarDomain::~PolarDomain()': the destructor: Python never removes
    a C++ PolarDomain.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ PolarDomain is created at the first use, not by
    'PolarDomain(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ PolarDomain.
  - Qt tells when it has removed the C++ PolarDomain. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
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
    Calls Qt's 'QString PolarDomain::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/polardomain.html#tr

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
    #  QString PolarDomain::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN11PolarDomain2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'PolarDomain'

  #  A C++ PolarDomain Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_PolarDomain'

  #  The functions Qt calls itself that PolarDomain is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'toAngularCoordinate': (
          ('_ZNK11PolarDomain19toAngularCoordinateEdRb',
           ('double', 'number', ''),
           (
               ('double', 'number', ''),
               ('address', 'number reference', 'bool'),
           )),
      ),
      'toRadialCoordinate': (
          ('_ZNK11PolarDomain18toRadialCoordinateEdRb',
           ('double', 'number', ''),
           (
               ('double', 'number', ''),
               ('address', 'number reference', 'bool'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's PolarDomain, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_center = Field()
  m_radius = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_center.GET
  def _getM_center(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF PolarDomain::m_center' in place: what it
    gives stands for the member itself, and a change made through it changes
    this PolarDomain. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF PolarDomain::m_center
    address = self.uglySide.call('ritual_get_11PolarDomain8m_center')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_radius.GET
  def _getM_radius(self) -> float:
    """
    Reads Qt's data member 'qreal PolarDomain::m_radius'.
    """
    #  reads the data member qreal PolarDomain::m_radius
    return self.uglySide.call('ritual_get_11PolarDomain8m_radius')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *PolarDomain::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/polardomain.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *PolarDomain::metaObject() const
    address = self.uglySide.call('ritual_ZNK11PolarDomain10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QPointF, bool)
  def calculateGeometryPoint(
      self,
      point: QPointF,
      ok: bool,
  ) -> Tuple[QPointF, bool]:
    """
    Calls Qt's 'QPointF PolarDomain::calculateGeometryPoint(const QPointF
    &point, bool &ok) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/polardomain.html#calculateGeometryPoint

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
    #  QPointF PolarDomain::calculateGeometryPoint(const QPointF &point, bool
    #      &ok) const
    ok = ctypes.c_bool(ok)
    ritual = 'ritual_ZNK11PolarDomain22calculateGeometryPointERK7QPointFRb'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11PolarDomain22calculateGeometryPointERK7QPointFRb')
    address = self.uglySide.call(
        ritual, self._valueOf(point, 'QPointF'), ctypes.addressof(ok),
    )
    from ..QtCore import QPointF
    given = QPointF._cuteOwning(address)
    return given, ok.value

  @overload(QList[QPointF])
  def calculateGeometryPoints(self, list: QList[QPointF]) -> QList[QPointF]:
    """
    Calls Qt's 'QList<QPointF> PolarDomain::calculateGeometryPoints(const
    QList<QPointF> &list) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/polardomain.html#calculateGeometryPoints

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
    #  QList<QPointF> PolarDomain::calculateGeometryPoints(const
    #      QList<QPointF> &list) const
    ritual = (
        'ritual_ZNK11PolarDomain23calculateGeometryPointsERK5QListI7QPointF'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11PolarDomain23calculateGeometryPointsERK5QListI7Q'
          'PointFE')
    address = self.uglySide.call(ritual, self._valueOf(list))
    from ..QtCore import QPointF
    return QList[QPointF]._cuteOwning(address)

  @overload(float, bool)
  @abstract
  def toAngularCoordinate(
      self,
      value: float,
      ok: bool,
  ) -> Tuple[float, bool]:
    """
    Qt's 'qreal PolarDomain::toAngularCoordinate(qreal value, bool &ok)
    const', an abstract method: a class built on PolarDomain writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/polardomain.html#toAngularCoordinate

    Parameters
    ----------

    value : float
      Passed on as it is.

    ok : bool
      What Qt holds when it calls the method. The method gives back what it
      is to hold, after its result.

    Returns
    -------

    Tuple[float, bool]
      The result Qt takes, then what 'ok' are to hold.
    """

  @overload(float, bool)
  @abstract
  def toRadialCoordinate(self, value: float, ok: bool) -> Tuple[float, bool]:
    """
    Qt's 'qreal PolarDomain::toRadialCoordinate(qreal value, bool &ok)
    const', an abstract method: a class built on PolarDomain writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/polardomain.html#toRadialCoordinate

    Parameters
    ----------

    value : float
      Passed on as it is.

    ok : bool
      What Qt holds when it calls the method. The method gives back what it
      is to hold, after its result.

    Returns
    -------

    Tuple[float, bool]
      The result Qt takes, then what 'ok' are to hold.
    """

  @overload(float, float)
  def polarCoordinateToPoint(
      self,
      angularCoordinate: float,
      radialCoordinate: float,
  ) -> QPointF:
    """
    Calls Qt's 'QPointF PolarDomain::polarCoordinateToPoint(qreal
    angularCoordinate, qreal radialCoordinate) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/polardomain.html#polarCoordinateToPoint

    Parameters
    ----------

    angularCoordinate : float
      Passed on as it is.

    radialCoordinate : float
      Passed on as it is.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF PolarDomain::polarCoordinateToPoint(qreal angularCoordinate,
    #      qreal radialCoordinate) const
    address = self.uglySide.call(
        'ritual_ZNK11PolarDomain22polarCoordinateToPointEdd',
        angularCoordinate, radialCoordinate,
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_center.SET
  def _setM_center(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF PolarDomain::m_center'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_center', value, QPointF)
    #  writes the data member QPointF PolarDomain::m_center
    self.uglySide.call(
        'ritual_set_11PolarDomain8m_center', self._valueOf(value, 'QPointF'),
    )

  @m_radius.SET
  def _setM_radius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal PolarDomain::m_radius'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_radius', value, int, float)
    #  writes the data member qreal PolarDomain::m_radius
    self.uglySide.call('ritual_set_11PolarDomain8m_radius', value)

  @overload(QSizeF)
  def setSize(self, size: QSizeF) -> None:
    """
    Calls Qt's 'void PolarDomain::setSize(const QSizeF &size)'.

    Qt's own words: https://doc.qt.io/qt-6/polardomain.html#setSize

    Parameters
    ----------

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void PolarDomain::setSize(const QSizeF &size)
    ritual = 'ritual_ZN11PolarDomain7setSizeERK6QSizeF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11PolarDomain7setSizeERK6QSizeF'
    self.uglySide.call(ritual, self._valueOf(size))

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
    Notes what was given, for Qt's 'PolarDomain::PolarDomain(QObject
    *object)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/polardomain.html#PolarDomain

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  PolarDomain::PolarDomain(QObject *object)
    self._noteCreation(PolarDomain, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN11PolarDomainC1EP7QObject',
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
