"""
QQuickStyleItemScrollViewCorner binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemscrollviewcorner_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickStyleItemScrollViewCorner to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QQuickStyleItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QPainter
  from . import StyleItemGeometry
  from ..QtWidgets import QStyleOptionSlider
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QStyleOptionSlider = WAIT['QStyleOptionSlider']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickStyleItemScrollViewCorner(QQuickStyleItem):
  """
  The cute side of Qt's QQuickStyleItemScrollViewCorner: a plain Python
  object standing in front of one C++ QQuickStyleItemScrollViewCorner.

  It is built on the cute 'QQuickStyleItem', as Qt's
  QQuickStyleItemScrollViewCorner is built on Qt's QQuickStyleItem, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickStyleItemScrollViewCorner that has a ritual
  and that Python can call so far, 5 names in all: 'metaObject', 'tr',
  'paintEvent', 'calculateGeometry', 'initStyleOption'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickStyleItemScrollViewCorner::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QQuickStyleItemScrollViewCorner::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickStyleItemScrollViewCorner is created at the first use, not
    by 'QQuickStyleItemScrollViewCorner(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickStyleItemScrollViewCorner.
  - Qt tells when it has removed the C++ QQuickStyleItemScrollViewCorner.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QQuickStyleItemScrollViewCorner::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemscrollviewcorner.html#tr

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
    #  QString QQuickStyleItemScrollViewCorner::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN31QQuickStyleItemScrollViewCorner2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStyleItemScrollViewCorner'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQuickStyleItemScrollViewCorner::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemscrollviewcorner.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickStyleItemScrollViewCorner::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QQuickStyleItemScrollViewCorner10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's
    'QQuickStyleItemScrollViewCorner::QQuickStyleItemScrollViewCorner()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemscrollviewcorner.html
    """
    #  QQuickStyleItemScrollViewCorner::QQuickStyleItemScrollViewCorner()
    self._noteCreation(
        QQuickStyleItemScrollViewCorner, lambda: Rituals.callFrom(
            'QtQuickNativeStyle',
            'ritual_ZN31QQuickStyleItemScrollViewCornerC1Ev',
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

  @overload(QPainter)
  @overload(NoneType)
  def paintEvent(self, painter: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QQuickStyleItemScrollViewCorner::paintEvent(QPainter
    *painter) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemscrollviewcorner.html#paintEvent

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStyleItemScrollViewCorner::paintEvent(QPainter *painter)
    #      const
    ritual = (
        'ritual_ZNK31QQuickStyleItemScrollViewCorner10paintEventEP8QPainter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK31QQuickStyleItemScrollViewCorner10paintEventEP8QP'
          'ainter')
    self.uglySide.call(ritual, self._addressOf(painter))

  def calculateGeometry(self) -> StyleItemGeometry:
    """
    Calls Qt's 'StyleItemGeometry
    QQuickStyleItemScrollViewCorner::calculateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemscrollviewcorner.html

    Returns
    -------

    StyleItemGeometry
      A new cute StyleItemGeometry around the copy Qt gave back. Python owns
      it.
    """
    #  StyleItemGeometry QQuickStyleItemScrollViewCorner::calculateGeometry()
    ritual = (
        'ritual_ZN31QQuickStyleItemScrollViewCorner17calculateGeometryEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN31QQuickStyleItemScrollViewCorner17calculateGeometr'
          'yEv')
    address = self.uglySide.call(ritual)
    from . import StyleItemGeometry
    return StyleItemGeometry._cuteOwning(address)

  @overload(QStyleOptionSlider)
  def initStyleOption(self, styleOption: QStyleOptionSlider) -> None:
    """
    Calls Qt's 'void
    QQuickStyleItemScrollViewCorner::initStyleOption(QStyleOptionSlider
    &styleOption) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemscrollviewcorner.html

    Parameters
    ----------

    styleOption : QStyleOptionSlider
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickStyleItemScrollViewCorner::initStyleOption(
    #      QStyleOptionSlider &styleOption) const
    self.uglySide.call(
        'ritual_ZNK31QQuickStyleItemScrollViewCorner15initStyleOptionERN4QQ'
        'C218QStyleOptionSliderE',
        self._addressOf(styleOption),
    )
