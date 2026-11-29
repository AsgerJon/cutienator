"""
QQuickShapeTrim binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickShapeTrim to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShapeTrim(QObject):
  """
  The cute side of Qt's QQuickShapeTrim: a plain Python object standing in
  front of one C++ QQuickShapeTrim.

  It is built on the cute 'QObject', as Qt's QQuickShapeTrim is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickShapeTrim that has a ritual and that Python
  can call so far, 11 names in all: 'metaObject', 'tr', 'start', 'setStart',
  'end', 'setEnd', 'offset', 'setOffset', 'startChanged', 'endChanged',
  'offsetChanged'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickShapeTrim::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickShapeTrim::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickShapeTrim::qt_qmlMarker_anonymous()': one of Qt's own
    inner workings.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickShapeTrim is created at the first use, not by
    'QQuickShapeTrim(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickShapeTrim.
  - Qt tells when it has removed the C++ QQuickShapeTrim. Every call on the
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
    Calls Qt's 'QString QQuickShapeTrim::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#tr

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
    #  QString QQuickShapeTrim::tr(const char *s, const char *c, int n)
    return Rituals.call(
        'ritual_ZN15QQuickShapeTrim2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeTrim'

  #  What C++ makes a QQuickShapeTrim of, unasked, where a QQuickShapeTrim is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQuickShapeTrim is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickShapeTrim::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickShapeTrim::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QQuickShapeTrim10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def start(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeTrim::start() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#start
    """
    #  qreal QQuickShapeTrim::start() const
    return self.uglySide.call('ritual_ZNK15QQuickShapeTrim5startEv')

  def end(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeTrim::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#end
    """
    #  qreal QQuickShapeTrim::end() const
    return self.uglySide.call('ritual_ZNK15QQuickShapeTrim3endEv')

  def offset(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapeTrim::offset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#offset
    """
    #  qreal QQuickShapeTrim::offset() const
    return self.uglySide.call('ritual_ZNK15QQuickShapeTrim6offsetEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setStart(self, t: float) -> None:
    """
    Calls Qt's 'void QQuickShapeTrim::setStart(qreal t)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#setStart

    Parameters
    ----------

    t : float
      Passed on as it is.
    """
    #  void QQuickShapeTrim::setStart(qreal t)
    self.uglySide.call('ritual_ZN15QQuickShapeTrim8setStartEd', t)

  @overload(float)
  def setEnd(self, t: float) -> None:
    """
    Calls Qt's 'void QQuickShapeTrim::setEnd(qreal t)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#setEnd

    Parameters
    ----------

    t : float
      Passed on as it is.
    """
    #  void QQuickShapeTrim::setEnd(qreal t)
    self.uglySide.call('ritual_ZN15QQuickShapeTrim6setEndEd', t)

  @overload(float)
  def setOffset(self, t: float) -> None:
    """
    Calls Qt's 'void QQuickShapeTrim::setOffset(qreal t)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#setOffset

    Parameters
    ----------

    t : float
      Passed on as it is.
    """
    #  void QQuickShapeTrim::setOffset(qreal t)
    self.uglySide.call('ritual_ZN15QQuickShapeTrim9setOffsetEd', t)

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
    Notes what was given, for Qt's 'QQuickShapeTrim::QQuickShapeTrim(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapetrim.html#QQuickShapeTrim

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickShapeTrim::QQuickShapeTrim(QObject *parent)
    self._noteCreation(QQuickShapeTrim, lambda: Rituals.call(
        'ritual_ZN15QQuickShapeTrimC1EP7QObject',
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

  def startChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeTrim::startChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#startChanged
    """
    #  void QQuickShapeTrim::startChanged()
    self.uglySide.call('ritual_ZN15QQuickShapeTrim12startChangedEv')

  def endChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeTrim::endChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#endChanged
    """
    #  void QQuickShapeTrim::endChanged()
    self.uglySide.call('ritual_ZN15QQuickShapeTrim10endChangedEv')

  def offsetChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapeTrim::offsetChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapetrim.html#offsetChanged
    """
    #  void QQuickShapeTrim::offsetChanged()
    self.uglySide.call('ritual_ZN15QQuickShapeTrim13offsetChangedEv')
