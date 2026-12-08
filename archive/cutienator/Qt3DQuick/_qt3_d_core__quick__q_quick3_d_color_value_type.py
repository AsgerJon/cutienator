"""
Qt3DCore::Quick::QQuick3DColorValueType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuick/6.12.0/Qt3DQuick/private/qt3dquickvaluetypes_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DCore::Quick::QQuick3DColorValueType to be private: it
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
  from ..QtQml import QJSValue
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJSValue = WAIT['QJSValue']
  QVariant = WAIT['QVariant']


class QQuick3DColorValueType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::Quick::QQuick3DColorValueType: a plain
  Python object standing in front of one C++
  Qt3DCore::Quick::QQuick3DColorValueType.

  C++ hands a Qt3DCore::Quick::QQuick3DColorValueType around as a copy, so
  every C++ Qt3DCore::Quick::QQuick3DColorValueType behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DCore::Quick::QQuick3DColorValueType that has a
  ritual and that Python can call so far, 27 names in all: 'create',
  'toString', 'alpha', 'lighter', 'darker', 'tint', 'r', 'g', 'b', 'a',
  'hsvHue', 'hsvSaturation', 'hsvValue', 'hslHue', 'hslSaturation',
  'hslLightness', 'isValid', 'setR', 'setG', 'setB', 'setA', 'setHsvHue',
  'setHsvSaturation', 'setHsvValue', 'setHslHue', 'setHslSaturation',
  'setHslLightness'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's Qt3DCore::Quick::QQuick3DColorValueType that
  Python can read are attributes, 1 in all: 'v'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    Qt3DCore::Quick::QQuick3DColorValueType::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'void
    Qt3DCore::Quick::QQuick3DColorValueType::qt_qmlMarker_extended()': one of
    Qt's own inner workings.
  - Qt's
    'Qt3DCore::Quick::QQuick3DColorValueType::~QQuick3DColorValueType()': the
    destructor: Python removes its C++
    Qt3DCore::Quick::QQuick3DColorValueType by it, and has no other use for
    it.

  What has no ritual
  ------------------

  3 of the 35 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ Qt3DCore::Quick::QQuick3DColorValueType is created at the first
    use, not by 'Qt3DCore::Quick::QQuick3DColorValueType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::Quick::QQuick3DColorValueType back gives a
    copy the ritual made for Python, in a new cute
    Qt3DCore::Quick::QQuick3DColorValueType.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QJSValue)
  def create(params: QJSValue) -> QVariant:
    """
    Calls Qt's 'QVariant
    Qt3DCore::Quick::QQuick3DColorValueType::create(const QJSValue &params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#create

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
    #  QVariant Qt3DCore::Quick::QQuick3DColorValueType::create(const
    #      QJSValue &params)
    address = Rituals.callFrom(
        'Qt3DQuick',
        'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueType6createERK8QJSValu'
        'e',
        CuteMixin._valueOf(params),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::Quick::QQuick3DColorValueType'

  #  Qt's '~Qt3DCore::Quick::QQuick3DColorValueType()'. Naming it makes this
  #  a value class: Python owns every C++
  #  Qt3DCore::Quick::QQuick3DColorValueType behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueTypeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::Quick::QQuick3DColorValueType, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  v = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @v.GET
  def _getV(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    Qt3DCore::Quick::QQuick3DColorValueType::v' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::Quick::QQuick3DColorValueType. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor
    #      Qt3DCore::Quick::QQuick3DColorValueType::v
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore5Quick22QQuick3DColorValueType1v',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  def toString(self) -> str:
    """
    Calls Qt's 'QString Qt3DCore::Quick::QQuick3DColorValueType::toString()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DCore::Quick::QQuick3DColorValueType::toString() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType8toStringEv',
    )

  @overload(float)
  def alpha(self, value: float) -> QVariant:
    """
    Calls Qt's 'QVariant Qt3DCore::Quick::QQuick3DColorValueType::alpha(qreal
    value) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#alpha

    Parameters
    ----------

    value : float
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant Qt3DCore::Quick::QQuick3DColorValueType::alpha(qreal value)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType5alphaEd', value,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload()
  @overload(float)
  def lighter(self, factor: float = 1.5) -> QVariant:
    """
    Calls Qt's 'QVariant
    Qt3DCore::Quick::QQuick3DColorValueType::lighter(qreal factor) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#lighter

    Parameters
    ----------

    factor : float
      Passed on as it is. May be left out, as in Qt: it is then 1.5.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant Qt3DCore::Quick::QQuick3DColorValueType::lighter(qreal
    #      factor) const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType7lighterEd',
        factor,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload()
  @overload(float)
  def darker(self, factor: float = 2.0) -> QVariant:
    """
    Calls Qt's 'QVariant
    Qt3DCore::Quick::QQuick3DColorValueType::darker(qreal factor) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#darker

    Parameters
    ----------

    factor : float
      Passed on as it is. May be left out, as in Qt: it is then 2.0.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant Qt3DCore::Quick::QQuick3DColorValueType::darker(qreal factor)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType6darkerEd', factor,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QVariant)
  def tint(self, factor: QVariant) -> QVariant:
    """
    Calls Qt's 'QVariant
    Qt3DCore::Quick::QQuick3DColorValueType::tint(QVariant factor) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#tint

    Parameters
    ----------

    factor : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant Qt3DCore::Quick::QQuick3DColorValueType::tint(QVariant
    #      factor) const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType4tintE8QVariant',
        self._valueOf(factor),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def r(self) -> float:
    """
    Calls Qt's 'qreal Qt3DCore::Quick::QQuick3DColorValueType::r() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#r
    """
    #  qreal Qt3DCore::Quick::QQuick3DColorValueType::r() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType1rEv',
    )

  def g(self) -> float:
    """
    Calls Qt's 'qreal Qt3DCore::Quick::QQuick3DColorValueType::g() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#g
    """
    #  qreal Qt3DCore::Quick::QQuick3DColorValueType::g() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType1gEv',
    )

  def b(self) -> float:
    """
    Calls Qt's 'qreal Qt3DCore::Quick::QQuick3DColorValueType::b() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#b
    """
    #  qreal Qt3DCore::Quick::QQuick3DColorValueType::b() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType1bEv',
    )

  def a(self) -> float:
    """
    Calls Qt's 'qreal Qt3DCore::Quick::QQuick3DColorValueType::a() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#a
    """
    #  qreal Qt3DCore::Quick::QQuick3DColorValueType::a() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType1aEv',
    )

  def hsvHue(self) -> float:
    """
    Calls Qt's 'qreal Qt3DCore::Quick::QQuick3DColorValueType::hsvHue()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#hsvHue
    """
    #  qreal Qt3DCore::Quick::QQuick3DColorValueType::hsvHue() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType6hsvHueEv',
    )

  def hsvSaturation(self) -> float:
    """
    Calls Qt's 'qreal
    Qt3DCore::Quick::QQuick3DColorValueType::hsvSaturation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html
    """
    #  qreal Qt3DCore::Quick::QQuick3DColorValueType::hsvSaturation() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType13hsvSaturationEv',
    )

  def hsvValue(self) -> float:
    """
    Calls Qt's 'qreal Qt3DCore::Quick::QQuick3DColorValueType::hsvValue()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html
    """
    #  qreal Qt3DCore::Quick::QQuick3DColorValueType::hsvValue() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType8hsvValueEv',
    )

  def hslHue(self) -> float:
    """
    Calls Qt's 'qreal Qt3DCore::Quick::QQuick3DColorValueType::hslHue()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#hslHue
    """
    #  qreal Qt3DCore::Quick::QQuick3DColorValueType::hslHue() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType6hslHueEv',
    )

  def hslSaturation(self) -> float:
    """
    Calls Qt's 'qreal
    Qt3DCore::Quick::QQuick3DColorValueType::hslSaturation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html
    """
    #  qreal Qt3DCore::Quick::QQuick3DColorValueType::hslSaturation() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType13hslSaturationEv',
    )

  def hslLightness(self) -> float:
    """
    Calls Qt's 'qreal Qt3DCore::Quick::QQuick3DColorValueType::hslLightness()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html
    """
    #  qreal Qt3DCore::Quick::QQuick3DColorValueType::hslLightness() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType12hslLightnessEv',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::Quick::QQuick3DColorValueType::isValid()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#isValid
    """
    #  bool Qt3DCore::Quick::QQuick3DColorValueType::isValid() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Quick22QQuick3DColorValueType7isValidEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @v.SET
  def _setV(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    Qt3DCore::Quick::QQuick3DColorValueType::v'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('v', value, QColor)
    #  writes the data member QColor
    #      Qt3DCore::Quick::QQuick3DColorValueType::v
    self.uglySide.call(
        'ritual_set_8Qt3DCore5Quick22QQuick3DColorValueType1v',
        self._valueOf(value),
    )

  @overload(float)
  def setR(self, r: float) -> None:
    """
    Calls Qt's 'void Qt3DCore::Quick::QQuick3DColorValueType::setR(qreal
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#setR

    Parameters
    ----------

    r : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DColorValueType::setR(qreal a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueType4setREd', r,
    )

  @overload(float)
  def setG(self, g: float) -> None:
    """
    Calls Qt's 'void Qt3DCore::Quick::QQuick3DColorValueType::setG(qreal
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#setG

    Parameters
    ----------

    g : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DColorValueType::setG(qreal a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueType4setGEd', g,
    )

  @overload(float)
  def setB(self, b: float) -> None:
    """
    Calls Qt's 'void Qt3DCore::Quick::QQuick3DColorValueType::setB(qreal
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#setB

    Parameters
    ----------

    b : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DColorValueType::setB(qreal a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueType4setBEd', b,
    )

  @overload(float)
  def setA(self, a: float) -> None:
    """
    Calls Qt's 'void Qt3DCore::Quick::QQuick3DColorValueType::setA(qreal
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html#setA

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DColorValueType::setA(qreal a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueType4setAEd', a,
    )

  @overload(float)
  def setHsvHue(self, hsvHue: float) -> None:
    """
    Calls Qt's 'void Qt3DCore::Quick::QQuick3DColorValueType::setHsvHue(qreal
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html

    Parameters
    ----------

    hsvHue : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DColorValueType::setHsvHue(qreal a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueType9setHsvHueEd',
        hsvHue,
    )

  @overload(float)
  def setHsvSaturation(self, hsvSaturation: float) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::Quick::QQuick3DColorValueType::setHsvSaturation(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html

    Parameters
    ----------

    hsvSaturation : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DColorValueType::setHsvSaturation(qreal
    #      a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueType16setHsvSaturation'
        'Ed',
        hsvSaturation,
    )

  @overload(float)
  def setHsvValue(self, hsvValue: float) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::Quick::QQuick3DColorValueType::setHsvValue(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html

    Parameters
    ----------

    hsvValue : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DColorValueType::setHsvValue(qreal a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueType11setHsvValueEd',
        hsvValue,
    )

  @overload(float)
  def setHslHue(self, hslHue: float) -> None:
    """
    Calls Qt's 'void Qt3DCore::Quick::QQuick3DColorValueType::setHslHue(qreal
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html

    Parameters
    ----------

    hslHue : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DColorValueType::setHslHue(qreal a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueType9setHslHueEd',
        hslHue,
    )

  @overload(float)
  def setHslSaturation(self, hslSaturation: float) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::Quick::QQuick3DColorValueType::setHslSaturation(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html

    Parameters
    ----------

    hslSaturation : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DColorValueType::setHslSaturation(qreal
    #      a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueType16setHslSaturation'
        'Ed',
        hslSaturation,
    )

  @overload(float)
  def setHslLightness(self, hslLightness: float) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::Quick::QQuick3DColorValueType::setHslLightness(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html

    Parameters
    ----------

    hslLightness : float
      Passed on as it is.
    """
    #  void Qt3DCore::Quick::QQuick3DColorValueType::setHslLightness(qreal
    #      a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueType15setHslLightnessE'
        'd',
        hslLightness,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DColorValueType:
    """
    Gives a new Qt3DCore::Quick::QQuick3DColorValueType made by Qt's copy
    constructor: a C++ Qt3DCore::Quick::QQuick3DColorValueType of its own,
    which Python owns, holding what this one holds.
    """
    return QQuick3DColorValueType(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DColorValueType:
    """As '__copy__': C++ copies a Qt3DCore::Quick::QQuick3DColorValueType whole."""
    return QQuick3DColorValueType(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::Quick::QQuick3DColorValueType::QQuick3DColorValueType()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html
    """
    #  Qt3DCore::Quick::QQuick3DColorValueType::QQuick3DColorValueType()
    self._noteCreation(QQuick3DColorValueType, lambda: Rituals.callFrom(
        'Qt3DQuick', 'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueTypeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuick3DColorValueType) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::Quick::QQuick3DColorValueType::QQuick3DColorValueType(const
    Qt3DCore::Quick::QQuick3DColorValueType &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qquick3dcolorvaluetype.html

    Parameters
    ----------

    other : QQuick3DColorValueType
      Passed on as a value: Qt reads the C++
      Qt3DCore::Quick::QQuick3DColorValueType, which stays Python's own.
    """
    #  Qt3DCore::Quick::QQuick3DColorValueType::QQuick3DColorValueType(const
    #      Qt3DCore::Quick::QQuick3DColorValueType &other)
    self._noteCreation(QQuick3DColorValueType, lambda: Rituals.callFrom(
        'Qt3DQuick',
        'ritual_ZN8Qt3DCore5Quick22QQuick3DColorValueTypeC1ERKS1_',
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
