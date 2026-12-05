"""
Qt3DCore::Quick::QQuick3DVector4DValueType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuick/6.12.0/Qt3DQuick/private/qt3dquickvaluetypes_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DCore::Quick::QQuick3DVector4DValueType to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QVariant
  from ..QtGui import QMatrix4x4, QVector2D, QVector3D, QVector4D
  from ..QtQml import QJSValue
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJSValue = WAIT['QJSValue']
  QMatrix4x4 = WAIT['QMatrix4x4']
  QVector4D = WAIT['QVector4D']


class QQuick3DVector4DValueType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::Quick::QQuick3DVector4DValueType: a plain
  Python object standing in front of one C++
  Qt3DCore::Quick::QQuick3DVector4DValueType.

  C++ hands a Qt3DCore::Quick::QQuick3DVector4DValueType around as a copy, so
  every C++ Qt3DCore::Quick::QQuick3DVector4DValueType behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DCore::Quick::QQuick3DVector4DValueType that has
  a ritual and that Python can call so far, 19 names in all: 'create',
  'toString', 'x', 'y', 'z', 'w', 'setX', 'setY', 'setZ', 'setW',
  'dotProduct', 'times', 'plus', 'minus', 'normalized', 'length',
  'toVector2d', 'toVector3d', 'fuzzyEquals'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's
  Qt3DCore::Quick::QQuick3DVector4DValueType that Python can read are
  attributes, 1 in all: 'v'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    Qt3DCore::Quick::QQuick3DVector4DValueType::qt_qmlMarker_foreign()': one
    of Qt's own inner workings.
  - Qt's 'void
    Qt3DCore::Quick::QQuick3DVector4DValueType::qt_qmlMarker_extended()': one
    of Qt's own inner workings.
  - Qt's
    'Qt3DCore::Quick::QQuick3DVector4DValueType::~QQuick3DVector4DValueType(
    )': the destructor: Python removes its C++
    Qt3DCore::Quick::QQuick3DVector4DValueType by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 30 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ Qt3DCore::Quick::QQuick3DVector4DValueType is created at the
    first use, not by 'Qt3DCore::Quick::QQuick3DVector4DValueType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::Quick::QQuick3DVector4DValueType back gives
    a copy the ritual made for Python, in a new cute
    Qt3DCore::Quick::QQuick3DVector4DValueType.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QJSValue)
  def create(params: QJSValue) -> QVariant:
    """
    Calls Qt's 'QVariant
    Qt3DCore::Quick::QQuick3DVector4DValueType::create(const QJSValue
    &params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html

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
    #  QVariant Qt3DCore::Quick::QQuick3DVector4DValueType::create(const
    #      QJSValue &params)
    address = Rituals.callFrom(
        'Qt3DQuick',
        'ritual_ZN8Qt3DCore5Quick25QQuick3DVector4DValueType6createERK8QJSV'
        'alue',
        CuteMixin._valueOf(params),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::Quick::QQuick3DVector4DValueType'

  #  Qt's '~Qt3DCore::Quick::QQuick3DVector4DValueType()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DCore::Quick::QQuick3DVector4DValueType behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN8Qt3DCore5Quick25QQuick3DVector4DValueTypeD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::Quick::QQuick3DVector4DValueType,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  v = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @v.GET
  def _getV(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D
    Qt3DCore::Quick::QQuick3DVector4DValueType::v' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::Quick::QQuick3DVector4DValueType. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector4D
    #      Qt3DCore::Quick::QQuick3DVector4DValueType::v
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore5Quick25QQuick3DVector4DValueType1v',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  def toString(self) -> str:
    """
    Calls Qt's 'QString
    Qt3DCore::Quick::QQuick3DVector4DValueType::toString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DCore::Quick::QQuick3DVector4DValueType::toString() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType8toStringEv',
    )

  def x(self) -> float:
    """
    Calls Qt's 'qreal Qt3DCore::Quick::QQuick3DVector4DValueType::x() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html#x
    """
    #  qreal Qt3DCore::Quick::QQuick3DVector4DValueType::x() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType1xEv',
    )

  def y(self) -> float:
    """
    Calls Qt's 'qreal Qt3DCore::Quick::QQuick3DVector4DValueType::y() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html#y
    """
    #  qreal Qt3DCore::Quick::QQuick3DVector4DValueType::y() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType1yEv',
    )

  def z(self) -> float:
    """
    Calls Qt's 'qreal Qt3DCore::Quick::QQuick3DVector4DValueType::z() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html#z
    """
    #  qreal Qt3DCore::Quick::QQuick3DVector4DValueType::z() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType1zEv',
    )

  def w(self) -> float:
    """
    Calls Qt's 'qreal Qt3DCore::Quick::QQuick3DVector4DValueType::w() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html#w
    """
    #  qreal Qt3DCore::Quick::QQuick3DVector4DValueType::w() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType1wEv',
    )

  @overload(QVector4D)
  def dotProduct(self, vec: QVector4D) -> float:
    """
    Calls Qt's 'qreal
    Qt3DCore::Quick::QQuick3DVector4DValueType::dotProduct(const QVector4D
    &vec) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html

    Parameters
    ----------

    vec : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.
    """
    #  qreal Qt3DCore::Quick::QQuick3DVector4DValueType::dotProduct(const
    #      QVector4D &vec) const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType10dotProductER'
        'K9QVector4D',
        self._valueOf(vec),
    )

  @overload(QVector4D)
  def times(self, vec: QVector4D) -> QVector4D:
    """
    Calls Qt's 'QVector4D
    Qt3DCore::Quick::QQuick3DVector4DValueType::times(const QVector4D &vec)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html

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
    #  QVector4D Qt3DCore::Quick::QQuick3DVector4DValueType::times(const
    #      QVector4D &vec) const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType5timesERK9QVec'
        'tor4D',
        self._valueOf(vec),
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  @overload(QMatrix4x4)
  def times(self, m: QMatrix4x4) -> QVector4D:
    """
    Calls Qt's 'QVector4D
    Qt3DCore::Quick::QQuick3DVector4DValueType::times(const QMatrix4x4 &m)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html

    Parameters
    ----------

    m : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D Qt3DCore::Quick::QQuick3DVector4DValueType::times(const
    #      QMatrix4x4 &m) const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType5timesERK10QMa'
        'trix4x4',
        self._valueOf(m),
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  @overload(float)
  def times(self, scalar: float) -> QVector4D:
    """
    Calls Qt's 'QVector4D
    Qt3DCore::Quick::QQuick3DVector4DValueType::times(qreal scalar) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html

    Parameters
    ----------

    scalar : float
      Passed on as it is.

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D Qt3DCore::Quick::QQuick3DVector4DValueType::times(qreal
    #      scalar) const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType5timesEd',
        scalar,
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  @overload(QVector4D)
  def plus(self, vec: QVector4D) -> QVector4D:
    """
    Calls Qt's 'QVector4D
    Qt3DCore::Quick::QQuick3DVector4DValueType::plus(const QVector4D &vec)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html#plus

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
    #  QVector4D Qt3DCore::Quick::QQuick3DVector4DValueType::plus(const
    #      QVector4D &vec) const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType4plusERK9QVect'
        'or4D',
        self._valueOf(vec),
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  @overload(QVector4D)
  def minus(self, vec: QVector4D) -> QVector4D:
    """
    Calls Qt's 'QVector4D
    Qt3DCore::Quick::QQuick3DVector4DValueType::minus(const QVector4D &vec)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html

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
    #  QVector4D Qt3DCore::Quick::QQuick3DVector4DValueType::minus(const
    #      QVector4D &vec) const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType5minusERK9QVec'
        'tor4D',
        self._valueOf(vec),
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  def normalized(self) -> QVector4D:
    """
    Calls Qt's 'QVector4D
    Qt3DCore::Quick::QQuick3DVector4DValueType::normalized() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D Qt3DCore::Quick::QQuick3DVector4DValueType::normalized()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType10normalizedEv',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  def length(self) -> float:
    """
    Calls Qt's 'qreal Qt3DCore::Quick::QQuick3DVector4DValueType::length()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html
    """
    #  qreal Qt3DCore::Quick::QQuick3DVector4DValueType::length() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType6lengthEv',
    )

  def toVector2d(self) -> QVector2D:
    """
    Calls Qt's 'QVector2D
    Qt3DCore::Quick::QQuick3DVector4DValueType::toVector2d() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html

    Returns
    -------

    QVector2D
      A new cute QVector2D around the copy Qt gave back. Python owns it.
    """
    #  QVector2D Qt3DCore::Quick::QQuick3DVector4DValueType::toVector2d()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType10toVector2dEv',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteOwning(address)

  def toVector3d(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D
    Qt3DCore::Quick::QQuick3DVector4DValueType::toVector3d() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D Qt3DCore::Quick::QQuick3DVector4DValueType::toVector3d()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType10toVector3dEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(QVector4D, float)
  def fuzzyEquals(self, vec: QVector4D, epsilon: float) -> bool:
    """
    Calls Qt's 'bool
    Qt3DCore::Quick::QQuick3DVector4DValueType::fuzzyEquals(const QVector4D
    &vec, qreal epsilon) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html

    Parameters
    ----------

    vec : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.

    epsilon : float
      Passed on as it is.
    """
    #  bool Qt3DCore::Quick::QQuick3DVector4DValueType::fuzzyEquals(const
    #      QVector4D &vec, qreal epsilon) const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType11fuzzyEqualsE'
        'RK9QVector4Dd',
        self._valueOf(vec), epsilon,
    )

  @overload(QVector4D)
  def fuzzyEquals(self, vec: QVector4D) -> bool:
    """
    Calls Qt's 'bool
    Qt3DCore::Quick::QQuick3DVector4DValueType::fuzzyEquals(const QVector4D
    &vec) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html

    Parameters
    ----------

    vec : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.
    """
    #  bool Qt3DCore::Quick::QQuick3DVector4DValueType::fuzzyEquals(const
    #      QVector4D &vec) const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick25QQuick3DVector4DValueType11fuzzyEqualsE'
        'RK9QVector4D',
        self._valueOf(vec),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @v.SET
  def _setV(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D
    Qt3DCore::Quick::QQuick3DVector4DValueType::v'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('v', value, QVector4D)
    #  writes the data member QVector4D
    #      Qt3DCore::Quick::QQuick3DVector4DValueType::v
    self.uglySide.call(
        'ritual_set_8Qt3DCore5Quick25QQuick3DVector4DValueType1v',
        self._valueOf(value),
    )

  @overload(float)
  def setX(self, x: float) -> None:
    """
    Calls Qt's 'void Qt3DCore::Quick::QQuick3DVector4DValueType::setX(qreal
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html#setX

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DVector4DValueType::setX(qreal a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick25QQuick3DVector4DValueType4setXEd', x,
    )

  @overload(float)
  def setY(self, y: float) -> None:
    """
    Calls Qt's 'void Qt3DCore::Quick::QQuick3DVector4DValueType::setY(qreal
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html#setY

    Parameters
    ----------

    y : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DVector4DValueType::setY(qreal a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick25QQuick3DVector4DValueType4setYEd', y,
    )

  @overload(float)
  def setZ(self, z: float) -> None:
    """
    Calls Qt's 'void Qt3DCore::Quick::QQuick3DVector4DValueType::setZ(qreal
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html#setZ

    Parameters
    ----------

    z : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DVector4DValueType::setZ(qreal a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick25QQuick3DVector4DValueType4setZEd', z,
    )

  @overload(float)
  def setW(self, w: float) -> None:
    """
    Calls Qt's 'void Qt3DCore::Quick::QQuick3DVector4DValueType::setW(qreal
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html#setW

    Parameters
    ----------

    w : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DVector4DValueType::setW(qreal a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick25QQuick3DVector4DValueType4setWEd', w,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DVector4DValueType:
    """
    Gives a new Qt3DCore::Quick::QQuick3DVector4DValueType made by Qt's copy
    constructor: a C++ Qt3DCore::Quick::QQuick3DVector4DValueType of its own,
    which Python owns, holding what this one holds.
    """
    return QQuick3DVector4DValueType(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DVector4DValueType:
    """As '__copy__': C++ copies a Qt3DCore::Quick::QQuick3DVector4DValueType whole."""
    return QQuick3DVector4DValueType(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::Quick::QQuick3DVector4DValueType::QQuick3DVector4DValueType(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html
    """
    #  Qt3DCore::Quick::QQuick3DVector4DValueType::
    #      QQuick3DVector4DValueType()
    self._noteCreation(QQuick3DVector4DValueType, lambda: Rituals.callFrom(
        'Qt3DQuick',
        'ritual_ZN8Qt3DCore5Quick25QQuick3DVector4DValueTypeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuick3DVector4DValueType) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::Quick::QQuick3DVector4DValueType::QQuick3DVector4DValueType(
    const Qt3DCore::Quick::QQuick3DVector4DValueType &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dvector4dvaluetype.html

    Parameters
    ----------

    other : QQuick3DVector4DValueType
      Passed on as a value: Qt reads the C++
      Qt3DCore::Quick::QQuick3DVector4DValueType, which stays Python's own.
    """
    #  Qt3DCore::Quick::QQuick3DVector4DValueType::
    #      QQuick3DVector4DValueType(const
    #      Qt3DCore::Quick::QQuick3DVector4DValueType &other)
    self._noteCreation(QQuick3DVector4DValueType, lambda: Rituals.callFrom(
        'Qt3DQuick',
        'ritual_ZN8Qt3DCore5Quick25QQuick3DVector4DValueTypeC1ERKS1_',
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
