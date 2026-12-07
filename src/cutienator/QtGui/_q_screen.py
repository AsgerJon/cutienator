"""
QScreen binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qscreen.h,
#  Qt 6.12.0. Changes made here are lost, save 'nativeInterface', written by
#  hand on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from ..QtCore import QMetaObject, QPoint, QRect, QSize, QSizeF
  from . import QPixmap, QPlatformScreen, QScreenPrivate, QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPlatformScreen = WAIT['QPlatformScreen']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScreen(QObject):
  """
  The cute side of Qt's QScreen: a plain Python object standing in front of
  one C++ QScreen.

  It is built on the cute 'QObject', as Qt's QScreen is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QScreen that has a ritual and that Python can call
  so far, 48 names in all: 'metaObject', 'tr', 'd_func', 'handle', 'name',
  'manufacturer', 'model', 'serialNumber', 'depth', 'size', 'geometry',
  'physicalSize', 'physicalDotsPerInchX', 'physicalDotsPerInchY',
  'physicalDotsPerInch', 'logicalDotsPerInchX', 'logicalDotsPerInchY',
  'logicalDotsPerInch', 'devicePixelRatio', 'availableSize',
  'availableGeometry', 'virtualSiblings', 'virtualSiblingAt', 'virtualSize',
  'virtualGeometry', 'availableVirtualSize', 'availableVirtualGeometry',
  'primaryOrientation', 'orientation', 'nativeOrientation', 'angleBetween',
  'transformBetween', 'mapBetween', 'isPortrait', 'isLandscape',
  'grabWindow', 'refreshRate', 'resolveInterface', 'geometryChanged',
  'availableGeometryChanged', 'physicalSizeChanged',
  'physicalDotsPerInchChanged', 'logicalDotsPerInchChanged',
  'virtualGeometryChanged', 'primaryOrientationChanged',
  'orientationChanged', 'refreshRateChanged', 'nativeInterface'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QScreen::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QScreen::qt_metacall(QMetaObject::Call a0, int a1, void **a2)':
    one of Qt's own inner workings.
  - Qt's 'const QScreenPrivate *QScreen::d_func() const': takes in Python
    what 'QScreenPrivate *QScreen::d_func()' takes.
  - Qt's 'QScreen::~QScreen()': the destructor: Python never removes a C++
    QScreen.

  What has no ritual
  ------------------

  4 of the 57 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QScreen is created at the first use, not by 'QScreen(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScreen.
  - Qt tells when it has removed the C++ QScreen. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's templates choosing a type at the call, 'nativeInterface', are
    written by hand: the type is an argument, as
    'nativeInterface<QNativeInterface::QWaylandScreen>()' is
    'nativeInterface(QNativeInterface.QWaylandScreen)'. It gives the cute
    object of that class standing for Qt's own native interface, or None
    where the screen has none of that class. A class that is no native
    interface Qt declares for a QScreen is refused with 'TypeError', and
    never reaches C++.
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
    Calls Qt's 'QString QScreen::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#tr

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
    #  QString QScreen::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN7QScreen2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScreen'
  #  The signals Qt declares in QScreen, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = (
      'geometryChanged', 'availableGeometryChanged', 'physicalSizeChanged',
      'physicalDotsPerInchChanged', 'logicalDotsPerInchChanged',
      'virtualGeometryChanged', 'primaryOrientationChanged',
      'orientationChanged', 'refreshRateChanged',
  )

  #  A C++ QScreen Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScreen'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QScreen::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QScreen::metaObject() const
    address = self.uglySide.call('ritual_ZNK7QScreen10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def handle(self) -> Optional[QPlatformScreen]:
    """
    Calls Qt's 'QPlatformScreen *QScreen::handle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#handle

    Returns
    -------

    Optional[QPlatformScreen]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformScreen *QScreen::handle() const
    address = self.uglySide.call('ritual_ZNK7QScreen6handleEv')
    from . import QPlatformScreen
    return QPlatformScreen._cuteAt(address)

  def name(self) -> str:
    """
    Calls Qt's 'QString QScreen::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QScreen::name() const
    return self.uglySide.call('ritual_ZNK7QScreen4nameEv')

  def manufacturer(self) -> str:
    """
    Calls Qt's 'QString QScreen::manufacturer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#manufacturer

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QScreen::manufacturer() const
    return self.uglySide.call('ritual_ZNK7QScreen12manufacturerEv')

  def model(self) -> str:
    """
    Calls Qt's 'QString QScreen::model() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#model

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QScreen::model() const
    return self.uglySide.call('ritual_ZNK7QScreen5modelEv')

  def serialNumber(self) -> str:
    """
    Calls Qt's 'QString QScreen::serialNumber() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#serialNumber

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QScreen::serialNumber() const
    return self.uglySide.call('ritual_ZNK7QScreen12serialNumberEv')

  def depth(self) -> int:
    """
    Calls Qt's 'int QScreen::depth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#depth
    """
    #  int QScreen::depth() const
    return self.uglySide.call('ritual_ZNK7QScreen5depthEv')

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QScreen::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QScreen::size() const
    address = self.uglySide.call('ritual_ZNK7QScreen4sizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def geometry(self) -> QRect:
    """
    Calls Qt's 'QRect QScreen::geometry() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#geometry

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QScreen::geometry() const
    address = self.uglySide.call('ritual_ZNK7QScreen8geometryEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def physicalSize(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QScreen::physicalSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#physicalSize

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QScreen::physicalSize() const
    address = self.uglySide.call('ritual_ZNK7QScreen12physicalSizeEv')
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def physicalDotsPerInchX(self) -> float:
    """
    Calls Qt's 'qreal QScreen::physicalDotsPerInchX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#physicalDotsPerInchX
    """
    #  qreal QScreen::physicalDotsPerInchX() const
    return self.uglySide.call('ritual_ZNK7QScreen20physicalDotsPerInchXEv')

  def physicalDotsPerInchY(self) -> float:
    """
    Calls Qt's 'qreal QScreen::physicalDotsPerInchY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#physicalDotsPerInchY
    """
    #  qreal QScreen::physicalDotsPerInchY() const
    return self.uglySide.call('ritual_ZNK7QScreen20physicalDotsPerInchYEv')

  def physicalDotsPerInch(self) -> float:
    """
    Calls Qt's 'qreal QScreen::physicalDotsPerInch() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#physicalDotsPerInch
    """
    #  qreal QScreen::physicalDotsPerInch() const
    return self.uglySide.call('ritual_ZNK7QScreen19physicalDotsPerInchEv')

  def logicalDotsPerInchX(self) -> float:
    """
    Calls Qt's 'qreal QScreen::logicalDotsPerInchX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#logicalDotsPerInchX
    """
    #  qreal QScreen::logicalDotsPerInchX() const
    return self.uglySide.call('ritual_ZNK7QScreen19logicalDotsPerInchXEv')

  def logicalDotsPerInchY(self) -> float:
    """
    Calls Qt's 'qreal QScreen::logicalDotsPerInchY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#logicalDotsPerInchY
    """
    #  qreal QScreen::logicalDotsPerInchY() const
    return self.uglySide.call('ritual_ZNK7QScreen19logicalDotsPerInchYEv')

  def logicalDotsPerInch(self) -> float:
    """
    Calls Qt's 'qreal QScreen::logicalDotsPerInch() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#logicalDotsPerInch
    """
    #  qreal QScreen::logicalDotsPerInch() const
    return self.uglySide.call('ritual_ZNK7QScreen18logicalDotsPerInchEv')

  def devicePixelRatio(self) -> float:
    """
    Calls Qt's 'qreal QScreen::devicePixelRatio() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#devicePixelRatio
    """
    #  qreal QScreen::devicePixelRatio() const
    return self.uglySide.call('ritual_ZNK7QScreen16devicePixelRatioEv')

  def availableSize(self) -> QSize:
    """
    Calls Qt's 'QSize QScreen::availableSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#availableSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QScreen::availableSize() const
    address = self.uglySide.call('ritual_ZNK7QScreen13availableSizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def availableGeometry(self) -> QRect:
    """
    Calls Qt's 'QRect QScreen::availableGeometry() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#availableGeometry

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QScreen::availableGeometry() const
    address = self.uglySide.call('ritual_ZNK7QScreen17availableGeometryEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def virtualSiblings(self) -> QList[QScreen]:
    """
    Calls Qt's 'QList<QScreen *> QScreen::virtualSiblings() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#virtualSiblings

    Returns
    -------

    QList[QScreen]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QScreen *> QScreen::virtualSiblings() const
    address = self.uglySide.call('ritual_ZNK7QScreen15virtualSiblingsEv')
    return QList[QScreen]._cuteOwning(address)

  def virtualSize(self) -> QSize:
    """
    Calls Qt's 'QSize QScreen::virtualSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#virtualSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QScreen::virtualSize() const
    address = self.uglySide.call('ritual_ZNK7QScreen11virtualSizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def virtualGeometry(self) -> QRect:
    """
    Calls Qt's 'QRect QScreen::virtualGeometry() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#virtualGeometry

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QScreen::virtualGeometry() const
    address = self.uglySide.call('ritual_ZNK7QScreen15virtualGeometryEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def availableVirtualSize(self) -> QSize:
    """
    Calls Qt's 'QSize QScreen::availableVirtualSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#availableVirtualSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QScreen::availableVirtualSize() const
    address = self.uglySide.call(
        'ritual_ZNK7QScreen20availableVirtualSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def availableVirtualGeometry(self) -> QRect:
    """
    Calls Qt's 'QRect QScreen::availableVirtualGeometry() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscreen.html#availableVirtualGeometry

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QScreen::availableVirtualGeometry() const
    address = self.uglySide.call(
        'ritual_ZNK7QScreen24availableVirtualGeometryEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def primaryOrientation(self) -> Qt.ScreenOrientation:
    """
    Calls Qt's 'Qt::ScreenOrientation QScreen::primaryOrientation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#primaryOrientation

    Returns
    -------

    Qt.ScreenOrientation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.ScreenOrientation(number)' gives.
    """
    #  Qt::ScreenOrientation QScreen::primaryOrientation() const
    return Qt.ScreenOrientation(self.uglySide.call(
        'ritual_ZNK7QScreen18primaryOrientationEv',
    ))

  def orientation(self) -> Qt.ScreenOrientation:
    """
    Calls Qt's 'Qt::ScreenOrientation QScreen::orientation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#orientation

    Returns
    -------

    Qt.ScreenOrientation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.ScreenOrientation(number)' gives.
    """
    #  Qt::ScreenOrientation QScreen::orientation() const
    return Qt.ScreenOrientation(self.uglySide.call(
        'ritual_ZNK7QScreen11orientationEv',
    ))

  def nativeOrientation(self) -> Qt.ScreenOrientation:
    """
    Calls Qt's 'Qt::ScreenOrientation QScreen::nativeOrientation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#nativeOrientation

    Returns
    -------

    Qt.ScreenOrientation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.ScreenOrientation(number)' gives.
    """
    #  Qt::ScreenOrientation QScreen::nativeOrientation() const
    return Qt.ScreenOrientation(self.uglySide.call(
        'ritual_ZNK7QScreen17nativeOrientationEv',
    ))

  @overload(Qt.ScreenOrientation, Qt.ScreenOrientation)
  def angleBetween(
      self,
      a: Qt.ScreenOrientation,
      b: Qt.ScreenOrientation,
  ) -> int:
    """
    Calls Qt's 'int QScreen::angleBetween(Qt::ScreenOrientation a,
    Qt::ScreenOrientation b) const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#angleBetween

    Parameters
    ----------

    a : Qt.ScreenOrientation
      Passed on as its number.

    b : Qt.ScreenOrientation
      Passed on as its number.
    """
    #  int QScreen::angleBetween(Qt::ScreenOrientation a,
    #      Qt::ScreenOrientation b) const
    return self.uglySide.call(
        'ritual_ZNK7QScreen12angleBetweenEN2Qt17ScreenOrientationES1_',
        a.value, b.value,
    )

  @overload(Qt.ScreenOrientation, Qt.ScreenOrientation, QRect)
  def transformBetween(
      self,
      a: Qt.ScreenOrientation,
      b: Qt.ScreenOrientation,
      target: QRect,
  ) -> QTransform:
    """
    Calls Qt's 'QTransform QScreen::transformBetween(Qt::ScreenOrientation a,
    Qt::ScreenOrientation b, const QRect &target) const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#transformBetween

    Parameters
    ----------

    a : Qt.ScreenOrientation
      Passed on as its number.

    b : Qt.ScreenOrientation
      Passed on as its number.

    target : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QScreen::transformBetween(Qt::ScreenOrientation a,
    #      Qt::ScreenOrientation b, const QRect &target) const
    address = self.uglySide.call(
        'ritual_ZNK7QScreen16transformBetweenEN2Qt17ScreenOrientationES1_RK'
        '5QRect',
        a.value, b.value, self._valueOf(target),
    )
    from . import QTransform
    return QTransform._cuteOwning(address)

  @overload(Qt.ScreenOrientation, Qt.ScreenOrientation, QRect)
  def mapBetween(
      self,
      a: Qt.ScreenOrientation,
      b: Qt.ScreenOrientation,
      rect: QRect,
  ) -> QRect:
    """
    Calls Qt's 'QRect QScreen::mapBetween(Qt::ScreenOrientation a,
    Qt::ScreenOrientation b, const QRect &rect) const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#mapBetween

    Parameters
    ----------

    a : Qt.ScreenOrientation
      Passed on as its number.

    b : Qt.ScreenOrientation
      Passed on as its number.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QScreen::mapBetween(Qt::ScreenOrientation a,
    #      Qt::ScreenOrientation b, const QRect &rect) const
    address = self.uglySide.call(
        'ritual_ZNK7QScreen10mapBetweenEN2Qt17ScreenOrientationES1_RK5QRect',
        a.value, b.value, self._valueOf(rect),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(Qt.ScreenOrientation)
  def isPortrait(self, orientation: Qt.ScreenOrientation) -> bool:
    """
    Calls Qt's 'bool QScreen::isPortrait(Qt::ScreenOrientation orientation)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#isPortrait

    Parameters
    ----------

    orientation : Qt.ScreenOrientation
      Passed on as its number.
    """
    #  bool QScreen::isPortrait(Qt::ScreenOrientation orientation) const
    return self.uglySide.call(
        'ritual_ZNK7QScreen10isPortraitEN2Qt17ScreenOrientationE',
        orientation.value,
    )

  @overload(Qt.ScreenOrientation)
  def isLandscape(self, orientation: Qt.ScreenOrientation) -> bool:
    """
    Calls Qt's 'bool QScreen::isLandscape(Qt::ScreenOrientation orientation)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#isLandscape

    Parameters
    ----------

    orientation : Qt.ScreenOrientation
      Passed on as its number.
    """
    #  bool QScreen::isLandscape(Qt::ScreenOrientation orientation) const
    return self.uglySide.call(
        'ritual_ZNK7QScreen11isLandscapeEN2Qt17ScreenOrientationE',
        orientation.value,
    )

  def refreshRate(self) -> float:
    """
    Calls Qt's 'qreal QScreen::refreshRate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#refreshRate
    """
    #  qreal QScreen::refreshRate() const
    return self.uglySide.call('ritual_ZNK7QScreen11refreshRateEv')

  @overload(str, int)
  @overload(NoneType, int)
  def resolveInterface(
      self,
      name: Optional[str],
      revision: int,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QScreen::resolveInterface(const char *name, int
    revision) const'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#resolveInterface

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    revision : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QScreen::resolveInterface(const char *name, int revision) const
    return self.uglySide.call(
        'ritual_ZNK7QScreen16resolveInterfaceEPKci',
        self._bytesOf(name), revision,
    )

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

  @overload(QPlatformScreen)
  @overload(NoneType)
  def __init__(self, screen: Optional[QPlatformScreen]) -> None:
    """
    Notes what was given, for Qt's 'QScreen::QScreen(QPlatformScreen
    *screen)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#QScreen

    Parameters
    ----------

    screen : Optional[QPlatformScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QScreen::QScreen(QPlatformScreen *screen)
    self._noteCreation(QScreen, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QScreenC1EP15QPlatformScreen',
        self._addressOf(screen),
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

  def d_func(self) -> Optional[QScreenPrivate]:
    """
    Calls Qt's 'QScreenPrivate *QScreen::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#d_func

    Returns
    -------

    Optional[QScreenPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScreenPrivate *QScreen::d_func()
    address = self.uglySide.call('ritual_ZN7QScreen6d_funcEv')
    from . import QScreenPrivate
    return QScreenPrivate._cuteAt(address)

  @overload(QPoint)
  def virtualSiblingAt(self, point: QPoint) -> Optional[QScreen]:
    """
    Calls Qt's 'QScreen *QScreen::virtualSiblingAt(QPoint point)'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#virtualSiblingAt

    Parameters
    ----------

    point : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    Optional[QScreen]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScreen *QScreen::virtualSiblingAt(QPoint point)
    address = self.uglySide.call(
        'ritual_ZN7QScreen16virtualSiblingAtE6QPoint', self._valueOf(point),
    )
    return QScreen._cuteAt(address)

  @overload()
  @overload(int)
  @overload(int, int)
  @overload(int, int, int)
  @overload(int, int, int, int)
  @overload(int, int, int, int, int)
  def grabWindow(
      self,
      window: int = 0,
      x: int = 0,
      y: int = 0,
      w: int = -1,
      h: int = -1,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QScreen::grabWindow(WId window, int x, int y, int w,
    int h)'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#grabWindow

    Parameters
    ----------

    window : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    x : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    y : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    w : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    h : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QScreen::grabWindow(WId window, int x, int y, int w, int h)
    address = self.uglySide.call(
        'ritual_ZN7QScreen10grabWindowEyiiii', window, x, y, w, h,
    )
    from . import QPixmap
    return QPixmap._cuteOwning(address)

  @overload(QRect)
  def geometryChanged(self, geometry: QRect) -> None:
    """
    Calls Qt's 'void QScreen::geometryChanged(const QRect &geometry)'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#geometryChanged

    Parameters
    ----------

    geometry : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QScreen::geometryChanged(const QRect &geometry)
    self.uglySide.call(
        'ritual_ZN7QScreen15geometryChangedERK5QRect',
        self._valueOf(geometry),
    )

  @overload(QRect)
  def availableGeometryChanged(self, geometry: QRect) -> None:
    """
    Calls Qt's 'void QScreen::availableGeometryChanged(const QRect
    &geometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscreen.html#availableGeometryChanged

    Parameters
    ----------

    geometry : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QScreen::availableGeometryChanged(const QRect &geometry)
    self.uglySide.call(
        'ritual_ZN7QScreen24availableGeometryChangedERK5QRect',
        self._valueOf(geometry),
    )

  @overload(QSizeF)
  def physicalSizeChanged(self, size: QSizeF) -> None:
    """
    Calls Qt's 'void QScreen::physicalSizeChanged(const QSizeF &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#physicalSizeChanged

    Parameters
    ----------

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QScreen::physicalSizeChanged(const QSizeF &size)
    self.uglySide.call(
        'ritual_ZN7QScreen19physicalSizeChangedERK6QSizeF',
        self._valueOf(size),
    )

  @overload(float)
  def physicalDotsPerInchChanged(self, dpi: float) -> None:
    """
    Calls Qt's 'void QScreen::physicalDotsPerInchChanged(qreal dpi)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscreen.html#physicalDotsPerInchChanged

    Parameters
    ----------

    dpi : float
      Passed on as it is.
    """
    #  void QScreen::physicalDotsPerInchChanged(qreal dpi)
    self.uglySide.call(
        'ritual_ZN7QScreen26physicalDotsPerInchChangedEd', dpi,
    )

  @overload(float)
  def logicalDotsPerInchChanged(self, dpi: float) -> None:
    """
    Calls Qt's 'void QScreen::logicalDotsPerInchChanged(qreal dpi)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscreen.html#logicalDotsPerInchChanged

    Parameters
    ----------

    dpi : float
      Passed on as it is.
    """
    #  void QScreen::logicalDotsPerInchChanged(qreal dpi)
    self.uglySide.call('ritual_ZN7QScreen25logicalDotsPerInchChangedEd', dpi)

  @overload(QRect)
  def virtualGeometryChanged(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QScreen::virtualGeometryChanged(const QRect &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscreen.html#virtualGeometryChanged

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QScreen::virtualGeometryChanged(const QRect &rect)
    self.uglySide.call(
        'ritual_ZN7QScreen22virtualGeometryChangedERK5QRect',
        self._valueOf(rect),
    )

  @overload(Qt.ScreenOrientation)
  def primaryOrientationChanged(
      self,
      orientation: Qt.ScreenOrientation,
  ) -> None:
    """
    Calls Qt's 'void QScreen::primaryOrientationChanged(Qt::ScreenOrientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscreen.html#primaryOrientationChanged

    Parameters
    ----------

    orientation : Qt.ScreenOrientation
      Passed on as its number.
    """
    #  void QScreen::primaryOrientationChanged(Qt::ScreenOrientation
    #      orientation)
    self.uglySide.call(
        'ritual_ZN7QScreen25primaryOrientationChangedEN2Qt17ScreenOrientati'
        'onE',
        orientation.value,
    )

  @overload(Qt.ScreenOrientation)
  def orientationChanged(self, orientation: Qt.ScreenOrientation) -> None:
    """
    Calls Qt's 'void QScreen::orientationChanged(Qt::ScreenOrientation
    orientation)'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#orientationChanged

    Parameters
    ----------

    orientation : Qt.ScreenOrientation
      Passed on as its number.
    """
    #  void QScreen::orientationChanged(Qt::ScreenOrientation orientation)
    self.uglySide.call(
        'ritual_ZN7QScreen18orientationChangedEN2Qt17ScreenOrientationE',
        orientation.value,
    )

  @overload(float)
  def refreshRateChanged(self, refreshRate: float) -> None:
    """
    Calls Qt's 'void QScreen::refreshRateChanged(qreal refreshRate)'.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#refreshRateChanged

    Parameters
    ----------

    refreshRate : float
      Passed on as it is.
    """
    #  void QScreen::refreshRateChanged(qreal refreshRate)
    self.uglySide.call(
        'ritual_ZN7QScreen18refreshRateChangedEd', refreshRate,
    )

  def nativeInterface(self, cls: type) -> Optional[Any]:
    """
    Gives the native interface of one class that the screen has, or None
    where it has none of that class, as Qt's template 'NativeInterface
    *QScreen::nativeInterface<NativeInterface>() const':
    'nativeInterface<QNativeInterface::QWaylandScreen>()' is
    'nativeInterface(QNativeInterface.QWaylandScreen)'. Written by hand,
    on the rituals of the template for each native interface Qt declares
    for a QScreen, written by hand on 2026-11-25 and, for those Qt
    declares in a header apart, on 2026-12-06.

    Qt's own words: https://doc.qt.io/qt-6/qscreen.html#nativeInterface

    Parameters
    ----------

    cls : type
      The cute class of a native interface Qt declares for a QScreen. In
      'cutienator.QtGui.QNativeInterface' these are 'QWaylandScreen',
      'Private.QXcbScreen' and 'Private.QVsp2Screen'.

    Returns
    -------

    Optional[Any]
      The cute object of 'cls' standing for the native interface, which
      is Qt's own: Python never removes it. None where the screen has no
      native interface of that class, as none of a platform the program
      does not run on: a QXcbScreen under Wayland.

    Raises
    ------

    TypeError
      'cls' is no cute class of a native interface Qt declares for a
      QScreen, which the C++ compiler refuses as well.

    NotImplementedError
      Qt declares that native interface on another system only, so the
      target file of this machine has no ritual for it.
    """
    #  The native interfaces Qt declares for a QScreen, each by the name
    #  C++ has for it, with the ritual of Qt's template for it; all but
    #  QOhosScreen, of OpenHarmony alone, which has no ritual and no cute
    #  class.
    rituals = {
        'QNativeInterface::QWindowsScreen': (
            'ritual_ZNK7QScreen15nativeInterfaceIN16QNativeInterface'
            '14QWindowsScreenE'
            'NS1_7Private15NativeInterfaceIS2_EES_Lb1EEEPT_v'),
        'QNativeInterface::QWaylandScreen': (
            'ritual_ZNK7QScreen15nativeInterfaceIN16QNativeInterface'
            '14QWaylandScreenE'
            'NS1_7Private15NativeInterfaceIS2_EES_Lb1EEEPT_v'),
        'QNativeInterface::QAndroidScreen': (
            'ritual_ZNK7QScreen15nativeInterfaceIN16QNativeInterface'
            '14QAndroidScreenE'
            'NS1_7Private15NativeInterfaceIS2_EES_Lb1EEEPT_v'),
        'QNativeInterface::QCocoaScreen': (
            'ritual_ZNK7QScreen15nativeInterfaceIN16QNativeInterface'
            '12QCocoaScreenE'
            'NS1_7Private15NativeInterfaceIS2_EES_Lb1EEEPT_v'),
        'QNativeInterface::Private::QXcbScreen': (
            'ritual_cute_screen_native_xcb'),
        'QNativeInterface::Private::QVsp2Screen': (
            'ritual_cute_screen_native_vsp2'),
        'QNativeInterface::Private::QWebOSScreen': (
            'ritual_cute_screen_native_web_os'),
    }
    name = None
    if isinstance(cls, type):
      name = vars(cls).get('__qt_class__', None)
    if name not in rituals:
      infoSpec = """Qt's 'QScreen::nativeInterface' takes the cute class
      of a native interface Qt declares for a QScreen (%s), not %r."""
      known = ', '.join("'%s'" % key for key in rituals)
      raise TypeError(' '.join((infoSpec % (known, cls)).split()))
    address = self.uglySide.call(rituals[name])
    return cls._cuteAt(address)


#  Qt's 'QList<QScreen *>': the list of QScreen, which 'QList[QScreen]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QScreen.
QList.createSpecialization(
    QScreen, 'address',
    make='ritual_list_make_QScreen_ptr',
    add='ritual_list_add_QScreen_ptr',
    size='ritual_list_size_QScreen_ptr',
    at='ritual_list_at_QScreen_ptr',
    drop='ritual_list_drop_QScreen_ptr',
)
