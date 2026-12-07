"""
QQuickPath binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickPath to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject, QStringList
from ..QtQml import QQmlParserStatus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QMetaObject, QPointF, QSizeF
  from ..QtGui import QPainterPath
  from . import QQuickCachedBezier, QQuickPathElement, QQuickPathPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainterPath = WAIT['QPainterPath']
  QPointF = WAIT['QPointF']
  QQuickCachedBezier = WAIT['QQuickCachedBezier']
  QQuickPathElement = WAIT['QQuickPathElement']
  QQuickPathPrivate = WAIT['QQuickPathPrivate']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPath(QObject, QQmlParserStatus):
  """
  The cute side of Qt's QQuickPath: a plain Python object standing in front
  of one C++ QQuickPath.

  It is built on the cute 'QObject', as Qt's QQuickPath is built on Qt's
  QObject, and has everything that class has. It is built on the cute
  'QQmlParserStatus' as well, as Qt's QQuickPath is built on Qt's
  QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPath that has a ritual and that Python can
  call so far, 49 names in all: 'metaObject', 'tr', 'startX', 'setStartX',
  'hasStartX', 'startY', 'setStartY', 'hasStartY', 'isClosed', 'path',
  'setPath', 'attributes', 'attributeAt', 'pointAtPercent',
  'sequentialPointAt', 'invalidateSequentialHistory', 'scale', 'setScale',
  'simplify', 'setSimplify', 'isAsynchronous', 'setAsynchronous',
  'processPath', 'changed', 'startXChanged', 'startYChanged',
  'simplifyChanged', 'scaleChanged', 'asynchronousChanged',
  'componentComplete', 'classBegin', 'disconnectPathElements',
  'connectPathElements', 'gatherAttributes', 'pathElements_at',
  'pathElements_append', 'pathElements_count', 'pathElements_clear',
  'pathElements_replace', 'pathElements_removeLast', 'doProcessPath',
  'interpolate', 'endpoint', 'createPointCache', 'forwardsPointAt',
  'backwardsPointAt', 'd_func', 'createPath', 'createShapePath'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickPath::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQuickPath::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickPath::~QQuickPath()': the destructor: Python never removes a
    C++ QQuickPath.
  - Qt's 'QQmlListProperty<QQuickPathElement> QQuickPath::pathElements()':
    gives a type Python has no way to take yet.
  - Qt's 'const QQuickPathPrivate *QQuickPath::d_func() const': takes in
    Python what 'QQuickPathPrivate *QQuickPath::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 63 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQuickPath is created at the first use, not by 'QQuickPath(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPath.
  - Qt tells when it has removed the C++ QQuickPath. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's QQuickPath that has no cute function yet,
    'pathElements', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  - Qt's QQuickPath has static functions beside functions of the object at
    'sequentialPointAt', 'interpolate', 'endpoint'. Through an object, as in
    C++, a call only a static function takes is handed to it, through the
    class.
  """

  #  The classes Qt writes inside QQuickPath, each a class in here as in C++.

  class AttributePoint(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickPath::AttributePoint: a plain Python object
    standing in front of one C++ QQuickPath::AttributePoint.

    C++ hands a QQuickPath::AttributePoint around as a copy, so every C++
    QQuickPath::AttributePoint behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuickPath::AttributePoint yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickPath::AttributePoint that Python can read are attributes, 3 in all:
    'percent', 'scale', 'origpercent'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'AttributePoint &QQuickPath::AttributePoint::operator=(const
      AttributePoint &other)': assignment: Python binds a name and has no
      operator for it.
    - Qt's 'QQuickPath::AttributePoint::~AttributePoint()': the destructor:
      Python removes its C++ QQuickPath::AttributePoint by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQuickPath::AttributePoint is created at the first use, not by
      'QQuickPath::AttributePoint(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickPath::AttributePoint back gives a copy the
      ritual made for Python, in a new cute QQuickPath::AttributePoint.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickPath::AttributePoint'

    #  Qt's '~QQuickPath::AttributePoint()'. Naming it makes this a value
    #  class: Python owns every C++ QQuickPath::AttributePoint behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QQuickPath14AttributePointD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickPath::AttributePoint, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    percent = Field()
    scale = Field()
    origpercent = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @percent.GET
    def _getPercent(self) -> float:
      """
      Reads Qt's data member 'qreal QQuickPath::AttributePoint::percent'.
      """
      #  reads the data member qreal QQuickPath::AttributePoint::percent
      return self.uglySide.call(
          'ritual_get_10QQuickPath14AttributePoint7percent',
      )

    @scale.GET
    def _getScale(self) -> float:
      """
      Reads Qt's data member 'qreal QQuickPath::AttributePoint::scale'.
      """
      #  reads the data member qreal QQuickPath::AttributePoint::scale
      return self.uglySide.call(
          'ritual_get_10QQuickPath14AttributePoint5scale',
      )

    @origpercent.GET
    def _getOrigpercent(self) -> float:
      """
      Reads Qt's data member 'qreal QQuickPath::AttributePoint::origpercent'.
      """
      #  reads the data member qreal QQuickPath::AttributePoint::origpercent
      return self.uglySide.call(
          'ritual_get_10QQuickPath14AttributePoint11origpercent',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @percent.SET
    def _setPercent(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QQuickPath::AttributePoint::percent'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('percent', value, int, float)
      #  writes the data member qreal QQuickPath::AttributePoint::percent
      self.uglySide.call(
          'ritual_set_10QQuickPath14AttributePoint7percent', value,
      )

    @scale.SET
    def _setScale(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QQuickPath::AttributePoint::scale'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('scale', value, int, float)
      #  writes the data member qreal QQuickPath::AttributePoint::scale
      self.uglySide.call(
          'ritual_set_10QQuickPath14AttributePoint5scale', value,
      )

    @origpercent.SET
    def _setOrigpercent(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickPath::AttributePoint::origpercent'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('origpercent', value, int, float)
      #  writes the data member qreal QQuickPath::AttributePoint::origpercent
      self.uglySide.call(
          'ritual_set_10QQuickPath14AttributePoint11origpercent', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AttributePoint:
      """
      Gives a new QQuickPath::AttributePoint made by Qt's copy constructor: a
      C++ QQuickPath::AttributePoint of its own, which Python owns, holding
      what this one holds.
      """
      return QQuickPath.AttributePoint(self)

    def __deepcopy__(self, memo: dict) -> AttributePoint:
      """As '__copy__': C++ copies a QQuickPath::AttributePoint whole."""
      return QQuickPath.AttributePoint(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickPath::AttributePoint::AttributePoint()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickpath-attributepoint.html#AttributePoint
      """
      #  QQuickPath::AttributePoint::AttributePoint()
      self._noteCreation(QQuickPath.AttributePoint, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN10QQuickPath14AttributePointC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQuickPath.AttributePoint) -> None:
      """
      Notes what was given, for Qt's
      'QQuickPath::AttributePoint::AttributePoint(const AttributePoint
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickpath-attributepoint.html#AttributePoint

      Parameters
      ----------

      other : QQuickPath.AttributePoint
        Passed on as a value: Qt reads the C++ QQuickPath::AttributePoint,
        which stays Python's own.
      """
      #  QQuickPath::AttributePoint::AttributePoint(const AttributePoint
      #      &other)
      self._noteCreation(QQuickPath.AttributePoint, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN10QQuickPath14AttributePointC1ERKS0_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QQuickPath::AttributePoint>': the list of
  #  QQuickPath::AttributePoint, which 'QList[AttributePoint]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QQuickPath::AttributePoint.
  QList.createSpecialization(
      AttributePoint, 'value',
      make='ritual_list_make_QQuickPath__AttributePoint',
      add='ritual_list_add_QQuickPath__AttributePoint',
      size='ritual_list_size_QQuickPath__AttributePoint',
      at='ritual_list_at_QQuickPath__AttributePoint',
      drop='ritual_list_drop_QQuickPath__AttributePoint',
  )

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
    Calls Qt's 'QString QQuickPath::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#tr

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
    #  QString QQuickPath::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN10QQuickPath2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def pathElements_at(
      property: Optional[int],
      index: int,
  ) -> Optional[QQuickPathElement]:
    """
    Calls Qt's 'QQuickPathElement
    *QQuickPath::pathElements_at(QQmlListProperty<QQuickPathElement> *a0,
    qsizetype a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#pathElements_at

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQuickPathElement>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickPathElement]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPathElement
    #      *QQuickPath::pathElements_at(QQmlListProperty<QQuickPathElement>
    #      *a0, qsizetype a1)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN10QQuickPath15pathElements_atEP16QQmlListPropertyI17QQuic'
        'kPathElementEx',
        property, index,
    )
    from . import QQuickPathElement
    return QQuickPathElement._cuteAt(address)

  @staticmethod
  @overload(int, QQuickPathElement)
  @overload(int, NoneType)
  @overload(NoneType, QQuickPathElement)
  @overload(NoneType, NoneType)
  def pathElements_append(
      property: Optional[int],
      pathElement: Optional[QQuickPathElement],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickPath::pathElements_append(QQmlListProperty<QQuickPathElement> *a0,
    QQuickPathElement *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpath.html#pathElements_append

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQuickPathElement>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    pathElement : Optional[QQuickPathElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPath::pathElements_append(
    #      QQmlListProperty<QQuickPathElement> *a0, QQuickPathElement *a1)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN10QQuickPath19pathElements_appendEP16QQmlListPropertyI17Q'
        'QuickPathElementEPS1_',
        property, CuteMixin._addressOf(pathElement),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def pathElements_count(property: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickPath::pathElements_count(QQmlListProperty<QQuickPathElement> *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#pathElements_count

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQuickPathElement>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype
    #      QQuickPath::pathElements_count(QQmlListProperty<QQuickPathElement>
    #      *a0)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN10QQuickPath18pathElements_countEP16QQmlListPropertyI17QQ'
        'uickPathElementE',
        property,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def pathElements_clear(property: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickPath::pathElements_clear(QQmlListProperty<QQuickPathElement> *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#pathElements_clear

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQuickPathElement>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void
    #      QQuickPath::pathElements_clear(QQmlListProperty<QQuickPathElement>
    #      *a0)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN10QQuickPath18pathElements_clearEP16QQmlListPropertyI17QQ'
        'uickPathElementE',
        property,
    )

  @staticmethod
  @overload(int, int, QQuickPathElement)
  @overload(int, int, NoneType)
  @overload(NoneType, int, QQuickPathElement)
  @overload(NoneType, int, NoneType)
  def pathElements_replace(
      property: Optional[int],
      position: int,
      pathElement: Optional[QQuickPathElement],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickPath::pathElements_replace(QQmlListProperty<QQuickPathElement> *a0,
    qsizetype a1, QQuickPathElement *a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpath.html#pathElements_replace

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQuickPathElement>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    position : int
      Passed on as it is.

    pathElement : Optional[QQuickPathElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPath::pathElements_replace(
    #      QQmlListProperty<QQuickPathElement> *a0, qsizetype a1,
    #      QQuickPathElement *a2)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN10QQuickPath20pathElements_replaceEP16QQmlListPropertyI17'
        'QQuickPathElementExPS1_',
        property, position, CuteMixin._addressOf(pathElement),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def pathElements_removeLast(property: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickPath::pathElements_removeLast(QQmlListProperty<QQuickPathElement>
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpath.html#pathElements_removeLast

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQuickPathElement>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuickPath::pathElements_removeLast(
    #      QQmlListProperty<QQuickPathElement> *a0)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN10QQuickPath23pathElements_removeLastEP16QQmlListProperty'
        'I17QQuickPathElementE',
        property,
    )

  @staticmethod
  @overload(
      QPainterPath, float, QList[AttributePoint], QQuickCachedBezier, float,
  )
  def forwardsPointAt(
      path: QPainterPath,
      pathLength: float,
      attributePoints: QList[AttributePoint],
      prevBez: QQuickCachedBezier,
      p: float,
  ) -> Tuple[QPointF, float]:
    """
    Calls Qt's 'QPointF QQuickPath::forwardsPointAt(const QPainterPath &path,
    const qreal &pathLength, const QList<AttributePoint> &attributePoints,
    QQuickCachedBezier &prevBez, qreal p, qreal *angle)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#forwardsPointAt

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    pathLength : float
      Passed on as it is.

    attributePoints : QList[AttributePoint]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    prevBez : QQuickCachedBezier
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    p : float
      Passed on as it is.

    Returns
    -------

    Tuple[QPointF, float]
      A new cute QPointF around the copy Qt gave back. Python owns it. Then
      what Qt left in 'angle'.
    """
    #  QPointF QQuickPath::forwardsPointAt(const QPainterPath &path, const
    #      qreal &pathLength, const QList<AttributePoint> &attributePoints,
    #      QQuickCachedBezier &prevBez, qreal p, qreal *angle)
    angle = ctypes.c_double()
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN10QQuickPath15forwardsPointAtERK12QPainterPathRKdRK5QList'
        'INS_14AttributePointEER18QQuickCachedBezierdPd',
        CuteMixin._valueOf(path), pathLength,
        CuteMixin._valueOf(attributePoints), CuteMixin._addressOf(prevBez),
        p, ctypes.addressof(angle),
    )
    from ..QtCore import QPointF
    given = QPointF._cuteOwning(address)
    return given, angle.value

  @staticmethod
  @overload(
      QPainterPath, float, QList[AttributePoint], QQuickCachedBezier, float,
  )
  def backwardsPointAt(
      path: QPainterPath,
      pathLength: float,
      attributePoints: QList[AttributePoint],
      prevBez: QQuickCachedBezier,
      p: float,
  ) -> Tuple[QPointF, float]:
    """
    Calls Qt's 'QPointF QQuickPath::backwardsPointAt(const QPainterPath
    &path, const qreal &pathLength, const QList<AttributePoint>
    &attributePoints, QQuickCachedBezier &prevBez, qreal p, qreal *angle)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#backwardsPointAt

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    pathLength : float
      Passed on as it is.

    attributePoints : QList[AttributePoint]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    prevBez : QQuickCachedBezier
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    p : float
      Passed on as it is.

    Returns
    -------

    Tuple[QPointF, float]
      A new cute QPointF around the copy Qt gave back. Python owns it. Then
      what Qt left in 'angle'.
    """
    #  QPointF QQuickPath::backwardsPointAt(const QPainterPath &path, const
    #      qreal &pathLength, const QList<AttributePoint> &attributePoints,
    #      QQuickCachedBezier &prevBez, qreal p, qreal *angle)
    angle = ctypes.c_double()
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN10QQuickPath16backwardsPointAtERK12QPainterPathRKdRK5QLis'
        'tINS_14AttributePointEER18QQuickCachedBezierdPd',
        CuteMixin._valueOf(path), pathLength,
        CuteMixin._valueOf(attributePoints), CuteMixin._addressOf(prevBez),
        p, ctypes.addressof(angle),
    )
    from ..QtCore import QPointF
    given = QPointF._cuteOwning(address)
    return given, angle.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPath'
  #  The signals Qt declares in QQuickPath, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = (
      'changed', 'startXChanged', 'startYChanged', 'simplifyChanged',
      'scaleChanged', 'asynchronousChanged',
  )

  #  Qt's QQuickPath is built on more than one class. The part of a C++
  #  QQuickPath that belongs to a class after the first begins somewhere
  #  inside the object, and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus': 'ritual_cast_QQuickPath_QQmlParserStatus',
  }

  #  What C++ makes a QQuickPath of, unasked, where a QQuickPath is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QQuickPath is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QObject', 'QQuickPathPrivate',)

  #  A C++ QQuickPath Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPath'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickPath::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickPath::metaObject() const
    address = self.uglySide.call('ritual_ZNK10QQuickPath10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def startX(self) -> float:
    """
    Calls Qt's 'qreal QQuickPath::startX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#startX
    """
    #  qreal QQuickPath::startX() const
    return self.uglySide.call('ritual_ZNK10QQuickPath6startXEv')

  def hasStartX(self) -> bool:
    """
    Calls Qt's 'bool QQuickPath::hasStartX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#hasStartX
    """
    #  bool QQuickPath::hasStartX() const
    return self.uglySide.call('ritual_ZNK10QQuickPath9hasStartXEv')

  def startY(self) -> float:
    """
    Calls Qt's 'qreal QQuickPath::startY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#startY
    """
    #  qreal QQuickPath::startY() const
    return self.uglySide.call('ritual_ZNK10QQuickPath6startYEv')

  def hasStartY(self) -> bool:
    """
    Calls Qt's 'bool QQuickPath::hasStartY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#hasStartY
    """
    #  bool QQuickPath::hasStartY() const
    return self.uglySide.call('ritual_ZNK10QQuickPath9hasStartYEv')

  def isClosed(self) -> bool:
    """
    Calls Qt's 'bool QQuickPath::isClosed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#isClosed
    """
    #  bool QQuickPath::isClosed() const
    return self.uglySide.call('ritual_ZNK10QQuickPath8isClosedEv')

  def path(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QQuickPath::path() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#path

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QQuickPath::path() const
    address = self.uglySide.call('ritual_ZNK10QQuickPath4pathEv')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  def attributes(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQuickPath::attributes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#attributes

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQuickPath::attributes() const
    address = self.uglySide.call('ritual_ZNK10QQuickPath10attributesEv')
    return QStringList._cuteOwning(address)

  @overload(str, float)
  def attributeAt(self, name: str, percent: float) -> float:
    """
    Calls Qt's 'qreal QQuickPath::attributeAt(const QString &a0, qreal a1)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#attributeAt

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    percent : float
      Passed on as it is.
    """
    #  qreal QQuickPath::attributeAt(const QString &a0, qreal a1) const
    return self.uglySide.call(
        'ritual_ZNK10QQuickPath11attributeAtERK7QStringd', name, percent,
    )

  @overload(float)
  def pointAtPercent(self, t: float) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickPath::pointAtPercent(qreal t) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#pointAtPercent

    Parameters
    ----------

    t : float
      Passed on as it is.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickPath::pointAtPercent(qreal t) const
    address = self.uglySide.call(
        'ritual_ZNK10QQuickPath14pointAtPercentEd', t,
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(float)
  def sequentialPointAt(self, p: float) -> Tuple[QPointF, float]:
    """
    Calls Qt's 'QPointF QQuickPath::sequentialPointAt(qreal p, qreal *angle)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#sequentialPointAt

    Parameters
    ----------

    p : float
      Passed on as it is.

    Returns
    -------

    Tuple[QPointF, float]
      A new cute QPointF around the copy Qt gave back. Python owns it. Then
      what Qt left in 'angle'.
    """
    #  QPointF QQuickPath::sequentialPointAt(qreal p, qreal *angle) const
    angle = ctypes.c_double()
    address = self.uglySide.call(
        'ritual_ZNK10QQuickPath17sequentialPointAtEdPd',
        p, ctypes.addressof(angle),
    )
    from ..QtCore import QPointF
    given = QPointF._cuteOwning(address)
    return given, angle.value

  @staticmethod
  @overload(
      QPainterPath, float, QList[AttributePoint], QQuickCachedBezier, float,
  )
  def sequentialPointAt(
      path: QPainterPath,
      pathLength: float,
      attributePoints: QList[AttributePoint],
      prevBez: QQuickCachedBezier,
      p: float,
  ) -> Tuple[QPointF, float]:
    """
    Calls Qt's 'QPointF QQuickPath::sequentialPointAt(const QPainterPath
    &path, const qreal &pathLength, const QList<AttributePoint>
    &attributePoints, QQuickCachedBezier &prevBez, qreal p, qreal *angle)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#sequentialPointAt

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    pathLength : float
      Passed on as it is.

    attributePoints : QList[AttributePoint]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    prevBez : QQuickCachedBezier
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    p : float
      Passed on as it is.

    Returns
    -------

    Tuple[QPointF, float]
      A new cute QPointF around the copy Qt gave back. Python owns it. Then
      what Qt left in 'angle'.
    """
    #  QPointF QQuickPath::sequentialPointAt(const QPainterPath &path, const
    #      qreal &pathLength, const QList<AttributePoint> &attributePoints,
    #      QQuickCachedBezier &prevBez, qreal p, qreal *angle)
    angle = ctypes.c_double()
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN10QQuickPath17sequentialPointAtERK12QPainterPathRKdRK5QLi'
        'stINS_14AttributePointEER18QQuickCachedBezierdPd',
        CuteMixin._valueOf(path), pathLength,
        CuteMixin._valueOf(attributePoints), CuteMixin._addressOf(prevBez),
        p, ctypes.addressof(angle),
    )
    from ..QtCore import QPointF
    given = QPointF._cuteOwning(address)
    return given, angle.value

  @overload(
      QPainterPath, float, QList[AttributePoint], QQuickCachedBezier, float,
  )
  def sequentialPointAt(
      self,
      *args: object,
      **kwargs: object,
  ) -> Tuple[QPointF, float]:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QQuickPath.sequentialPointAt(...)',
    which calls Qt's 'static QPointF QQuickPath::sequentialPointAt(const
    QPainterPath &path, const qreal &pathLength, const QList<AttributePoint>
    &attributePoints, QQuickCachedBezier &prevBez, qreal p, qreal *angle)'.
    """
    return QQuickPath.sequentialPointAt(*args, **kwargs)

  def scale(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QQuickPath::scale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#scale

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QQuickPath::scale() const
    address = self.uglySide.call('ritual_ZNK10QQuickPath5scaleEv')
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def simplify(self) -> bool:
    """
    Calls Qt's 'bool QQuickPath::simplify() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#simplify
    """
    #  bool QQuickPath::simplify() const
    return self.uglySide.call('ritual_ZNK10QQuickPath8simplifyEv')

  def isAsynchronous(self) -> bool:
    """
    Calls Qt's 'bool QQuickPath::isAsynchronous() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#isAsynchronous
    """
    #  bool QQuickPath::isAsynchronous() const
    return self.uglySide.call('ritual_ZNK10QQuickPath14isAsynchronousEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setStartX(self, x: float) -> None:
    """
    Calls Qt's 'void QQuickPath::setStartX(qreal x)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#setStartX

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  void QQuickPath::setStartX(qreal x)
    self.uglySide.call('ritual_ZN10QQuickPath9setStartXEd', x)

  @overload(float)
  def setStartY(self, y: float) -> None:
    """
    Calls Qt's 'void QQuickPath::setStartY(qreal y)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#setStartY

    Parameters
    ----------

    y : float
      Passed on as it is.
    """
    #  void QQuickPath::setStartY(qreal y)
    self.uglySide.call('ritual_ZN10QQuickPath9setStartYEd', y)

  @overload(QPainterPath)
  def setPath(self, path: QPainterPath) -> None:
    """
    Calls Qt's 'void QQuickPath::setPath(const QPainterPath &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#setPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  void QQuickPath::setPath(const QPainterPath &path)
    self.uglySide.call(
        'ritual_ZN10QQuickPath7setPathERK12QPainterPath',
        self._valueOf(path),
    )

  @overload(QSizeF)
  def setScale(self, scale: QSizeF) -> None:
    """
    Calls Qt's 'void QQuickPath::setScale(const QSizeF &scale)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#setScale

    Parameters
    ----------

    scale : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QQuickPath::setScale(const QSizeF &scale)
    self.uglySide.call(
        'ritual_ZN10QQuickPath8setScaleERK6QSizeF', self._valueOf(scale),
    )

  @overload(bool)
  def setSimplify(self, s: bool) -> None:
    """
    Calls Qt's 'void QQuickPath::setSimplify(bool s)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#setSimplify

    Parameters
    ----------

    s : bool
      Passed on as it is.
    """
    #  void QQuickPath::setSimplify(bool s)
    self.uglySide.call('ritual_ZN10QQuickPath11setSimplifyEb', s)

  @overload(bool)
  def setAsynchronous(self, a: bool) -> None:
    """
    Calls Qt's 'void QQuickPath::setAsynchronous(bool a)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#setAsynchronous

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void QQuickPath::setAsynchronous(bool a)
    self.uglySide.call('ritual_ZN10QQuickPath15setAsynchronousEb', a)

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
    Notes what was given, for Qt's 'QQuickPath::QQuickPath(QObject *parent)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#QQuickPath

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickPath::QQuickPath(QObject *parent)
    self._noteCreation(QQuickPath, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN10QQuickPathC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QQuickPathPrivate)
  @overload(QQuickPathPrivate, QObject)
  @overload(QQuickPathPrivate, NoneType)
  def __init__(
      self,
      dd: QQuickPathPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QQuickPath::QQuickPath(QQuickPathPrivate
    &dd, QObject *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#QQuickPath

    Parameters
    ----------

    dd : QQuickPathPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickPath::QQuickPath(QQuickPathPrivate &dd, QObject *parent)
    self._noteCreation(QQuickPath, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN10QQuickPathC1ER17QQuickPathPrivateP7QObject',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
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

  def invalidateSequentialHistory(self) -> None:
    """
    Calls Qt's 'void QQuickPath::invalidateSequentialHistory() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpath.html#invalidateSequentialHistory
    """
    #  void QQuickPath::invalidateSequentialHistory() const
    self.uglySide.call(
        'ritual_ZNK10QQuickPath27invalidateSequentialHistoryEv',
    )

  def processPath(self) -> None:
    """
    Calls Qt's 'void QQuickPath::processPath()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#processPath
    """
    #  void QQuickPath::processPath()
    self.uglySide.call('ritual_ZN10QQuickPath11processPathEv')

  def changed(self) -> None:
    """
    Calls Qt's 'void QQuickPath::changed()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#changed
    """
    #  void QQuickPath::changed()
    self.uglySide.call('ritual_ZN10QQuickPath7changedEv')

  def startXChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPath::startXChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#startXChanged
    """
    #  void QQuickPath::startXChanged()
    self.uglySide.call('ritual_ZN10QQuickPath13startXChangedEv')

  def startYChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPath::startYChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#startYChanged
    """
    #  void QQuickPath::startYChanged()
    self.uglySide.call('ritual_ZN10QQuickPath13startYChangedEv')

  def simplifyChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPath::simplifyChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#simplifyChanged
    """
    #  void QQuickPath::simplifyChanged()
    self.uglySide.call('ritual_ZN10QQuickPath15simplifyChangedEv')

  def scaleChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPath::scaleChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#scaleChanged
    """
    #  void QQuickPath::scaleChanged()
    self.uglySide.call('ritual_ZN10QQuickPath12scaleChangedEv')

  def asynchronousChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPath::asynchronousChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpath.html#asynchronousChanged
    """
    #  void QQuickPath::asynchronousChanged()
    self.uglySide.call('ritual_ZN10QQuickPath19asynchronousChangedEv')

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickPath::componentComplete()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#componentComplete
    """
    #  void QQuickPath::componentComplete()
    ritual = 'ritual_ZN10QQuickPath17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QQuickPath17componentCompleteEv'
    self.uglySide.call(ritual)

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQuickPath::classBegin()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#classBegin
    """
    #  void QQuickPath::classBegin()
    ritual = 'ritual_ZN10QQuickPath10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QQuickPath10classBeginEv'
    self.uglySide.call(ritual)

  def disconnectPathElements(self) -> None:
    """
    Calls Qt's 'void QQuickPath::disconnectPathElements()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpath.html#disconnectPathElements
    """
    #  void QQuickPath::disconnectPathElements()
    self.uglySide.call('ritual_ZN10QQuickPath22disconnectPathElementsEv')

  def connectPathElements(self) -> None:
    """
    Calls Qt's 'void QQuickPath::connectPathElements()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpath.html#connectPathElements
    """
    #  void QQuickPath::connectPathElements()
    self.uglySide.call('ritual_ZN10QQuickPath19connectPathElementsEv')

  def gatherAttributes(self) -> None:
    """
    Calls Qt's 'void QQuickPath::gatherAttributes()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#gatherAttributes
    """
    #  void QQuickPath::gatherAttributes()
    self.uglySide.call('ritual_ZN10QQuickPath16gatherAttributesEv')

  def doProcessPath(self) -> None:
    """
    Calls Qt's 'void QQuickPath::doProcessPath()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#doProcessPath
    """
    #  void QQuickPath::doProcessPath()
    self.uglySide.call('ritual_ZN10QQuickPath13doProcessPathEv')

  @overload(int, str, float)
  def interpolate(self, idx: int, name: str, value: float) -> None:
    """
    Calls Qt's 'void QQuickPath::interpolate(int idx, const QString &name,
    qreal value)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#interpolate

    Parameters
    ----------

    idx : int
      Passed on as it is.

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : float
      Passed on as it is.
    """
    #  void QQuickPath::interpolate(int idx, const QString &name, qreal
    #      value)
    self.uglySide.call(
        'ritual_ZN10QQuickPath11interpolateEiRK7QStringd', idx, name, value,
    )

  @staticmethod
  @overload(QList[AttributePoint], int, str, float)
  def interpolate(
      points: QList[AttributePoint],
      idx: int,
      name: str,
      value: float,
  ) -> QList[AttributePoint]:
    """
    Calls Qt's 'void QQuickPath::interpolate(QList<AttributePoint> &points,
    int idx, const QString &name, qreal value)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#interpolate

    Parameters
    ----------

    points : QList[AttributePoint]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    idx : int
      Passed on as it is.

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : float
      Passed on as it is.

    Returns
    -------

    QList[AttributePoint]
      What Qt left in 'points', in that order.
    """
    #  void QQuickPath::interpolate(QList<AttributePoint> &points, int idx,
    #      const QString &name, qreal value)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN10QQuickPath11interpolateER5QListINS_14AttributePointEEiR'
        'K7QStringd',
        CuteMixin._valueOf(points), idx, name, value,
    )
    return points

  @overload(QList[AttributePoint], int, str, float)
  def interpolate(
      self,
      *args: object,
      **kwargs: object,
  ) -> QList[AttributePoint]:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QQuickPath.interpolate(...)', which
    calls Qt's 'static void QQuickPath::interpolate(QList<AttributePoint>
    &points, int idx, const QString &name, qreal value)'.
    """
    return QQuickPath.interpolate(*args, **kwargs)

  @overload(str)
  def endpoint(self, name: str) -> None:
    """
    Calls Qt's 'void QQuickPath::endpoint(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#endpoint

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickPath::endpoint(const QString &name)
    self.uglySide.call('ritual_ZN10QQuickPath8endpointERK7QString', name)

  @staticmethod
  @overload(QList[AttributePoint], str)
  def endpoint(
      attributePoints: QList[AttributePoint],
      name: str,
  ) -> QList[AttributePoint]:
    """
    Calls Qt's 'void QQuickPath::endpoint(QList<AttributePoint>
    &attributePoints, const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#endpoint

    Parameters
    ----------

    attributePoints : QList[AttributePoint]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[AttributePoint]
      What Qt left in 'attributePoints', in that order.
    """
    #  void QQuickPath::endpoint(QList<AttributePoint> &attributePoints,
    #      const QString &name)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN10QQuickPath8endpointER5QListINS_14AttributePointEERK7QSt'
        'ring',
        CuteMixin._valueOf(attributePoints), name,
    )
    return attributePoints

  @overload(QList[AttributePoint], str)
  def endpoint(
      self,
      *args: object,
      **kwargs: object,
  ) -> QList[AttributePoint]:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QQuickPath.endpoint(...)', which
    calls Qt's 'static void QQuickPath::endpoint(QList<AttributePoint>
    &attributePoints, const QString &name)'.
    """
    return QQuickPath.endpoint(*args, **kwargs)

  def createPointCache(self) -> None:
    """
    Calls Qt's 'void QQuickPath::createPointCache() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#createPointCache
    """
    #  void QQuickPath::createPointCache() const
    self.uglySide.call('ritual_ZNK10QQuickPath16createPointCacheEv')

  def d_func(self) -> Optional[QQuickPathPrivate]:
    """
    Calls Qt's 'QQuickPathPrivate *QQuickPath::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#d_func

    Returns
    -------

    Optional[QQuickPathPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPathPrivate *QQuickPath::d_func()
    address = self.uglySide.call('ritual_ZN10QQuickPath6d_funcEv')
    from . import QQuickPathPrivate
    return QQuickPathPrivate._cuteAt(address)

  @overload(QPointF, QPointF, QStringList, float, QList[AttributePoint])
  def createPath(
      self,
      startPoint: QPointF,
      endPoint: QPointF,
      attributes: QStringList,
      pathLength: float,
      attributePoints: QList[AttributePoint],
  ) -> Tuple[QPainterPath, float, QList[AttributePoint], bool]:
    """
    Calls Qt's 'QPainterPath QQuickPath::createPath(const QPointF
    &startPoint, const QPointF &endPoint, const QStringList &attributes,
    qreal &pathLength, QList<AttributePoint> &attributePoints, bool
    *closed)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#createPath

    Parameters
    ----------

    startPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    endPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    attributes : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    pathLength : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    attributePoints : QList[AttributePoint]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    Tuple[QPainterPath, float, QList[AttributePoint], bool]
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
      Then what Qt left in 'pathLength', 'attributePoints' and 'closed'.
    """
    #  QPainterPath QQuickPath::createPath(const QPointF &startPoint, const
    #      QPointF &endPoint, const QStringList &attributes, qreal
    #      &pathLength, QList<AttributePoint> &attributePoints, bool *closed)
    pathLength = ctypes.c_double(pathLength)
    closed = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZN10QQuickPath10createPathERK7QPointFS2_RK5QListI7QStringER'
        'dRS3_INS_14AttributePointEEPb',
        self._valueOf(startPoint, 'QPointF'), self._valueOf(endPoint,
        'QPointF'), self._valueOf(attributes), ctypes.addressof(pathLength),
        self._valueOf(attributePoints), ctypes.addressof(closed),
    )
    from ..QtGui import QPainterPath
    given = QPainterPath._cuteOwning(address)
    return given, pathLength.value, attributePoints, closed.value

  @overload(QPointF, QPointF, float)
  def createShapePath(
      self,
      startPoint: QPointF,
      endPoint: QPointF,
      pathLength: float,
  ) -> Tuple[QPainterPath, float, bool]:
    """
    Calls Qt's 'QPainterPath QQuickPath::createShapePath(const QPointF
    &startPoint, const QPointF &endPoint, qreal &pathLength, bool *closed)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpath.html#createShapePath

    Parameters
    ----------

    startPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    endPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    pathLength : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[QPainterPath, float, bool]
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
      Then what Qt left in 'pathLength' and 'closed'.
    """
    #  QPainterPath QQuickPath::createShapePath(const QPointF &startPoint,
    #      const QPointF &endPoint, qreal &pathLength, bool *closed)
    pathLength = ctypes.c_double(pathLength)
    closed = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZN10QQuickPath15createShapePathERK7QPointFS2_RdPb',
        self._valueOf(startPoint, 'QPointF'), self._valueOf(endPoint,
        'QPointF'), ctypes.addressof(pathLength), ctypes.addressof(closed),
    )
    from ..QtGui import QPainterPath
    given = QPainterPath._cuteOwning(address)
    return given, pathLength.value, closed.value

  @staticmethod
  def pathElements(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickPathElement> QQuickPath::pathElements()':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuickPath.pathElements' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuickPathElement> QQuickPath::pathElements()': "
        "gives a type Python has no way to take yet.")
