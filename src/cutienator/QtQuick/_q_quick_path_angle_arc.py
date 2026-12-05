"""
QQuickPathAngleArc binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickPathAngleArc to be private: it declares the class in a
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
from . import QQuickCurve

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QPainterPath
  from . import QQuickPathData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainterPath = WAIT['QPainterPath']
  QQuickPathData = WAIT['QQuickPathData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPathAngleArc(QQuickCurve):
  """
  The cute side of Qt's QQuickPathAngleArc: a plain Python object standing in
  front of one C++ QQuickPathAngleArc.

  It is built on the cute 'QQuickCurve', as Qt's QQuickPathAngleArc is built
  on Qt's QQuickCurve, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPathAngleArc that has a ritual and that Python
  can call so far, 24 names in all: 'metaObject', 'tr', 'centerX',
  'setCenterX', 'centerY', 'setCenterY', 'radiusX', 'setRadiusX', 'radiusY',
  'setRadiusY', 'startAngle', 'setStartAngle', 'sweepAngle', 'setSweepAngle',
  'moveToStart', 'setMoveToStart', 'addToPath', 'centerXChanged',
  'centerYChanged', 'radiusXChanged', 'radiusYChanged', 'startAngleChanged',
  'sweepAngleChanged', 'moveToStartChanged'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuickPathAngleArc that
  Python can read are attributes, 7 in all: '_centerX', '_centerY',
  '_radiusX', '_radiusY', '_startAngle', '_sweepAngle', '_moveToStart'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickPathAngleArc::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickPathAngleArc::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 29 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickPathAngleArc is created at the first use, not by
    'QQuickPathAngleArc(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPathAngleArc.
  - Qt tells when it has removed the C++ QQuickPathAngleArc. Every call on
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
    Calls Qt's 'QString QQuickPathAngleArc::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathanglearc.html#tr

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
    #  QString QQuickPathAngleArc::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickPathAngleArc2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPathAngleArc'
  #  The signals Qt declares in QQuickPathAngleArc, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'centerXChanged', 'centerYChanged', 'radiusXChanged', 'radiusYChanged',
      'startAngleChanged', 'sweepAngleChanged', 'moveToStartChanged',
  )

  #  What C++ makes a QQuickPathAngleArc of, unasked, where a
  #  QQuickPathAngleArc is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickPathAngleArc is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPathAngleArc, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  _centerX = Field()
  _centerY = Field()
  _radiusX = Field()
  _radiusY = Field()
  _startAngle = Field()
  _sweepAngle = Field()
  _moveToStart = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_centerX.GET
  def _getCenterX(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAngleArc::_centerX'.
    """
    #  reads the data member qreal QQuickPathAngleArc::_centerX
    return self.uglySide.call('ritual_get_18QQuickPathAngleArc8_centerX')

  @_centerY.GET
  def _getCenterY(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAngleArc::_centerY'.
    """
    #  reads the data member qreal QQuickPathAngleArc::_centerY
    return self.uglySide.call('ritual_get_18QQuickPathAngleArc8_centerY')

  @_radiusX.GET
  def _getRadiusX(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAngleArc::_radiusX'.
    """
    #  reads the data member qreal QQuickPathAngleArc::_radiusX
    return self.uglySide.call('ritual_get_18QQuickPathAngleArc8_radiusX')

  @_radiusY.GET
  def _getRadiusY(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAngleArc::_radiusY'.
    """
    #  reads the data member qreal QQuickPathAngleArc::_radiusY
    return self.uglySide.call('ritual_get_18QQuickPathAngleArc8_radiusY')

  @_startAngle.GET
  def _getStartAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAngleArc::_startAngle'.
    """
    #  reads the data member qreal QQuickPathAngleArc::_startAngle
    return self.uglySide.call('ritual_get_18QQuickPathAngleArc11_startAngle')

  @_sweepAngle.GET
  def _getSweepAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAngleArc::_sweepAngle'.
    """
    #  reads the data member qreal QQuickPathAngleArc::_sweepAngle
    return self.uglySide.call('ritual_get_18QQuickPathAngleArc11_sweepAngle')

  @_moveToStart.GET
  def _getMoveToStart(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPathAngleArc::_moveToStart'.
    """
    #  reads the data member bool QQuickPathAngleArc::_moveToStart
    return self.uglySide.call(
        'ritual_get_18QQuickPathAngleArc12_moveToStart',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickPathAngleArc::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathanglearc.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickPathAngleArc::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickPathAngleArc10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def centerX(self) -> float:
    """
    Calls Qt's 'qreal QQuickPathAngleArc::centerX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathanglearc.html#centerX
    """
    #  qreal QQuickPathAngleArc::centerX() const
    return self.uglySide.call('ritual_ZNK18QQuickPathAngleArc7centerXEv')

  def centerY(self) -> float:
    """
    Calls Qt's 'qreal QQuickPathAngleArc::centerY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathanglearc.html#centerY
    """
    #  qreal QQuickPathAngleArc::centerY() const
    return self.uglySide.call('ritual_ZNK18QQuickPathAngleArc7centerYEv')

  def radiusX(self) -> float:
    """
    Calls Qt's 'qreal QQuickPathAngleArc::radiusX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathanglearc.html#radiusX
    """
    #  qreal QQuickPathAngleArc::radiusX() const
    return self.uglySide.call('ritual_ZNK18QQuickPathAngleArc7radiusXEv')

  def radiusY(self) -> float:
    """
    Calls Qt's 'qreal QQuickPathAngleArc::radiusY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathanglearc.html#radiusY
    """
    #  qreal QQuickPathAngleArc::radiusY() const
    return self.uglySide.call('ritual_ZNK18QQuickPathAngleArc7radiusYEv')

  def startAngle(self) -> float:
    """
    Calls Qt's 'qreal QQuickPathAngleArc::startAngle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathanglearc.html#startAngle
    """
    #  qreal QQuickPathAngleArc::startAngle() const
    return self.uglySide.call('ritual_ZNK18QQuickPathAngleArc10startAngleEv')

  def sweepAngle(self) -> float:
    """
    Calls Qt's 'qreal QQuickPathAngleArc::sweepAngle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathanglearc.html#sweepAngle
    """
    #  qreal QQuickPathAngleArc::sweepAngle() const
    return self.uglySide.call('ritual_ZNK18QQuickPathAngleArc10sweepAngleEv')

  def moveToStart(self) -> bool:
    """
    Calls Qt's 'bool QQuickPathAngleArc::moveToStart() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanglearc.html#moveToStart
    """
    #  bool QQuickPathAngleArc::moveToStart() const
    return self.uglySide.call(
        'ritual_ZNK18QQuickPathAngleArc11moveToStartEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_centerX.SET
  def _setCenterX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathAngleArc::_centerX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('_centerX', value, int, float)
    #  writes the data member qreal QQuickPathAngleArc::_centerX
    self.uglySide.call('ritual_set_18QQuickPathAngleArc8_centerX', value)

  @_centerY.SET
  def _setCenterY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathAngleArc::_centerY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('_centerY', value, int, float)
    #  writes the data member qreal QQuickPathAngleArc::_centerY
    self.uglySide.call('ritual_set_18QQuickPathAngleArc8_centerY', value)

  @_radiusX.SET
  def _setRadiusX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathAngleArc::_radiusX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('_radiusX', value, int, float)
    #  writes the data member qreal QQuickPathAngleArc::_radiusX
    self.uglySide.call('ritual_set_18QQuickPathAngleArc8_radiusX', value)

  @_radiusY.SET
  def _setRadiusY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathAngleArc::_radiusY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('_radiusY', value, int, float)
    #  writes the data member qreal QQuickPathAngleArc::_radiusY
    self.uglySide.call('ritual_set_18QQuickPathAngleArc8_radiusY', value)

  @_startAngle.SET
  def _setStartAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathAngleArc::_startAngle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('_startAngle', value, int, float)
    #  writes the data member qreal QQuickPathAngleArc::_startAngle
    self.uglySide.call('ritual_set_18QQuickPathAngleArc11_startAngle', value)

  @_sweepAngle.SET
  def _setSweepAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathAngleArc::_sweepAngle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('_sweepAngle', value, int, float)
    #  writes the data member qreal QQuickPathAngleArc::_sweepAngle
    self.uglySide.call('ritual_set_18QQuickPathAngleArc11_sweepAngle', value)

  @_moveToStart.SET
  def _setMoveToStart(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPathAngleArc::_moveToStart'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_moveToStart', value, bool)
    #  writes the data member bool QQuickPathAngleArc::_moveToStart
    self.uglySide.call(
        'ritual_set_18QQuickPathAngleArc12_moveToStart', value,
    )

  @overload(float)
  def setCenterX(self, centerX: float) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::setCenterX(qreal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathanglearc.html#setCenterX

    Parameters
    ----------

    centerX : float
      Passed on as it is.
    """
    #  void QQuickPathAngleArc::setCenterX(qreal a0)
    self.uglySide.call(
        'ritual_ZN18QQuickPathAngleArc10setCenterXEd', centerX,
    )

  @overload(float)
  def setCenterY(self, centerY: float) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::setCenterY(qreal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathanglearc.html#setCenterY

    Parameters
    ----------

    centerY : float
      Passed on as it is.
    """
    #  void QQuickPathAngleArc::setCenterY(qreal a0)
    self.uglySide.call(
        'ritual_ZN18QQuickPathAngleArc10setCenterYEd', centerY,
    )

  @overload(float)
  def setRadiusX(self, radius: float) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::setRadiusX(qreal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathanglearc.html#setRadiusX

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void QQuickPathAngleArc::setRadiusX(qreal a0)
    self.uglySide.call('ritual_ZN18QQuickPathAngleArc10setRadiusXEd', radius)

  @overload(float)
  def setRadiusY(self, radius: float) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::setRadiusY(qreal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathanglearc.html#setRadiusY

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void QQuickPathAngleArc::setRadiusY(qreal a0)
    self.uglySide.call('ritual_ZN18QQuickPathAngleArc10setRadiusYEd', radius)

  @overload(float)
  def setStartAngle(self, angle: float) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::setStartAngle(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanglearc.html#setStartAngle

    Parameters
    ----------

    angle : float
      Passed on as it is.
    """
    #  void QQuickPathAngleArc::setStartAngle(qreal a0)
    self.uglySide.call(
        'ritual_ZN18QQuickPathAngleArc13setStartAngleEd', angle,
    )

  @overload(float)
  def setSweepAngle(self, angle: float) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::setSweepAngle(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanglearc.html#setSweepAngle

    Parameters
    ----------

    angle : float
      Passed on as it is.
    """
    #  void QQuickPathAngleArc::setSweepAngle(qreal a0)
    self.uglySide.call(
        'ritual_ZN18QQuickPathAngleArc13setSweepAngleEd', angle,
    )

  @overload(bool)
  def setMoveToStart(self, move: bool) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::setMoveToStart(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanglearc.html#setMoveToStart

    Parameters
    ----------

    move : bool
      Passed on as it is.
    """
    #  void QQuickPathAngleArc::setMoveToStart(bool a0)
    self.uglySide.call(
        'ritual_ZN18QQuickPathAngleArc14setMoveToStartEb', move,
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
    'QQuickPathAngleArc::QQuickPathAngleArc(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanglearc.html#QQuickPathAngleArc

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickPathAngleArc::QQuickPathAngleArc(QObject *parent)
    self._noteCreation(QQuickPathAngleArc, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickPathAngleArcC1EP7QObject',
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

  @overload(QPainterPath, QQuickPathData)
  def addToPath(self, path: QPainterPath, a1: QQuickPathData) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::addToPath(QPainterPath &path, const
    QQuickPathData &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathanglearc.html#addToPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    a1 : QQuickPathData
      Passed on as a value: Qt reads the C++ QQuickPathData, which stays
      Python's own.
    """
    #  void QQuickPathAngleArc::addToPath(QPainterPath &path, const
    #      QQuickPathData &a1)
    ritual = (
        'ritual_ZN18QQuickPathAngleArc9addToPathER12QPainterPathRK14QQuickP'
        'athData')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QQuickPathAngleArc9addToPathER12QPainterPathRK14Q'
          'QuickPathData')
    self.uglySide.call(ritual, self._addressOf(path), self._valueOf(a1))

  def centerXChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::centerXChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanglearc.html#centerXChanged
    """
    #  void QQuickPathAngleArc::centerXChanged()
    self.uglySide.call('ritual_ZN18QQuickPathAngleArc14centerXChangedEv')

  def centerYChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::centerYChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanglearc.html#centerYChanged
    """
    #  void QQuickPathAngleArc::centerYChanged()
    self.uglySide.call('ritual_ZN18QQuickPathAngleArc14centerYChangedEv')

  def radiusXChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::radiusXChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanglearc.html#radiusXChanged
    """
    #  void QQuickPathAngleArc::radiusXChanged()
    self.uglySide.call('ritual_ZN18QQuickPathAngleArc14radiusXChangedEv')

  def radiusYChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::radiusYChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanglearc.html#radiusYChanged
    """
    #  void QQuickPathAngleArc::radiusYChanged()
    self.uglySide.call('ritual_ZN18QQuickPathAngleArc14radiusYChangedEv')

  def startAngleChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::startAngleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanglearc.html#startAngleChanged
    """
    #  void QQuickPathAngleArc::startAngleChanged()
    self.uglySide.call('ritual_ZN18QQuickPathAngleArc17startAngleChangedEv')

  def sweepAngleChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::sweepAngleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanglearc.html#sweepAngleChanged
    """
    #  void QQuickPathAngleArc::sweepAngleChanged()
    self.uglySide.call('ritual_ZN18QQuickPathAngleArc17sweepAngleChangedEv')

  def moveToStartChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathAngleArc::moveToStartChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanglearc.html#moveToStartChanged
    """
    #  void QQuickPathAngleArc::moveToStartChanged()
    self.uglySide.call('ritual_ZN18QQuickPathAngleArc18moveToStartChangedEv')
