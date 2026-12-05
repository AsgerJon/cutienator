"""
QAccessibleAbstractSlider binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/rangecontrols_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAccessibleAbstractSlider to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QAccessible, QAccessibleValueInterface
from . import QAccessibleWidgetV2

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
  from . import QAbstractSlider, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAccessibleAbstractSlider(QAccessibleWidgetV2, QAccessibleValueInterface):
  """
  The cute side of Qt's QAccessibleAbstractSlider: a plain Python object
  standing in front of one C++ QAccessibleAbstractSlider.

  It is built on the cute 'QAccessibleWidgetV2', as Qt's
  QAccessibleAbstractSlider is built on Qt's QAccessibleWidgetV2, and has
  everything that class has. It is built on the cute
  'QAccessibleValueInterface' as well, as Qt's QAccessibleAbstractSlider is
  built on Qt's QAccessibleValueInterface too, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's QAccessibleAbstractSlider that has a ritual and that
  Python can call so far, 9 names in all: 'interface_cast', 'attributeKeys',
  'attributeValue', 'currentValue', 'setCurrentValue', 'maximumValue',
  'minimumValue', 'minimumStepSize', 'abstractSlider'. It can be made from
  Python, in 1 way; see '__init__'.

  What to expect
  --------------

  - The C++ QAccessibleAbstractSlider is created at the first use, not by
    'QAccessibleAbstractSlider(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleAbstractSlider.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleAbstractSlider'

  #  Qt's QAccessibleAbstractSlider is built on more than one class. The part
  #  of a C++ QAccessibleAbstractSlider that belongs to a class after the
  #  first begins somewhere inside the object, and the ritual named for that
  #  class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QAccessibleValueInterface':
          'ritual_cast_QAccessibleAbstractSlider_QAccessibleValueInterface',
  }

  #  A C++ QAccessibleAbstractSlider Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleAbstractSlider'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def attributeKeys(self) -> QList[QAccessible.Attribute]:
    """
    Calls Qt's 'QList<QAccessible::Attribute>
    QAccessibleAbstractSlider::attributeKeys() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleabstractslider.html#attributeKeys

    Returns
    -------

    QList[QAccessible.Attribute]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAccessible::Attribute>
    #      QAccessibleAbstractSlider::attributeKeys() const
    ritual = 'ritual_ZNK25QAccessibleAbstractSlider13attributeKeysEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QAccessibleAbstractSlider13attributeKeysEv'
    address = self.uglySide.call(ritual)
    return QList[QAccessible.Attribute]._cuteOwning(address)

  @overload(QAccessible.Attribute)
  def attributeValue(self, key: QAccessible.Attribute) -> QVariant:
    """
    Calls Qt's 'QVariant
    QAccessibleAbstractSlider::attributeValue(QAccessible::Attribute key)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleabstractslider.html#attributeValue

    Parameters
    ----------

    key : QAccessible.Attribute
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant
    #      QAccessibleAbstractSlider::attributeValue(QAccessible::Attribute
    #      key) const
    ritual = (
        'ritual_ZNK25QAccessibleAbstractSlider14attributeValueEN11QAccessib'
        'le9AttributeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QAccessibleAbstractSlider14attributeValueEN11QAc'
          'cessible9AttributeE')
    address = self.uglySide.call(ritual, key.value)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def currentValue(self) -> QVariant:
    """
    Calls Qt's 'QVariant QAccessibleAbstractSlider::currentValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleabstractslider.html#currentValue

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAccessibleAbstractSlider::currentValue() const
    ritual = 'ritual_ZNK25QAccessibleAbstractSlider12currentValueEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QAccessibleAbstractSlider12currentValueEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def maximumValue(self) -> QVariant:
    """
    Calls Qt's 'QVariant QAccessibleAbstractSlider::maximumValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleabstractslider.html#maximumValue

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAccessibleAbstractSlider::maximumValue() const
    ritual = 'ritual_ZNK25QAccessibleAbstractSlider12maximumValueEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QAccessibleAbstractSlider12maximumValueEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def minimumValue(self) -> QVariant:
    """
    Calls Qt's 'QVariant QAccessibleAbstractSlider::minimumValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleabstractslider.html#minimumValue

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAccessibleAbstractSlider::minimumValue() const
    ritual = 'ritual_ZNK25QAccessibleAbstractSlider12minimumValueEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QAccessibleAbstractSlider12minimumValueEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def minimumStepSize(self) -> QVariant:
    """
    Calls Qt's 'QVariant QAccessibleAbstractSlider::minimumStepSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleabstractslider.html#minimumStepSize

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAccessibleAbstractSlider::minimumStepSize() const
    ritual = 'ritual_ZNK25QAccessibleAbstractSlider15minimumStepSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QAccessibleAbstractSlider15minimumStepSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def abstractSlider(self) -> Optional[QAbstractSlider]:
    """
    Calls Qt's 'QAbstractSlider *QAccessibleAbstractSlider::abstractSlider()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleabstractslider.html#abstractSlider

    Returns
    -------

    Optional[QAbstractSlider]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractSlider *QAccessibleAbstractSlider::abstractSlider() const
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleAbstractSlider14abstractSliderEv',
    )
    from . import QAbstractSlider
    return QAbstractSlider._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QVariant)
  def setCurrentValue(self, value: QVariant) -> None:
    """
    Calls Qt's 'void QAccessibleAbstractSlider::setCurrentValue(const
    QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleabstractslider.html#setCurrentValue

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QAccessibleAbstractSlider::setCurrentValue(const QVariant &value)
    ritual = (
        'ritual_ZN25QAccessibleAbstractSlider15setCurrentValueERK8QVariant')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QAccessibleAbstractSlider15setCurrentValueERK8QVa'
          'riant')
    self.uglySide.call(ritual, self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, QAccessible.Role)
  @overload(NoneType, QAccessible.Role)
  def __init__(
      self,
      w: Optional[QWidget],
      r: QAccessible.Role = QAccessible.Role.Slider,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAccessibleAbstractSlider::QAccessibleAbstractSlider(QWidget *w,
    QAccessible::Role r)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleabstractslider.html

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    r : QAccessible.Role
      Passed on as its number. May be left out, as in Qt: it is then
      QAccessible.Role.Slider.
    """
    #  QAccessibleAbstractSlider::QAccessibleAbstractSlider(QWidget *w,
    #      QAccessible::Role r)
    self._noteCreation(QAccessibleAbstractSlider, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN25QAccessibleAbstractSliderC1EP7QWidgetN11QAccessible4Rol'
        'eE',
        self._addressOf(w), r.value,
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

  @overload(QAccessible.InterfaceType)
  def interface_cast(self, t: QAccessible.InterfaceType) -> Optional[int]:
    """
    Calls Qt's 'void
    *QAccessibleAbstractSlider::interface_cast(QAccessible::InterfaceType
    t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleabstractslider.html#interface_cast

    Parameters
    ----------

    t : QAccessible.InterfaceType
      Passed on as its number.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QAccessibleAbstractSlider::interface_cast(QAccessible::
    #      InterfaceType t)
    ritual = (
        'ritual_ZN25QAccessibleAbstractSlider14interface_castEN11QAccessibl'
        'e13InterfaceTypeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QAccessibleAbstractSlider14interface_castEN11QAcc'
          'essible13InterfaceTypeE')
    return self.uglySide.call(ritual, t.value)
