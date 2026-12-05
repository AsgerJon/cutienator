"""
QQuickPinch binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpincharea_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickPinch to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickItem = WAIT['QQuickItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPinch(QObject):
  """
  The cute side of Qt's QQuickPinch: a plain Python object standing in front
  of one C++ QQuickPinch.

  It is built on the cute 'QObject', as Qt's QQuickPinch is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPinch that has a ritual and that Python can
  call so far, 36 names in all: 'metaObject', 'tr', 'target', 'setTarget',
  'resetTarget', 'minimumScale', 'setMinimumScale', 'maximumScale',
  'setMaximumScale', 'minimumRotation', 'setMinimumRotation',
  'maximumRotation', 'setMaximumRotation', 'axis', 'setAxis', 'xmin',
  'setXmin', 'xmax', 'setXmax', 'ymin', 'setYmin', 'ymax', 'setYmax',
  'active', 'setActive', 'targetChanged', 'minimumScaleChanged',
  'maximumScaleChanged', 'minimumRotationChanged', 'maximumRotationChanged',
  'dragAxisChanged', 'minimumXChanged', 'maximumXChanged', 'minimumYChanged',
  'maximumYChanged', 'activeChanged'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QQuickPinch that Python can read
  are attributes, 11 in all: 'm_target', 'm_minScale', 'm_maxScale',
  'm_minRotation', 'm_maxRotation', 'm_axis', 'm_xmin', 'm_xmax', 'm_ymin',
  'm_ymax', 'm_active'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickPinch::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQuickPinch::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 41 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickPinch is created at the first use, not by
    'QQuickPinch(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPinch.
  - Qt tells when it has removed the C++ QQuickPinch. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickPinch, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Axis(CuteNum):
    """
    The enum 'QQuickPinch::Axis' of Qt, with the 5 names Qt gives in it.
    """

    NoDrag = Kee[int](0)
    XAxis = Kee[int](1)
    YAxis = Kee[int](2)
    XAndYAxis = Kee[int](3)
    XandYAxis = Kee[int](3)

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
    Calls Qt's 'QString QQuickPinch::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#tr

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
    #  QString QQuickPinch::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QQuickPinch2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPinch'
  #  The signals Qt declares in QQuickPinch, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = (
      'targetChanged', 'minimumScaleChanged', 'maximumScaleChanged',
      'minimumRotationChanged', 'maximumRotationChanged', 'dragAxisChanged',
      'minimumXChanged', 'maximumXChanged', 'minimumYChanged',
      'maximumYChanged', 'activeChanged',
  )

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPinch, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_target = Field()
  m_minScale = Field()
  m_maxScale = Field()
  m_minRotation = Field()
  m_maxRotation = Field()
  m_axis = Field()
  m_xmin = Field()
  m_xmax = Field()
  m_ymin = Field()
  m_ymax = Field()
  m_active = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_target.GET
  def _getM_target(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickPinch::m_target'.
    """
    #  reads the data member QQuickItem * QQuickPinch::m_target
    address = self.uglySide.call('ritual_get_11QQuickPinch8m_target')
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_minScale.GET
  def _getM_minScale(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinch::m_minScale'.
    """
    #  reads the data member qreal QQuickPinch::m_minScale
    return self.uglySide.call('ritual_get_11QQuickPinch10m_minScale')

  @m_maxScale.GET
  def _getM_maxScale(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinch::m_maxScale'.
    """
    #  reads the data member qreal QQuickPinch::m_maxScale
    return self.uglySide.call('ritual_get_11QQuickPinch10m_maxScale')

  @m_minRotation.GET
  def _getM_minRotation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinch::m_minRotation'.
    """
    #  reads the data member qreal QQuickPinch::m_minRotation
    return self.uglySide.call('ritual_get_11QQuickPinch13m_minRotation')

  @m_maxRotation.GET
  def _getM_maxRotation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinch::m_maxRotation'.
    """
    #  reads the data member qreal QQuickPinch::m_maxRotation
    return self.uglySide.call('ritual_get_11QQuickPinch13m_maxRotation')

  @m_axis.GET
  def _getM_axis(self) -> Axis:
    """
    Reads Qt's data member 'QQuickPinch::Axis QQuickPinch::m_axis'.
    """
    #  reads the data member Axis QQuickPinch::m_axis
    return QQuickPinch.Axis(self.uglySide.call(
        'ritual_get_11QQuickPinch6m_axis',
    ))

  @m_xmin.GET
  def _getM_xmin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinch::m_xmin'.
    """
    #  reads the data member qreal QQuickPinch::m_xmin
    return self.uglySide.call('ritual_get_11QQuickPinch6m_xmin')

  @m_xmax.GET
  def _getM_xmax(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinch::m_xmax'.
    """
    #  reads the data member qreal QQuickPinch::m_xmax
    return self.uglySide.call('ritual_get_11QQuickPinch6m_xmax')

  @m_ymin.GET
  def _getM_ymin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinch::m_ymin'.
    """
    #  reads the data member qreal QQuickPinch::m_ymin
    return self.uglySide.call('ritual_get_11QQuickPinch6m_ymin')

  @m_ymax.GET
  def _getM_ymax(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinch::m_ymax'.
    """
    #  reads the data member qreal QQuickPinch::m_ymax
    return self.uglySide.call('ritual_get_11QQuickPinch6m_ymax')

  @m_active.GET
  def _getM_active(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPinch::m_active'.
    """
    #  reads the data member bool QQuickPinch::m_active
    return self.uglySide.call('ritual_get_11QQuickPinch8m_active')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickPinch::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickPinch::metaObject() const
    address = self.uglySide.call('ritual_ZNK11QQuickPinch10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def target(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickPinch::target() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#target

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickPinch::target() const
    address = self.uglySide.call('ritual_ZNK11QQuickPinch6targetEv')
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  def minimumScale(self) -> float:
    """
    Calls Qt's 'qreal QQuickPinch::minimumScale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#minimumScale
    """
    #  qreal QQuickPinch::minimumScale() const
    return self.uglySide.call('ritual_ZNK11QQuickPinch12minimumScaleEv')

  def maximumScale(self) -> float:
    """
    Calls Qt's 'qreal QQuickPinch::maximumScale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#maximumScale
    """
    #  qreal QQuickPinch::maximumScale() const
    return self.uglySide.call('ritual_ZNK11QQuickPinch12maximumScaleEv')

  def minimumRotation(self) -> float:
    """
    Calls Qt's 'qreal QQuickPinch::minimumRotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#minimumRotation
    """
    #  qreal QQuickPinch::minimumRotation() const
    return self.uglySide.call('ritual_ZNK11QQuickPinch15minimumRotationEv')

  def maximumRotation(self) -> float:
    """
    Calls Qt's 'qreal QQuickPinch::maximumRotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#maximumRotation
    """
    #  qreal QQuickPinch::maximumRotation() const
    return self.uglySide.call('ritual_ZNK11QQuickPinch15maximumRotationEv')

  def axis(self) -> Axis:
    """
    Calls Qt's 'Axis QQuickPinch::axis() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#axis

    Returns
    -------

    Axis
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Axis(number)' gives.
    """
    #  Axis QQuickPinch::axis() const
    return QQuickPinch.Axis(self.uglySide.call(
        'ritual_ZNK11QQuickPinch4axisEv',
    ))

  def xmin(self) -> float:
    """
    Calls Qt's 'qreal QQuickPinch::xmin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#xmin
    """
    #  qreal QQuickPinch::xmin() const
    return self.uglySide.call('ritual_ZNK11QQuickPinch4xminEv')

  def xmax(self) -> float:
    """
    Calls Qt's 'qreal QQuickPinch::xmax() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#xmax
    """
    #  qreal QQuickPinch::xmax() const
    return self.uglySide.call('ritual_ZNK11QQuickPinch4xmaxEv')

  def ymin(self) -> float:
    """
    Calls Qt's 'qreal QQuickPinch::ymin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#ymin
    """
    #  qreal QQuickPinch::ymin() const
    return self.uglySide.call('ritual_ZNK11QQuickPinch4yminEv')

  def ymax(self) -> float:
    """
    Calls Qt's 'qreal QQuickPinch::ymax() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#ymax
    """
    #  qreal QQuickPinch::ymax() const
    return self.uglySide.call('ritual_ZNK11QQuickPinch4ymaxEv')

  def active(self) -> bool:
    """
    Calls Qt's 'bool QQuickPinch::active() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#active
    """
    #  bool QQuickPinch::active() const
    return self.uglySide.call('ritual_ZNK11QQuickPinch6activeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_target.SET
  def _setM_target(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickPinch::m_target'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_target', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickPinch::m_target
    self.uglySide.call(
        'ritual_set_11QQuickPinch8m_target', self._addressOf(value),
    )

  @m_minScale.SET
  def _setM_minScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinch::m_minScale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minScale', value, int, float)
    #  writes the data member qreal QQuickPinch::m_minScale
    self.uglySide.call('ritual_set_11QQuickPinch10m_minScale', value)

  @m_maxScale.SET
  def _setM_maxScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinch::m_maxScale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxScale', value, int, float)
    #  writes the data member qreal QQuickPinch::m_maxScale
    self.uglySide.call('ritual_set_11QQuickPinch10m_maxScale', value)

  @m_minRotation.SET
  def _setM_minRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinch::m_minRotation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minRotation', value, int, float)
    #  writes the data member qreal QQuickPinch::m_minRotation
    self.uglySide.call('ritual_set_11QQuickPinch13m_minRotation', value)

  @m_maxRotation.SET
  def _setM_maxRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinch::m_maxRotation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxRotation', value, int, float)
    #  writes the data member qreal QQuickPinch::m_maxRotation
    self.uglySide.call('ritual_set_11QQuickPinch13m_maxRotation', value)

  @m_axis.SET
  def _setM_axis(self, value: Axis) -> None:
    """
    Writes Qt's data member 'QQuickPinch::Axis QQuickPinch::m_axis'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPinch.Axis):
      raise TypeException('m_axis', value, QQuickPinch.Axis)
    #  writes the data member Axis QQuickPinch::m_axis
    self.uglySide.call('ritual_set_11QQuickPinch6m_axis', value.value)

  @m_xmin.SET
  def _setM_xmin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinch::m_xmin'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_xmin', value, int, float)
    #  writes the data member qreal QQuickPinch::m_xmin
    self.uglySide.call('ritual_set_11QQuickPinch6m_xmin', value)

  @m_xmax.SET
  def _setM_xmax(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinch::m_xmax'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_xmax', value, int, float)
    #  writes the data member qreal QQuickPinch::m_xmax
    self.uglySide.call('ritual_set_11QQuickPinch6m_xmax', value)

  @m_ymin.SET
  def _setM_ymin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinch::m_ymin'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_ymin', value, int, float)
    #  writes the data member qreal QQuickPinch::m_ymin
    self.uglySide.call('ritual_set_11QQuickPinch6m_ymin', value)

  @m_ymax.SET
  def _setM_ymax(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinch::m_ymax'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_ymax', value, int, float)
    #  writes the data member qreal QQuickPinch::m_ymax
    self.uglySide.call('ritual_set_11QQuickPinch6m_ymax', value)

  @m_active.SET
  def _setM_active(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPinch::m_active'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_active', value, bool)
    #  writes the data member bool QQuickPinch::m_active
    self.uglySide.call('ritual_set_11QQuickPinch8m_active', value)

  @overload(QQuickItem)
  @overload(NoneType)
  def setTarget(self, target: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickPinch::setTarget(QQuickItem *target)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#setTarget

    Parameters
    ----------

    target : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPinch::setTarget(QQuickItem *target)
    self.uglySide.call(
        'ritual_ZN11QQuickPinch9setTargetEP10QQuickItem',
        self._addressOf(target),
    )

  @overload(float)
  def setMinimumScale(self, s: float) -> None:
    """
    Calls Qt's 'void QQuickPinch::setMinimumScale(qreal s)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#setMinimumScale

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QQuickPinch::setMinimumScale(qreal s)
    self.uglySide.call('ritual_ZN11QQuickPinch15setMinimumScaleEd', s)

  @overload(float)
  def setMaximumScale(self, s: float) -> None:
    """
    Calls Qt's 'void QQuickPinch::setMaximumScale(qreal s)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#setMaximumScale

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QQuickPinch::setMaximumScale(qreal s)
    self.uglySide.call('ritual_ZN11QQuickPinch15setMaximumScaleEd', s)

  @overload(float)
  def setMinimumRotation(self, r: float) -> None:
    """
    Calls Qt's 'void QQuickPinch::setMinimumRotation(qreal r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpinch.html#setMinimumRotation

    Parameters
    ----------

    r : float
      Passed on as it is.
    """
    #  void QQuickPinch::setMinimumRotation(qreal r)
    self.uglySide.call('ritual_ZN11QQuickPinch18setMinimumRotationEd', r)

  @overload(float)
  def setMaximumRotation(self, r: float) -> None:
    """
    Calls Qt's 'void QQuickPinch::setMaximumRotation(qreal r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpinch.html#setMaximumRotation

    Parameters
    ----------

    r : float
      Passed on as it is.
    """
    #  void QQuickPinch::setMaximumRotation(qreal r)
    self.uglySide.call('ritual_ZN11QQuickPinch18setMaximumRotationEd', r)

  @overload(Axis)
  def setAxis(self, a: Axis) -> None:
    """
    Calls Qt's 'void QQuickPinch::setAxis(Axis a)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#setAxis

    Parameters
    ----------

    a : Axis
      Passed on as its number.
    """
    #  void QQuickPinch::setAxis(Axis a)
    self.uglySide.call('ritual_ZN11QQuickPinch7setAxisENS_4AxisE', a.value)

  @overload(float)
  def setXmin(self, x: float) -> None:
    """
    Calls Qt's 'void QQuickPinch::setXmin(qreal x)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#setXmin

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  void QQuickPinch::setXmin(qreal x)
    self.uglySide.call('ritual_ZN11QQuickPinch7setXminEd', x)

  @overload(float)
  def setXmax(self, x: float) -> None:
    """
    Calls Qt's 'void QQuickPinch::setXmax(qreal x)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#setXmax

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  void QQuickPinch::setXmax(qreal x)
    self.uglySide.call('ritual_ZN11QQuickPinch7setXmaxEd', x)

  @overload(float)
  def setYmin(self, y: float) -> None:
    """
    Calls Qt's 'void QQuickPinch::setYmin(qreal y)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#setYmin

    Parameters
    ----------

    y : float
      Passed on as it is.
    """
    #  void QQuickPinch::setYmin(qreal y)
    self.uglySide.call('ritual_ZN11QQuickPinch7setYminEd', y)

  @overload(float)
  def setYmax(self, y: float) -> None:
    """
    Calls Qt's 'void QQuickPinch::setYmax(qreal y)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#setYmax

    Parameters
    ----------

    y : float
      Passed on as it is.
    """
    #  void QQuickPinch::setYmax(qreal y)
    self.uglySide.call('ritual_ZN11QQuickPinch7setYmaxEd', y)

  @overload(bool)
  def setActive(self, a: bool) -> None:
    """
    Calls Qt's 'void QQuickPinch::setActive(bool a)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#setActive

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void QQuickPinch::setActive(bool a)
    self.uglySide.call('ritual_ZN11QQuickPinch9setActiveEb', a)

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
    Notes what was given, for Qt's 'QQuickPinch::QQuickPinch()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#QQuickPinch
    """
    #  QQuickPinch::QQuickPinch()
    self._noteCreation(QQuickPinch, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QQuickPinchC1Ev',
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

  def resetTarget(self) -> None:
    """
    Calls Qt's 'void QQuickPinch::resetTarget()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#resetTarget
    """
    #  void QQuickPinch::resetTarget()
    self.uglySide.call('ritual_ZN11QQuickPinch11resetTargetEv')

  def targetChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPinch::targetChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#targetChanged
    """
    #  void QQuickPinch::targetChanged()
    self.uglySide.call('ritual_ZN11QQuickPinch13targetChangedEv')

  def minimumScaleChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPinch::minimumScaleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpinch.html#minimumScaleChanged
    """
    #  void QQuickPinch::minimumScaleChanged()
    self.uglySide.call('ritual_ZN11QQuickPinch19minimumScaleChangedEv')

  def maximumScaleChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPinch::maximumScaleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpinch.html#maximumScaleChanged
    """
    #  void QQuickPinch::maximumScaleChanged()
    self.uglySide.call('ritual_ZN11QQuickPinch19maximumScaleChangedEv')

  def minimumRotationChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPinch::minimumRotationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpinch.html#minimumRotationChanged
    """
    #  void QQuickPinch::minimumRotationChanged()
    self.uglySide.call('ritual_ZN11QQuickPinch22minimumRotationChangedEv')

  def maximumRotationChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPinch::maximumRotationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpinch.html#maximumRotationChanged
    """
    #  void QQuickPinch::maximumRotationChanged()
    self.uglySide.call('ritual_ZN11QQuickPinch22maximumRotationChangedEv')

  def dragAxisChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPinch::dragAxisChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#dragAxisChanged
    """
    #  void QQuickPinch::dragAxisChanged()
    self.uglySide.call('ritual_ZN11QQuickPinch15dragAxisChangedEv')

  def minimumXChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPinch::minimumXChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#minimumXChanged
    """
    #  void QQuickPinch::minimumXChanged()
    self.uglySide.call('ritual_ZN11QQuickPinch15minimumXChangedEv')

  def maximumXChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPinch::maximumXChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#maximumXChanged
    """
    #  void QQuickPinch::maximumXChanged()
    self.uglySide.call('ritual_ZN11QQuickPinch15maximumXChangedEv')

  def minimumYChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPinch::minimumYChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#minimumYChanged
    """
    #  void QQuickPinch::minimumYChanged()
    self.uglySide.call('ritual_ZN11QQuickPinch15minimumYChangedEv')

  def maximumYChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPinch::maximumYChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#maximumYChanged
    """
    #  void QQuickPinch::maximumYChanged()
    self.uglySide.call('ritual_ZN11QQuickPinch15maximumYChangedEv')

  def activeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPinch::activeChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinch.html#activeChanged
    """
    #  void QQuickPinch::activeChanged()
    self.uglySide.call('ritual_ZN11QQuickPinch13activeChangedEv')
