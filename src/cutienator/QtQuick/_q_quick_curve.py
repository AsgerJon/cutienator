"""
QQuickCurve binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickCurve to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QQuickPathElement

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


class QQuickCurve(QQuickPathElement):
  """
  The cute side of Qt's QQuickCurve: a plain Python object standing in front
  of one C++ QQuickCurve.

  It is built on the cute 'QQuickPathElement', as Qt's QQuickCurve is built
  on Qt's QQuickPathElement, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickCurve that has a ritual and that Python can
  call so far, 19 names in all: 'metaObject', 'tr', 'x', 'setX', 'hasX', 'y',
  'setY', 'hasY', 'relativeX', 'setRelativeX', 'hasRelativeX', 'relativeY',
  'setRelativeY', 'hasRelativeY', 'addToPath', 'xChanged', 'yChanged',
  'relativeXChanged', 'relativeYChanged'. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickCurve::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQuickCurve::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickCurve::qt_qmlMarker_anonymous()': one of Qt's own inner
    workings.
  - Qt's 'QDebug operator<<(QDebug debug, const QQuickCurve *curve)': an
    operator between other classes, written inside this one.

  What has no ritual
  ------------------

  2 of the 26 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickCurve is created at the first use, not by
    'QQuickCurve(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickCurve.
  - Qt tells when it has removed the C++ QQuickCurve. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickCurve, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickCurve::QmlIsAnonymous' of Qt, with the 1 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    yes = Kee[int](1)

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
    Calls Qt's 'QString QQuickCurve::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#tr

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
    #  QString QQuickCurve::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QQuickCurve2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickCurve'
  #  The signals Qt declares in QQuickCurve, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = (
      'xChanged', 'yChanged', 'relativeXChanged', 'relativeYChanged',
  )

  #  What C++ makes a QQuickCurve of, unasked, where a QQuickCurve is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QQuickCurve is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  The functions Qt calls itself that QQuickCurve is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'addToPath': (
          ('_ZN11QQuickCurve9addToPathER12QPainterPathRK14QQuickPathData',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainterPath'),
               ('address', 'value', 'QtQuick:QQuickPathData'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickCurve::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickCurve::metaObject() const
    address = self.uglySide.call('ritual_ZNK11QQuickCurve10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def x(self) -> float:
    """
    Calls Qt's 'qreal QQuickCurve::x() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#x
    """
    #  qreal QQuickCurve::x() const
    return self.uglySide.call('ritual_ZNK11QQuickCurve1xEv')

  def y(self) -> float:
    """
    Calls Qt's 'qreal QQuickCurve::y() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#y
    """
    #  qreal QQuickCurve::y() const
    return self.uglySide.call('ritual_ZNK11QQuickCurve1yEv')

  def relativeX(self) -> float:
    """
    Calls Qt's 'qreal QQuickCurve::relativeX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#relativeX
    """
    #  qreal QQuickCurve::relativeX() const
    return self.uglySide.call('ritual_ZNK11QQuickCurve9relativeXEv')

  def relativeY(self) -> float:
    """
    Calls Qt's 'qreal QQuickCurve::relativeY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#relativeY
    """
    #  qreal QQuickCurve::relativeY() const
    return self.uglySide.call('ritual_ZNK11QQuickCurve9relativeYEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setX(self, x: float) -> None:
    """
    Calls Qt's 'void QQuickCurve::setX(qreal x)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#setX

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  void QQuickCurve::setX(qreal x)
    self.uglySide.call('ritual_ZN11QQuickCurve4setXEd', x)

  @overload(float)
  def setY(self, y: float) -> None:
    """
    Calls Qt's 'void QQuickCurve::setY(qreal y)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#setY

    Parameters
    ----------

    y : float
      Passed on as it is.
    """
    #  void QQuickCurve::setY(qreal y)
    self.uglySide.call('ritual_ZN11QQuickCurve4setYEd', y)

  @overload(float)
  def setRelativeX(self, x: float) -> None:
    """
    Calls Qt's 'void QQuickCurve::setRelativeX(qreal x)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#setRelativeX

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  void QQuickCurve::setRelativeX(qreal x)
    self.uglySide.call('ritual_ZN11QQuickCurve12setRelativeXEd', x)

  @overload(float)
  def setRelativeY(self, y: float) -> None:
    """
    Calls Qt's 'void QQuickCurve::setRelativeY(qreal y)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#setRelativeY

    Parameters
    ----------

    y : float
      Passed on as it is.
    """
    #  void QQuickCurve::setRelativeY(qreal y)
    self.uglySide.call('ritual_ZN11QQuickCurve12setRelativeYEd', y)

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
    Notes what was given, for Qt's 'QQuickCurve::QQuickCurve(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#QQuickCurve

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickCurve::QQuickCurve(QObject *parent)
    self._noteCreation(QQuickCurve, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QQuickCurveC1EP7QObject',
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

  def hasX(self) -> bool:
    """
    Calls Qt's 'bool QQuickCurve::hasX()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#hasX
    """
    #  bool QQuickCurve::hasX()
    return self.uglySide.call('ritual_ZN11QQuickCurve4hasXEv')

  def hasY(self) -> bool:
    """
    Calls Qt's 'bool QQuickCurve::hasY()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#hasY
    """
    #  bool QQuickCurve::hasY()
    return self.uglySide.call('ritual_ZN11QQuickCurve4hasYEv')

  def hasRelativeX(self) -> bool:
    """
    Calls Qt's 'bool QQuickCurve::hasRelativeX()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#hasRelativeX
    """
    #  bool QQuickCurve::hasRelativeX()
    return self.uglySide.call('ritual_ZN11QQuickCurve12hasRelativeXEv')

  def hasRelativeY(self) -> bool:
    """
    Calls Qt's 'bool QQuickCurve::hasRelativeY()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#hasRelativeY
    """
    #  bool QQuickCurve::hasRelativeY()
    return self.uglySide.call('ritual_ZN11QQuickCurve12hasRelativeYEv')

  @overload(QPainterPath, QQuickPathData)
  def addToPath(self, path: QPainterPath, data: QQuickPathData) -> None:
    """
    Calls Qt's 'void QQuickCurve::addToPath(QPainterPath &a0, const
    QQuickPathData &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#addToPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QQuickPathData
      Passed on as a value: Qt reads the C++ QQuickPathData, which stays
      Python's own.
    """
    #  void QQuickCurve::addToPath(QPainterPath &a0, const QQuickPathData
    #      &a1)
    ritual = (
        'ritual_ZN11QQuickCurve9addToPathER12QPainterPathRK14QQuickPathData')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QQuickCurve9addToPathER12QPainterPathRK14QQuickPa'
          'thData')
    self.uglySide.call(ritual, self._addressOf(path), self._valueOf(data))

  def xChanged(self) -> None:
    """
    Calls Qt's 'void QQuickCurve::xChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#xChanged
    """
    #  void QQuickCurve::xChanged()
    self.uglySide.call('ritual_ZN11QQuickCurve8xChangedEv')

  def yChanged(self) -> None:
    """
    Calls Qt's 'void QQuickCurve::yChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#yChanged
    """
    #  void QQuickCurve::yChanged()
    self.uglySide.call('ritual_ZN11QQuickCurve8yChangedEv')

  def relativeXChanged(self) -> None:
    """
    Calls Qt's 'void QQuickCurve::relativeXChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#relativeXChanged
    """
    #  void QQuickCurve::relativeXChanged()
    self.uglySide.call('ritual_ZN11QQuickCurve16relativeXChangedEv')

  def relativeYChanged(self) -> None:
    """
    Calls Qt's 'void QQuickCurve::relativeYChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcurve.html#relativeYChanged
    """
    #  void QQuickCurve::relativeYChanged()
    self.uglySide.call('ritual_ZN11QQuickCurve16relativeYChangedEv')


#  Qt's 'QList<QQuickCurve *>': the list of QQuickCurve, which
#  'QList[QQuickCurve]' gives. It is made here, so that there is one as soon
#  as there can be a QQuickCurve.
QList.createSpecialization(
    QQuickCurve, 'address',
    make='ritual_list_make_QQuickCurve_ptr',
    add='ritual_list_add_QQuickCurve_ptr',
    size='ritual_list_size_QQuickCurve_ptr',
    at='ritual_list_at_QQuickCurve_ptr',
    drop='ritual_list_drop_QQuickCurve_ptr',
)
