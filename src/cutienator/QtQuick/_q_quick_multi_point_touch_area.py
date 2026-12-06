"""
QQuickMultiPointTouchArea binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickmultipointtoucharea_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickMultiPointTouchArea to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QObject
from . import QQuickItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QMetaObject
  from ..QtGui import QEventPoint, QMouseEvent, QPointingDevice, QTouchEvent
  from . import QQuickGrabGestureEvent, QQuickTouchPoint, QSGNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QEventPoint = WAIT['QEventPoint']
  QMouseEvent = WAIT['QMouseEvent']
  QPointingDevice = WAIT['QPointingDevice']
  QQuickGrabGestureEvent = WAIT['QQuickGrabGestureEvent']
  QQuickTouchPoint = WAIT['QQuickTouchPoint']
  QSGNode = WAIT['QSGNode']
  QTouchEvent = WAIT['QTouchEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickMultiPointTouchArea(QQuickItem):
  """
  The cute side of Qt's QQuickMultiPointTouchArea: a plain Python object
  standing in front of one C++ QQuickMultiPointTouchArea.

  It is built on the cute 'QQuickItem', as Qt's QQuickMultiPointTouchArea is
  built on Qt's QQuickItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickMultiPointTouchArea that has a ritual and that
  Python can call so far, 37 names in all: 'metaObject', 'tr',
  'minimumTouchPoints', 'setMinimumTouchPoints', 'maximumTouchPoints',
  'setMaximumTouchPoints', 'mouseEnabled', 'setMouseEnabled',
  'touchPoint_append', 'touchPoint_count', 'touchPoint_at', 'pressed',
  'updated', 'released', 'canceled', 'gestureStarted', 'touchUpdated',
  'minimumTouchPointsChanged', 'maximumTouchPointsChanged',
  'mouseEnabledChanged', 'touchEvent', 'childMouseEventFilter',
  'mousePressEvent', 'mouseReleaseEvent', 'mouseMoveEvent',
  'mouseUngrabEvent', 'touchUngrabEvent', 'addTouchPrototype',
  'addTouchPoint', 'clearTouchLists', 'updateTouchPoint', 'updateTouchData',
  'sendMouseEvent', 'shouldFilter', 'grabGesture', 'updatePaintNode',
  'ungrab'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QQuickMultiPointTouchArea that Python can read are
  attributes, 14 in all: '_touchPrototypes', '_touchPoints',
  '_releasedTouchPoints', '_pressedTouchPoints', '_movedTouchPoints',
  '_minimumTouchPoints', '_maximumTouchPoints',
  '_lastFilterableTouchPointIds', '_mouseTouchPoint', '_mouseQpaTouchPoint',
  '_touchMouseDevice', '_mousePos', '_stealMouse', '_mouseEnabled'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickMultiPointTouchArea::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickMultiPointTouchArea::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickMultiPointTouchArea::~QQuickMultiPointTouchArea()': the
    destructor: Python never removes a C++ QQuickMultiPointTouchArea.
  - Qt's 'QQmlListProperty<QQuickTouchPoint>
    QQuickMultiPointTouchArea::touchPoints()': gives a type Python has no way
    to take yet.
  - Qt's 'writes the data member QPointer<QQuickTouchPoint>
    QQuickMultiPointTouchArea::_mouseTouchPoint': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  6 of the 50 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickMultiPointTouchArea is created at the first use, not by
    'QQuickMultiPointTouchArea(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickMultiPointTouchArea.
  - Qt tells when it has removed the C++ QQuickMultiPointTouchArea. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickMultiPointTouchArea that has no cute function
    yet, 'touchPoints', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The enums Qt writes inside QQuickMultiPointTouchArea, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class RemapEventPoints(CuteNum, scoped=True):
    """
    The enum 'QQuickMultiPointTouchArea::RemapEventPoints' of Qt, with the 2
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    No = Kee[int](0)
    ToLocal = Kee[int](1)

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
    Calls Qt's 'QString QQuickMultiPointTouchArea::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#tr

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
    #  QString QQuickMultiPointTouchArea::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QQuickMultiPointTouchArea2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QQuickTouchPoint)
  @overload(int, NoneType)
  @overload(NoneType, QQuickTouchPoint)
  @overload(NoneType, NoneType)
  def touchPoint_append(
      list: Optional[int],
      touch: Optional[QQuickTouchPoint],
  ) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::touchPoint_append(
    QQmlListProperty<QQuickTouchPoint> *list, QQuickTouchPoint *touch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#touchPoint_append

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuickTouchPoint>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    touch : Optional[QQuickTouchPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMultiPointTouchArea::touchPoint_append(
    #      QQmlListProperty<QQuickTouchPoint> *list, QQuickTouchPoint *touch)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN25QQuickMultiPointTouchArea17touchPoint_appendEP16QQmlLis'
        'tPropertyI16QQuickTouchPointEPS1_',
        list, CuteMixin._addressOf(touch),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def touchPoint_count(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuickMultiPointTouchArea::touchPoint_count(
    QQmlListProperty<QQuickTouchPoint> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#touchPoint_count

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuickTouchPoint>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuickMultiPointTouchArea::touchPoint_count(
    #      QQmlListProperty<QQuickTouchPoint> *list)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN25QQuickMultiPointTouchArea16touchPoint_countEP16QQmlList'
        'PropertyI16QQuickTouchPointE',
        list,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def touchPoint_at(
      list: Optional[int],
      index: int,
  ) -> Optional[QQuickTouchPoint]:
    """
    Calls Qt's 'QQuickTouchPoint *QQuickMultiPointTouchArea::touchPoint_at(
    QQmlListProperty<QQuickTouchPoint> *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#touchPoint_at

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuickTouchPoint>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickTouchPoint]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTouchPoint *QQuickMultiPointTouchArea::touchPoint_at(
    #      QQmlListProperty<QQuickTouchPoint> *list, qsizetype index)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN25QQuickMultiPointTouchArea13touchPoint_atEP16QQmlListPro'
        'pertyI16QQuickTouchPointEx',
        list, index,
    )
    from . import QQuickTouchPoint
    return QQuickTouchPoint._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickMultiPointTouchArea'
  #  The signals Qt declares in QQuickMultiPointTouchArea, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'pressed', 'updated', 'released', 'canceled', 'gestureStarted',
      'touchUpdated', 'minimumTouchPointsChanged',
      'maximumTouchPointsChanged', 'mouseEnabledChanged',
  )

  #  What C++ makes a QQuickMultiPointTouchArea of, unasked, where a
  #  QQuickMultiPointTouchArea is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQuickMultiPointTouchArea is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQuickItem',)

  #  A C++ QQuickMultiPointTouchArea Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickMultiPointTouchArea'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickMultiPointTouchArea, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  _touchPrototypes = Field()
  _touchPoints = Field()
  _releasedTouchPoints = Field()
  _pressedTouchPoints = Field()
  _movedTouchPoints = Field()
  _minimumTouchPoints = Field()
  _maximumTouchPoints = Field()
  _lastFilterableTouchPointIds = Field()
  _mouseTouchPoint = Field()
  _mouseQpaTouchPoint = Field()
  _touchMouseDevice = Field()
  _mousePos = Field()
  _stealMouse = Field()
  _mouseEnabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_touchPrototypes.GET
  def _getTouchPrototypes(self) -> QMap[int, QQuickTouchPoint]:
    """
    Reads Qt's data member 'QMap<int, QQuickTouchPoint *>
    QQuickMultiPointTouchArea::_touchPrototypes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickMultiPointTouchArea. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<int, QQuickTouchPoint *>
    #      QQuickMultiPointTouchArea::_touchPrototypes
    address = self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea16_touchPrototypes',
    )
    from . import QQuickTouchPoint
    return QMap[int, QQuickTouchPoint]._cuteInside(address, self)

  @_touchPoints.GET
  def _getTouchPoints(self) -> QMap[int, QObject]:
    """
    Reads Qt's data member 'QMap<int, QObject *>
    QQuickMultiPointTouchArea::_touchPoints' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickMultiPointTouchArea. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<int, QObject *>
    #      QQuickMultiPointTouchArea::_touchPoints
    address = self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea12_touchPoints',
    )
    return QMap[int, QObject]._cuteInside(address, self)

  @_releasedTouchPoints.GET
  def _getReleasedTouchPoints(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QQuickMultiPointTouchArea::_releasedTouchPoints' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickMultiPointTouchArea. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QObject *>
    #      QQuickMultiPointTouchArea::_releasedTouchPoints
    address = self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea20_releasedTouchPoints',
    )
    return QList[QObject]._cuteInside(address, self)

  @_pressedTouchPoints.GET
  def _getPressedTouchPoints(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QQuickMultiPointTouchArea::_pressedTouchPoints' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickMultiPointTouchArea. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QObject *>
    #      QQuickMultiPointTouchArea::_pressedTouchPoints
    address = self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea19_pressedTouchPoints',
    )
    return QList[QObject]._cuteInside(address, self)

  @_movedTouchPoints.GET
  def _getMovedTouchPoints(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QQuickMultiPointTouchArea::_movedTouchPoints' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickMultiPointTouchArea. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QObject *>
    #      QQuickMultiPointTouchArea::_movedTouchPoints
    address = self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea17_movedTouchPoints',
    )
    return QList[QObject]._cuteInside(address, self)

  @_minimumTouchPoints.GET
  def _getMinimumTouchPoints(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickMultiPointTouchArea::_minimumTouchPoints'.
    """
    #  reads the data member int
    #      QQuickMultiPointTouchArea::_minimumTouchPoints
    return self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea19_minimumTouchPoints',
    )

  @_maximumTouchPoints.GET
  def _getMaximumTouchPoints(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickMultiPointTouchArea::_maximumTouchPoints'.
    """
    #  reads the data member int
    #      QQuickMultiPointTouchArea::_maximumTouchPoints
    return self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea19_maximumTouchPoints',
    )

  @_lastFilterableTouchPointIds.GET
  def _getLastFilterableTouchPointIds(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QQuickMultiPointTouchArea::_lastFilterableTouchPointIds' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickMultiPointTouchArea. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<int>
    #      QQuickMultiPointTouchArea::_lastFilterableTouchPointIds
    address = self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea28_lastFilterableTouchPointI'
        'ds',
    )
    return QList[int]._cuteInside(address, self)

  @_mouseTouchPoint.GET
  def _getMouseTouchPoint(self) -> Optional[QQuickTouchPoint]:
    """
    Reads Qt's data member 'QPointer<QQuickTouchPoint>
    QQuickMultiPointTouchArea::_mouseTouchPoint'.
    """
    #  reads the data member QPointer<QQuickTouchPoint>
    #      QQuickMultiPointTouchArea::_mouseTouchPoint
    address = self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea16_mouseTouchPoint',
    )
    from . import QQuickTouchPoint
    return QQuickTouchPoint._cuteAt(address)

  @_mouseQpaTouchPoint.GET
  def _getMouseQpaTouchPoint(self) -> QEventPoint:
    """
    Reads Qt's data member 'QEventPoint
    QQuickMultiPointTouchArea::_mouseQpaTouchPoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickMultiPointTouchArea. It keeps this object alive while it is held.
    """
    #  reads the data member QEventPoint
    #      QQuickMultiPointTouchArea::_mouseQpaTouchPoint
    address = self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea19_mouseQpaTouchPoint',
    )
    from ..QtGui import QEventPoint
    return QEventPoint._cuteInside(address, self)

  @_touchMouseDevice.GET
  def _getTouchMouseDevice(self) -> Optional[QPointingDevice]:
    """
    Reads Qt's data member 'const QPointingDevice *
    QQuickMultiPointTouchArea::_touchMouseDevice'.
    """
    #  reads the data member const QPointingDevice *
    #      QQuickMultiPointTouchArea::_touchMouseDevice
    address = self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea17_touchMouseDevice',
    )
    from ..QtGui import QPointingDevice
    return QPointingDevice._cuteAt(address)

  @_mousePos.GET
  def _getMousePos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickMultiPointTouchArea::_mousePos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickMultiPointTouchArea. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickMultiPointTouchArea::_mousePos
    address = self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea9_mousePos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @_stealMouse.GET
  def _getStealMouse(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMultiPointTouchArea::_stealMouse'.
    """
    #  reads the data member bool QQuickMultiPointTouchArea::_stealMouse
    return self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea11_stealMouse',
    )

  @_mouseEnabled.GET
  def _getMouseEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMultiPointTouchArea::_mouseEnabled'.
    """
    #  reads the data member bool QQuickMultiPointTouchArea::_mouseEnabled
    return self.uglySide.call(
        'ritual_get_25QQuickMultiPointTouchArea13_mouseEnabled',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickMultiPointTouchArea::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickMultiPointTouchArea::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickMultiPointTouchArea10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def minimumTouchPoints(self) -> int:
    """
    Calls Qt's 'int QQuickMultiPointTouchArea::minimumTouchPoints() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#minimumTouchPoints
    """
    #  int QQuickMultiPointTouchArea::minimumTouchPoints() const
    return self.uglySide.call(
        'ritual_ZNK25QQuickMultiPointTouchArea18minimumTouchPointsEv',
    )

  def maximumTouchPoints(self) -> int:
    """
    Calls Qt's 'int QQuickMultiPointTouchArea::maximumTouchPoints() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#maximumTouchPoints
    """
    #  int QQuickMultiPointTouchArea::maximumTouchPoints() const
    return self.uglySide.call(
        'ritual_ZNK25QQuickMultiPointTouchArea18maximumTouchPointsEv',
    )

  def mouseEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickMultiPointTouchArea::mouseEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#mouseEnabled
    """
    #  bool QQuickMultiPointTouchArea::mouseEnabled() const
    return self.uglySide.call(
        'ritual_ZNK25QQuickMultiPointTouchArea12mouseEnabledEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_touchPrototypes.SET
  def _setTouchPrototypes(self, value: QMap[int, QQuickTouchPoint]) -> None:
    """
    Writes Qt's data member 'QMap<int, QQuickTouchPoint *>
    QQuickMultiPointTouchArea::_touchPrototypes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQuickTouchPoint
    if isinstance(value, (list, tuple)):
      value = QMap[int, QQuickTouchPoint](value)
    if not isinstance(value, QMap[int, QQuickTouchPoint]):
      raise TypeException(
          '_touchPrototypes', value, QMap[int, QQuickTouchPoint])
    #  writes the data member QMap<int, QQuickTouchPoint *>
    #      QQuickMultiPointTouchArea::_touchPrototypes
    self.uglySide.call(
        'ritual_set_25QQuickMultiPointTouchArea16_touchPrototypes',
        self._valueOf(value),
    )

  @_touchPoints.SET
  def _setTouchPoints(self, value: QMap[int, QObject]) -> None:
    """
    Writes Qt's data member 'QMap<int, QObject *>
    QQuickMultiPointTouchArea::_touchPoints'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QMap[int, QObject](value)
    if not isinstance(value, QMap[int, QObject]):
      raise TypeException('_touchPoints', value, QMap[int, QObject])
    #  writes the data member QMap<int, QObject *>
    #      QQuickMultiPointTouchArea::_touchPoints
    self.uglySide.call(
        'ritual_set_25QQuickMultiPointTouchArea12_touchPoints',
        self._valueOf(value),
    )

  @_releasedTouchPoints.SET
  def _setReleasedTouchPoints(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QQuickMultiPointTouchArea::_releasedTouchPoints'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('_releasedTouchPoints', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QQuickMultiPointTouchArea::_releasedTouchPoints
    self.uglySide.call(
        'ritual_set_25QQuickMultiPointTouchArea20_releasedTouchPoints',
        self._valueOf(value),
    )

  @_pressedTouchPoints.SET
  def _setPressedTouchPoints(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QQuickMultiPointTouchArea::_pressedTouchPoints'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('_pressedTouchPoints', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QQuickMultiPointTouchArea::_pressedTouchPoints
    self.uglySide.call(
        'ritual_set_25QQuickMultiPointTouchArea19_pressedTouchPoints',
        self._valueOf(value),
    )

  @_movedTouchPoints.SET
  def _setMovedTouchPoints(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QQuickMultiPointTouchArea::_movedTouchPoints'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('_movedTouchPoints', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QQuickMultiPointTouchArea::_movedTouchPoints
    self.uglySide.call(
        'ritual_set_25QQuickMultiPointTouchArea17_movedTouchPoints',
        self._valueOf(value),
    )

  @_minimumTouchPoints.SET
  def _setMinimumTouchPoints(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickMultiPointTouchArea::_minimumTouchPoints'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('_minimumTouchPoints', value, int)
    #  writes the data member int
    #      QQuickMultiPointTouchArea::_minimumTouchPoints
    self.uglySide.call(
        'ritual_set_25QQuickMultiPointTouchArea19_minimumTouchPoints', value,
    )

  @_maximumTouchPoints.SET
  def _setMaximumTouchPoints(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickMultiPointTouchArea::_maximumTouchPoints'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('_maximumTouchPoints', value, int)
    #  writes the data member int
    #      QQuickMultiPointTouchArea::_maximumTouchPoints
    self.uglySide.call(
        'ritual_set_25QQuickMultiPointTouchArea19_maximumTouchPoints', value,
    )

  @_lastFilterableTouchPointIds.SET
  def _setLastFilterableTouchPointIds(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QQuickMultiPointTouchArea::_lastFilterableTouchPointIds'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('_lastFilterableTouchPointIds', value, QList[int])
    #  writes the data member QList<int>
    #      QQuickMultiPointTouchArea::_lastFilterableTouchPointIds
    self.uglySide.call(
        'ritual_set_25QQuickMultiPointTouchArea28_lastFilterableTouchPointI'
        'ds',
        self._valueOf(value),
    )

  @_mouseQpaTouchPoint.SET
  def _setMouseQpaTouchPoint(self, value: QEventPoint) -> None:
    """
    Writes Qt's data member 'QEventPoint
    QQuickMultiPointTouchArea::_mouseQpaTouchPoint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QEventPoint
    if not isinstance(value, QEventPoint):
      raise TypeException('_mouseQpaTouchPoint', value, QEventPoint)
    #  writes the data member QEventPoint
    #      QQuickMultiPointTouchArea::_mouseQpaTouchPoint
    self.uglySide.call(
        'ritual_set_25QQuickMultiPointTouchArea19_mouseQpaTouchPoint',
        self._valueOf(value),
    )

  @_touchMouseDevice.SET
  def _setTouchMouseDevice(self, value: QPointingDevice) -> None:
    """
    Writes Qt's data member 'const QPointingDevice *
    QQuickMultiPointTouchArea::_touchMouseDevice'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPointingDevice
    if not isinstance(value, (QPointingDevice, NoneType)):
      raise TypeException(
          '_touchMouseDevice', value, QPointingDevice, NoneType)
    #  writes the data member const QPointingDevice *
    #      QQuickMultiPointTouchArea::_touchMouseDevice
    self.uglySide.call(
        'ritual_set_25QQuickMultiPointTouchArea17_touchMouseDevice',
        self._addressOf(value),
    )

  @_mousePos.SET
  def _setMousePos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickMultiPointTouchArea::_mousePos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('_mousePos', value, QPointF)
    #  writes the data member QPointF QQuickMultiPointTouchArea::_mousePos
    self.uglySide.call(
        'ritual_set_25QQuickMultiPointTouchArea9_mousePos',
        self._valueOf(value, 'QPointF'),
    )

  @_stealMouse.SET
  def _setStealMouse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMultiPointTouchArea::_stealMouse'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_stealMouse', value, bool)
    #  writes the data member bool QQuickMultiPointTouchArea::_stealMouse
    self.uglySide.call(
        'ritual_set_25QQuickMultiPointTouchArea11_stealMouse', value,
    )

  @_mouseEnabled.SET
  def _setMouseEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMultiPointTouchArea::_mouseEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_mouseEnabled', value, bool)
    #  writes the data member bool QQuickMultiPointTouchArea::_mouseEnabled
    self.uglySide.call(
        'ritual_set_25QQuickMultiPointTouchArea13_mouseEnabled', value,
    )

  @overload(int)
  def setMinimumTouchPoints(self, num: int) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::setMinimumTouchPoints(int
    num)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html

    Parameters
    ----------

    num : int
      Passed on as it is.
    """
    #  void QQuickMultiPointTouchArea::setMinimumTouchPoints(int num)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea21setMinimumTouchPointsEi', num,
    )

  @overload(int)
  def setMaximumTouchPoints(self, num: int) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::setMaximumTouchPoints(int
    num)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html

    Parameters
    ----------

    num : int
      Passed on as it is.
    """
    #  void QQuickMultiPointTouchArea::setMaximumTouchPoints(int num)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea21setMaximumTouchPointsEi', num,
    )

  @overload(bool)
  def setMouseEnabled(self, arg: bool) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::setMouseEnabled(bool arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#setMouseEnabled

    Parameters
    ----------

    arg : bool
      Passed on as it is.
    """
    #  void QQuickMultiPointTouchArea::setMouseEnabled(bool arg)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea15setMouseEnabledEb', arg,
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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickMultiPointTouchArea::QQuickMultiPointTouchArea(QQuickItem
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickMultiPointTouchArea::QQuickMultiPointTouchArea(QQuickItem
    #      *parent)
    self._noteCreation(QQuickMultiPointTouchArea, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QQuickMultiPointTouchAreaC1EP10QQuickItem',
        self._addressOf(parent),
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

  @overload(QList[QObject])
  def pressed(self, touchPoints: QList[QObject]) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::pressed(const QList<QObject
    *> &touchPoints)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#pressed

    Parameters
    ----------

    touchPoints : QList[QObject]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickMultiPointTouchArea::pressed(const QList<QObject *>
    #      &touchPoints)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea7pressedERK5QListIP7QObjectE',
        self._valueOf(touchPoints),
    )

  @overload(QList[QObject])
  def updated(self, touchPoints: QList[QObject]) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::updated(const QList<QObject
    *> &touchPoints)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#updated

    Parameters
    ----------

    touchPoints : QList[QObject]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickMultiPointTouchArea::updated(const QList<QObject *>
    #      &touchPoints)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea7updatedERK5QListIP7QObjectE',
        self._valueOf(touchPoints),
    )

  @overload(QList[QObject])
  def released(self, touchPoints: QList[QObject]) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::released(const QList<QObject
    *> &touchPoints)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#released

    Parameters
    ----------

    touchPoints : QList[QObject]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickMultiPointTouchArea::released(const QList<QObject *>
    #      &touchPoints)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea8releasedERK5QListIP7QObjectE',
        self._valueOf(touchPoints),
    )

  @overload(QList[QObject])
  def canceled(self, touchPoints: QList[QObject]) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::canceled(const QList<QObject
    *> &touchPoints)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#canceled

    Parameters
    ----------

    touchPoints : QList[QObject]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickMultiPointTouchArea::canceled(const QList<QObject *>
    #      &touchPoints)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea8canceledERK5QListIP7QObjectE',
        self._valueOf(touchPoints),
    )

  @overload(QQuickGrabGestureEvent)
  @overload(NoneType)
  def gestureStarted(
      self,
      gesture: Optional[QQuickGrabGestureEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickMultiPointTouchArea::gestureStarted(QQuickGrabGestureEvent
    *gesture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#gestureStarted

    Parameters
    ----------

    gesture : Optional[QQuickGrabGestureEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMultiPointTouchArea::gestureStarted(QQuickGrabGestureEvent
    #      *gesture)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea14gestureStartedEP22QQuickGrab'
        'GestureEvent',
        self._addressOf(gesture),
    )

  @overload(QList[QObject])
  def touchUpdated(self, touchPoints: QList[QObject]) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::touchUpdated(const
    QList<QObject *> &touchPoints)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#touchUpdated

    Parameters
    ----------

    touchPoints : QList[QObject]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickMultiPointTouchArea::touchUpdated(const QList<QObject *>
    #      &touchPoints)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea12touchUpdatedERK5QListIP7QObj'
        'ectE',
        self._valueOf(touchPoints),
    )

  def minimumTouchPointsChanged(self) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::minimumTouchPointsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html
    """
    #  void QQuickMultiPointTouchArea::minimumTouchPointsChanged()
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea25minimumTouchPointsChangedEv',
    )

  def maximumTouchPointsChanged(self) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::maximumTouchPointsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html
    """
    #  void QQuickMultiPointTouchArea::maximumTouchPointsChanged()
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea25maximumTouchPointsChangedEv',
    )

  def mouseEnabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::mouseEnabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#mouseEnabledChanged
    """
    #  void QQuickMultiPointTouchArea::mouseEnabledChanged()
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea19mouseEnabledChangedEv',
    )

  @overload(QTouchEvent)
  @overload(NoneType)
  def touchEvent(self, event: Optional[QTouchEvent]) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::touchEvent(QTouchEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#touchEvent

    Parameters
    ----------

    event : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMultiPointTouchArea::touchEvent(QTouchEvent *a0)
    ritual = (
        'ritual_ZN25QQuickMultiPointTouchArea10touchEventEP11QTouchEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQuickMultiPointTouchArea10touchEventEP11QTouchEv'
          'ent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QQuickItem, QEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def childMouseEventFilter(
      self,
      receiver: Optional[QQuickItem],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickMultiPointTouchArea::childMouseEventFilter(QQuickItem *receiver,
    QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html

    Parameters
    ----------

    receiver : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickMultiPointTouchArea::childMouseEventFilter(QQuickItem
    #      *receiver, QEvent *event)
    ritual = (
        'ritual_ZN25QQuickMultiPointTouchArea21childMouseEventFilterEP10QQu'
        'ickItemP6QEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQuickMultiPointTouchArea21childMouseEventFilterE'
          'P10QQuickItemP6QEvent')
    return self.uglySide.call(
        ritual, self._addressOf(receiver), self._addressOf(event),
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def mousePressEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::mousePressEvent(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#mousePressEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMultiPointTouchArea::mousePressEvent(QMouseEvent *event)
    ritual = (
        'ritual_ZN25QQuickMultiPointTouchArea15mousePressEventEP11QMouseEve'
        'nt')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQuickMultiPointTouchArea15mousePressEventEP11QMo'
          'useEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::mouseReleaseEvent(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#mouseReleaseEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMultiPointTouchArea::mouseReleaseEvent(QMouseEvent *event)
    ritual = (
        'ritual_ZN25QQuickMultiPointTouchArea17mouseReleaseEventEP11QMouseE'
        'vent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQuickMultiPointTouchArea17mouseReleaseEventEP11Q'
          'MouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseMoveEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::mouseMoveEvent(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#mouseMoveEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMultiPointTouchArea::mouseMoveEvent(QMouseEvent *event)
    ritual = (
        'ritual_ZN25QQuickMultiPointTouchArea14mouseMoveEventEP11QMouseEven'
        't')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQuickMultiPointTouchArea14mouseMoveEventEP11QMou'
          'seEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  def mouseUngrabEvent(self) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::mouseUngrabEvent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#mouseUngrabEvent
    """
    #  void QQuickMultiPointTouchArea::mouseUngrabEvent()
    ritual = 'ritual_ZN25QQuickMultiPointTouchArea16mouseUngrabEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QQuickMultiPointTouchArea16mouseUngrabEventEv'
    self.uglySide.call(ritual)

  def touchUngrabEvent(self) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::touchUngrabEvent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#touchUngrabEvent
    """
    #  void QQuickMultiPointTouchArea::touchUngrabEvent()
    ritual = 'ritual_ZN25QQuickMultiPointTouchArea16touchUngrabEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QQuickMultiPointTouchArea16touchUngrabEventEv'
    self.uglySide.call(ritual)

  @overload(QQuickTouchPoint)
  @overload(NoneType)
  def addTouchPrototype(self, prototype: Optional[QQuickTouchPoint]) -> None:
    """
    Calls Qt's 'void
    QQuickMultiPointTouchArea::addTouchPrototype(QQuickTouchPoint
    *prototype)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#addTouchPrototype

    Parameters
    ----------

    prototype : Optional[QQuickTouchPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMultiPointTouchArea::addTouchPrototype(QQuickTouchPoint
    #      *prototype)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea17addTouchPrototypeEP16QQuickT'
        'ouchPoint',
        self._addressOf(prototype),
    )

  @overload(QEventPoint)
  @overload(NoneType)
  def addTouchPoint(self, p: Optional[QEventPoint]) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::addTouchPoint(const
    QEventPoint *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#addTouchPoint

    Parameters
    ----------

    p : Optional[QEventPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMultiPointTouchArea::addTouchPoint(const QEventPoint *p)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea13addTouchPointEPK11QEventPoin'
        't',
        self._addressOf(p),
    )

  @overload(QMouseEvent)
  def addTouchPoint(self, e: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::addTouchPoint(const
    QMouseEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#addTouchPoint

    Parameters
    ----------

    e : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMultiPointTouchArea::addTouchPoint(const QMouseEvent *e)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea13addTouchPointEPK11QMouseEven'
        't',
        self._addressOf(e),
    )

  def clearTouchLists(self) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::clearTouchLists()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#clearTouchLists
    """
    #  void QQuickMultiPointTouchArea::clearTouchLists()
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea15clearTouchListsEv',
    )

  @overload(QQuickTouchPoint, QEventPoint)
  @overload(QQuickTouchPoint, NoneType)
  @overload(NoneType, QEventPoint)
  @overload(NoneType, NoneType)
  def updateTouchPoint(
      self,
      dtp: Optional[QQuickTouchPoint],
      a1: Optional[QEventPoint],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickMultiPointTouchArea::updateTouchPoint(QQuickTouchPoint *a0, const
    QEventPoint *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#updateTouchPoint

    Parameters
    ----------

    dtp : Optional[QQuickTouchPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : Optional[QEventPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMultiPointTouchArea::updateTouchPoint(QQuickTouchPoint *a0,
    #      const QEventPoint *a1)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea16updateTouchPointEP16QQuickTo'
        'uchPointPK11QEventPoint',
        self._addressOf(dtp), self._addressOf(a1),
    )

  @overload(QQuickTouchPoint, QMouseEvent)
  @overload(NoneType, QMouseEvent)
  def updateTouchPoint(
      self,
      dtp: Optional[QQuickTouchPoint],
      e: Optional[QMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickMultiPointTouchArea::updateTouchPoint(QQuickTouchPoint *dtp, const
    QMouseEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#updateTouchPoint

    Parameters
    ----------

    dtp : Optional[QQuickTouchPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMultiPointTouchArea::updateTouchPoint(QQuickTouchPoint
    #      *dtp, const QMouseEvent *e)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea16updateTouchPointEP16QQuickTo'
        'uchPointPK11QMouseEvent',
        self._addressOf(dtp), self._addressOf(e),
    )

  @overload(QEvent)
  @overload(NoneType)
  @overload(QEvent, RemapEventPoints)
  @overload(NoneType, RemapEventPoints)
  def updateTouchData(
      self,
      event: Optional[QEvent],
      remap: RemapEventPoints = RemapEventPoints.No,
  ) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::updateTouchData(QEvent *a0,
    RemapEventPoints remap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#updateTouchData

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    remap : RemapEventPoints
      Passed on as its number. May be left out, as in Qt: it is then
      RemapEventPoints.No.
    """
    #  void QQuickMultiPointTouchArea::updateTouchData(QEvent *a0,
    #      RemapEventPoints remap)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea15updateTouchDataEP6QEventNS_1'
        '6RemapEventPointsE',
        self._addressOf(event), remap.value,
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def sendMouseEvent(self, event: Optional[QMouseEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickMultiPointTouchArea::sendMouseEvent(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#sendMouseEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickMultiPointTouchArea::sendMouseEvent(QMouseEvent *event)
    return self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea14sendMouseEventEP11QMouseEven'
        't',
        self._addressOf(event),
    )

  @overload(QEvent)
  @overload(NoneType)
  def shouldFilter(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickMultiPointTouchArea::shouldFilter(QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#shouldFilter

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickMultiPointTouchArea::shouldFilter(QEvent *event)
    return self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea12shouldFilterEP6QEvent',
        self._addressOf(event),
    )

  @overload(QPointingDevice)
  @overload(NoneType)
  def grabGesture(self, dev: Optional[QPointingDevice]) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::grabGesture(QPointingDevice
    *dev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#grabGesture

    Parameters
    ----------

    dev : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMultiPointTouchArea::grabGesture(QPointingDevice *dev)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea11grabGestureEP15QPointingDevi'
        'ce',
        self._addressOf(dev),
    )

  @overload(QSGNode, QQuickItem.UpdatePaintNodeData)
  @overload(QSGNode, NoneType)
  @overload(NoneType, QQuickItem.UpdatePaintNodeData)
  @overload(NoneType, NoneType)
  def updatePaintNode(
      self,
      oldNode: Optional[QSGNode],
      data: Optional[QQuickItem.UpdatePaintNodeData],
  ) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QQuickMultiPointTouchArea::updatePaintNode(QSGNode
    *a0, UpdatePaintNodeData *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#updatePaintNode

    Parameters
    ----------

    oldNode : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    data : Optional[QQuickItem.UpdatePaintNodeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QQuickMultiPointTouchArea::updatePaintNode(QSGNode *a0,
    #      UpdatePaintNodeData *a1)
    ritual = (
        'ritual_ZN25QQuickMultiPointTouchArea15updatePaintNodeEP7QSGNodePN1'
        '0QQuickItem19UpdatePaintNodeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQuickMultiPointTouchArea15updatePaintNodeEP7QSGN'
          'odePN10QQuickItem19UpdatePaintNodeDataE')
    address = self.uglySide.call(
        ritual, self._addressOf(oldNode, 'QSGNode'), self._addressOf(data),
    )
    from . import QSGNode
    return QSGNode._cuteAt(address)

  @overload()
  @overload(bool)
  def ungrab(self, normalRelease: bool = False) -> None:
    """
    Calls Qt's 'void QQuickMultiPointTouchArea::ungrab(bool normalRelease)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointtoucharea.html#ungrab

    Parameters
    ----------

    normalRelease : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickMultiPointTouchArea::ungrab(bool normalRelease)
    self.uglySide.call(
        'ritual_ZN25QQuickMultiPointTouchArea6ungrabEb', normalRelease,
    )

  @staticmethod
  def touchPoints(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickTouchPoint>
    QQuickMultiPointTouchArea::touchPoints()': gives a type Python has no way
    to take yet.
    """
    raise NotImplementedError(
        "'QQuickMultiPointTouchArea.touchPoints' has no cute function yet. "
        "Qt's 'QQmlListProperty<QQuickTouchPoint> "
        "QQuickMultiPointTouchArea::touchPoints()': gives a type Python has "
        "no way to take yet.")
