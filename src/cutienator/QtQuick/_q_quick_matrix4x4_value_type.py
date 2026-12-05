"""
QQuickMatrix4x4ValueType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickvaluetypes_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickMatrix4x4ValueType to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtGui import QMatrix4x4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QPointF, QRectF, QVariant
  from ..QtGui import QQuaternion, QVector3D, QVector4D
  from ..QtQml import QJSValue
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJSValue = WAIT['QJSValue']
  QPointF = WAIT['QPointF']
  QQuaternion = WAIT['QQuaternion']
  QRectF = WAIT['QRectF']
  QVector3D = WAIT['QVector3D']
  QVector4D = WAIT['QVector4D']


class QQuickMatrix4x4ValueType(QMatrix4x4):
  """
  The cute side of Qt's QQuickMatrix4x4ValueType: a plain Python object
  standing in front of one C++ QQuickMatrix4x4ValueType.

  It is built on the cute 'QMatrix4x4', as Qt's QQuickMatrix4x4ValueType is
  built on Qt's QMatrix4x4, and has everything that class has.

  C++ hands a QQuickMatrix4x4ValueType around as a copy, so every C++
  QQuickMatrix4x4ValueType behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickMatrix4x4ValueType that has a ritual and that
  Python can call so far, 48 names in all: 'create', 'm11', 'm12', 'm13',
  'm14', 'm21', 'm22', 'm23', 'm24', 'm31', 'm32', 'm33', 'm34', 'm41',
  'm42', 'm43', 'm44', 'setM11', 'setM12', 'setM13', 'setM14', 'setM21',
  'setM22', 'setM23', 'setM24', 'setM31', 'setM32', 'setM33', 'setM34',
  'setM41', 'setM42', 'setM43', 'setM44', 'translate', 'rotate', 'scale',
  'lookAt', 'times', 'plus', 'minus', 'row', 'column', 'determinant',
  'inverted', 'transposed', 'map', 'mapRect', 'fuzzyEquals'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQuickMatrix4x4ValueType::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'void QQuickMatrix4x4ValueType::qt_qmlMarker_extended()': one of
    Qt's own inner workings.
  - Qt's 'QQuickMatrix4x4ValueType::~QQuickMatrix4x4ValueType()': the
    destructor: Python removes its C++ QQuickMatrix4x4ValueType by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 63 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuickMatrix4x4ValueType is created at the first use, not by
    'QQuickMatrix4x4ValueType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickMatrix4x4ValueType back gives a copy the ritual
    made for Python, in a new cute QQuickMatrix4x4ValueType.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QJSValue)
  def create(params: QJSValue) -> QVariant:
    """
    Calls Qt's 'QVariant QQuickMatrix4x4ValueType::create(const QJSValue
    &params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#create

    Parameters
    ----------

    params : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQuickMatrix4x4ValueType::create(const QJSValue &params)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN24QQuickMatrix4x4ValueType6createERK8QJSValue',
        CuteMixin._valueOf(params),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickMatrix4x4ValueType'

  #  Qt's '~QQuickMatrix4x4ValueType()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickMatrix4x4ValueType behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QQuickMatrix4x4ValueTypeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def m11(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m11() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m11
    """
    #  qreal QQuickMatrix4x4ValueType::m11() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m11Ev')

  def m12(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m12() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m12
    """
    #  qreal QQuickMatrix4x4ValueType::m12() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m12Ev')

  def m13(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m13() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m13
    """
    #  qreal QQuickMatrix4x4ValueType::m13() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m13Ev')

  def m14(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m14() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m14
    """
    #  qreal QQuickMatrix4x4ValueType::m14() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m14Ev')

  def m21(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m21() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m21
    """
    #  qreal QQuickMatrix4x4ValueType::m21() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m21Ev')

  def m22(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m22() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m22
    """
    #  qreal QQuickMatrix4x4ValueType::m22() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m22Ev')

  def m23(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m23() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m23
    """
    #  qreal QQuickMatrix4x4ValueType::m23() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m23Ev')

  def m24(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m24() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m24
    """
    #  qreal QQuickMatrix4x4ValueType::m24() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m24Ev')

  def m31(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m31() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m31
    """
    #  qreal QQuickMatrix4x4ValueType::m31() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m31Ev')

  def m32(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m32() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m32
    """
    #  qreal QQuickMatrix4x4ValueType::m32() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m32Ev')

  def m33(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m33() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m33
    """
    #  qreal QQuickMatrix4x4ValueType::m33() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m33Ev')

  def m34(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m34() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m34
    """
    #  qreal QQuickMatrix4x4ValueType::m34() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m34Ev')

  def m41(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m41() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m41
    """
    #  qreal QQuickMatrix4x4ValueType::m41() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m41Ev')

  def m42(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m42() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m42
    """
    #  qreal QQuickMatrix4x4ValueType::m42() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m42Ev')

  def m43(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m43() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m43
    """
    #  qreal QQuickMatrix4x4ValueType::m43() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m43Ev')

  def m44(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::m44() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#m44
    """
    #  qreal QQuickMatrix4x4ValueType::m44() const
    return self.uglySide.call('ritual_ZNK24QQuickMatrix4x4ValueType3m44Ev')

  @overload(QMatrix4x4)
  def times(self, m: QMatrix4x4) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QQuickMatrix4x4ValueType::times(const QMatrix4x4
    &m) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#times

    Parameters
    ----------

    m : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QQuickMatrix4x4ValueType::times(const QMatrix4x4 &m) const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType5timesERK10QMatrix4x4',
        self._valueOf(m),
    )
    return QMatrix4x4._cuteOwning(address)

  @overload(QVector4D)
  def times(self, vec: QVector4D) -> QVector4D:
    """
    Calls Qt's 'QVector4D QQuickMatrix4x4ValueType::times(const QVector4D
    &vec) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#times

    Parameters
    ----------

    vec : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D QQuickMatrix4x4ValueType::times(const QVector4D &vec) const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType5timesERK9QVector4D',
        self._valueOf(vec),
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  @overload(QVector3D)
  def times(self, vec: QVector3D) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuickMatrix4x4ValueType::times(const QVector3D
    &vec) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#times

    Parameters
    ----------

    vec : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuickMatrix4x4ValueType::times(const QVector3D &vec) const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType5timesERK9QVector3D',
        self._valueOf(vec),
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(float)
  def times(self, factor: float) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QQuickMatrix4x4ValueType::times(qreal factor)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#times

    Parameters
    ----------

    factor : float
      Passed on as it is.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QQuickMatrix4x4ValueType::times(qreal factor) const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType5timesEd', factor,
    )
    return QMatrix4x4._cuteOwning(address)

  @overload(QMatrix4x4)
  def plus(self, m: QMatrix4x4) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QQuickMatrix4x4ValueType::plus(const QMatrix4x4
    &m) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#plus

    Parameters
    ----------

    m : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QQuickMatrix4x4ValueType::plus(const QMatrix4x4 &m) const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType4plusERK10QMatrix4x4',
        self._valueOf(m),
    )
    return QMatrix4x4._cuteOwning(address)

  @overload(QMatrix4x4)
  def minus(self, m: QMatrix4x4) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QQuickMatrix4x4ValueType::minus(const QMatrix4x4
    &m) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#minus

    Parameters
    ----------

    m : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QQuickMatrix4x4ValueType::minus(const QMatrix4x4 &m) const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType5minusERK10QMatrix4x4',
        self._valueOf(m),
    )
    return QMatrix4x4._cuteOwning(address)

  @overload(int)
  def row(self, n: int) -> QVector4D:
    """
    Calls Qt's 'QVector4D QQuickMatrix4x4ValueType::row(int n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#row

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D QQuickMatrix4x4ValueType::row(int n) const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType3rowEi', n,
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  @overload(int)
  def column(self, m: int) -> QVector4D:
    """
    Calls Qt's 'QVector4D QQuickMatrix4x4ValueType::column(int m) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#column

    Parameters
    ----------

    m : int
      Passed on as it is.

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D QQuickMatrix4x4ValueType::column(int m) const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType6columnEi', m,
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  def determinant(self) -> float:
    """
    Calls Qt's 'qreal QQuickMatrix4x4ValueType::determinant() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#determinant
    """
    #  qreal QQuickMatrix4x4ValueType::determinant() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType11determinantEv',
    )

  def inverted(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QQuickMatrix4x4ValueType::inverted() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#inverted

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QQuickMatrix4x4ValueType::inverted() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType8invertedEv',
    )
    return QMatrix4x4._cuteOwning(address)

  def transposed(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QQuickMatrix4x4ValueType::transposed() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#transposed

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QQuickMatrix4x4ValueType::transposed() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType10transposedEv',
    )
    return QMatrix4x4._cuteOwning(address)

  @overload(QPointF)
  def map(self, p: QPointF) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickMatrix4x4ValueType::map(const QPointF p)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#map

    Parameters
    ----------

    p : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickMatrix4x4ValueType::map(const QPointF p) const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType3mapE7QPointF',
        self._valueOf(p, 'QPointF'),
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(QRectF)
  def mapRect(self, r: QRectF) -> QRectF:
    """
    Calls Qt's 'QRectF QQuickMatrix4x4ValueType::mapRect(const QRectF r)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#mapRect

    Parameters
    ----------

    r : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QQuickMatrix4x4ValueType::mapRect(const QRectF r) const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType7mapRectE6QRectF',
        self._valueOf(r),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QMatrix4x4, float)
  def fuzzyEquals(self, m: QMatrix4x4, epsilon: float) -> bool:
    """
    Calls Qt's 'bool QQuickMatrix4x4ValueType::fuzzyEquals(const QMatrix4x4
    &m, qreal epsilon) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#fuzzyEquals

    Parameters
    ----------

    m : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    epsilon : float
      Passed on as it is.
    """
    #  bool QQuickMatrix4x4ValueType::fuzzyEquals(const QMatrix4x4 &m, qreal
    #      epsilon) const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType11fuzzyEqualsERK10QMatrix4x4d',
        self._valueOf(m), epsilon,
    )

  @overload(QMatrix4x4)
  def fuzzyEquals(self, m: QMatrix4x4) -> bool:
    """
    Calls Qt's 'bool QQuickMatrix4x4ValueType::fuzzyEquals(const QMatrix4x4
    &m) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#fuzzyEquals

    Parameters
    ----------

    m : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  bool QQuickMatrix4x4ValueType::fuzzyEquals(const QMatrix4x4 &m) const
    return self.uglySide.call(
        'ritual_ZNK24QQuickMatrix4x4ValueType11fuzzyEqualsERK10QMatrix4x4',
        self._valueOf(m),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setM11(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM11(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM11

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM11(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM11Ed', value)

  @overload(float)
  def setM12(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM12(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM12

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM12(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM12Ed', value)

  @overload(float)
  def setM13(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM13(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM13

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM13(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM13Ed', value)

  @overload(float)
  def setM14(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM14(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM14

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM14(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM14Ed', value)

  @overload(float)
  def setM21(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM21(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM21

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM21(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM21Ed', value)

  @overload(float)
  def setM22(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM22(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM22

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM22(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM22Ed', value)

  @overload(float)
  def setM23(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM23(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM23

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM23(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM23Ed', value)

  @overload(float)
  def setM24(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM24(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM24

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM24(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM24Ed', value)

  @overload(float)
  def setM31(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM31(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM31

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM31(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM31Ed', value)

  @overload(float)
  def setM32(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM32(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM32

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM32(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM32Ed', value)

  @overload(float)
  def setM33(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM33(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM33

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM33(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM33Ed', value)

  @overload(float)
  def setM34(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM34(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM34

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM34(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM34Ed', value)

  @overload(float)
  def setM41(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM41(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM41

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM41(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM41Ed', value)

  @overload(float)
  def setM42(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM42(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM42

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM42(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM42Ed', value)

  @overload(float)
  def setM43(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM43(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM43

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM43(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM43Ed', value)

  @overload(float)
  def setM44(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::setM44(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#setM44

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::setM44(qreal value)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType6setM44Ed', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickMatrix4x4ValueType:
    """
    Gives a new QQuickMatrix4x4ValueType made by Qt's copy constructor: a C++
    QQuickMatrix4x4ValueType of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickMatrix4x4ValueType(self)

  def __deepcopy__(self, memo: dict) -> QQuickMatrix4x4ValueType:
    """As '__copy__': C++ copies a QQuickMatrix4x4ValueType whole."""
    return QQuickMatrix4x4ValueType(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickMatrix4x4ValueType::QQuickMatrix4x4ValueType()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html
    """
    #  QQuickMatrix4x4ValueType::QQuickMatrix4x4ValueType()
    self._noteCreation(QQuickMatrix4x4ValueType, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN24QQuickMatrix4x4ValueTypeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickMatrix4x4ValueType) -> None:
    """
    Notes what was given, for Qt's
    'QQuickMatrix4x4ValueType::QQuickMatrix4x4ValueType(const
    QQuickMatrix4x4ValueType &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html

    Parameters
    ----------

    other : QQuickMatrix4x4ValueType
      Passed on as a value: Qt reads the C++ QQuickMatrix4x4ValueType, which
      stays Python's own.
    """
    #  QQuickMatrix4x4ValueType::QQuickMatrix4x4ValueType(const
    #      QQuickMatrix4x4ValueType &other)
    self._noteCreation(QQuickMatrix4x4ValueType, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN24QQuickMatrix4x4ValueTypeC1ERKS_',
        self._valueOf(other),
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

  @overload(QVector3D)
  def translate(self, t: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::translate(const QVector3D
    &t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#translate

    Parameters
    ----------

    t : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickMatrix4x4ValueType::translate(const QVector3D &t)
    self.uglySide.call(
        'ritual_ZN24QQuickMatrix4x4ValueType9translateERK9QVector3D',
        self._valueOf(t),
    )

  @overload(float, QVector3D)
  def rotate(self, angle: float, axis: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::rotate(float angle, const
    QVector3D &axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#rotate

    Parameters
    ----------

    angle : float
      Passed on as it is.

    axis : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickMatrix4x4ValueType::rotate(float angle, const QVector3D
    #      &axis)
    self.uglySide.call(
        'ritual_ZN24QQuickMatrix4x4ValueType6rotateEfRK9QVector3D',
        angle, self._valueOf(axis),
    )

  @overload(QQuaternion)
  def rotate(self, q: QQuaternion) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::rotate(const QQuaternion &q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#rotate

    Parameters
    ----------

    q : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  void QQuickMatrix4x4ValueType::rotate(const QQuaternion &q)
    self.uglySide.call(
        'ritual_ZN24QQuickMatrix4x4ValueType6rotateERK11QQuaternion',
        self._valueOf(q),
    )

  @overload(float)
  def scale(self, s: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::scale(float s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#scale

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::scale(float s)
    self.uglySide.call('ritual_ZN24QQuickMatrix4x4ValueType5scaleEf', s)

  @overload(float, float, float)
  def scale(self, sx: float, sy: float, sz: float) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::scale(float sx, float sy,
    float sz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#scale

    Parameters
    ----------

    sx : float
      Passed on as it is.

    sy : float
      Passed on as it is.

    sz : float
      Passed on as it is.
    """
    #  void QQuickMatrix4x4ValueType::scale(float sx, float sy, float sz)
    self.uglySide.call(
        'ritual_ZN24QQuickMatrix4x4ValueType5scaleEfff', sx, sy, sz,
    )

  @overload(QVector3D)
  def scale(self, s: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::scale(const QVector3D &s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#scale

    Parameters
    ----------

    s : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickMatrix4x4ValueType::scale(const QVector3D &s)
    self.uglySide.call(
        'ritual_ZN24QQuickMatrix4x4ValueType5scaleERK9QVector3D',
        self._valueOf(s),
    )

  @overload(QVector3D, QVector3D, QVector3D)
  def lookAt(self, eye: QVector3D, center: QVector3D, up: QVector3D) -> None:
    """
    Calls Qt's 'void QQuickMatrix4x4ValueType::lookAt(const QVector3D &eye,
    const QVector3D &center, const QVector3D &up)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmatrix4x4valuetype.html#lookAt

    Parameters
    ----------

    eye : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    center : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    up : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuickMatrix4x4ValueType::lookAt(const QVector3D &eye, const
    #      QVector3D &center, const QVector3D &up)
    self.uglySide.call(
        'ritual_ZN24QQuickMatrix4x4ValueType6lookAtERK9QVector3DS2_S2_',
        self._valueOf(eye), self._valueOf(center), self._valueOf(up),
    )
