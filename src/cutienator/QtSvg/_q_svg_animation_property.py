"""
QSvgAnimationProperty binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgcssproperties_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSvgAnimationProperty to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QSvgCssValues


class QSvgAnimationProperty(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgAnimationProperty: a plain Python object standing
  in front of one C++ QSvgAnimationProperty.

  C++ hands a QSvgAnimationProperty around as a copy, so every C++
  QSvgAnimationProperty behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSvgAnimationProperty yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSvgAnimationProperty
  that Python can read are attributes, 5 in all: 'name', 'duration', 'delay',
  'iteration', 'easingFunction'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgAnimationProperty::~QSvgAnimationProperty()': the destructor:
    Python removes its C++ QSvgAnimationProperty by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSvgAnimationProperty is created at the first use, not by
    'QSvgAnimationProperty(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgAnimationProperty back gives a copy the ritual
    made for Python, in a new cute QSvgAnimationProperty.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgAnimationProperty'

  #  Qt's '~QSvgAnimationProperty()'. Naming it makes this a value class:
  #  Python owns every C++ QSvgAnimationProperty behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QSvgAnimationPropertyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgAnimationProperty, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  duration = Field()
  delay = Field()
  iteration = Field()
  easingFunction = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QStringView QSvgAnimationProperty::name'.
    """
    #  reads the data member QStringView QSvgAnimationProperty::name
    return self.uglySide.call('ritual_get_21QSvgAnimationProperty4name')

  @duration.GET
  def _getDuration(self) -> int:
    """
    Reads Qt's data member 'int QSvgAnimationProperty::duration'.
    """
    #  reads the data member int QSvgAnimationProperty::duration
    return self.uglySide.call('ritual_get_21QSvgAnimationProperty8duration')

  @delay.GET
  def _getDelay(self) -> int:
    """
    Reads Qt's data member 'int QSvgAnimationProperty::delay'.
    """
    #  reads the data member int QSvgAnimationProperty::delay
    return self.uglySide.call('ritual_get_21QSvgAnimationProperty5delay')

  @iteration.GET
  def _getIteration(self) -> int:
    """
    Reads Qt's data member 'int QSvgAnimationProperty::iteration'.
    """
    #  reads the data member int QSvgAnimationProperty::iteration
    return self.uglySide.call('ritual_get_21QSvgAnimationProperty9iteration')

  @easingFunction.GET
  def _getEasingFunction(self) -> QSvgCssValues.EasingFunction:
    """
    Reads Qt's data member 'QSvgCssValues::EasingFunction
    QSvgAnimationProperty::easingFunction'.
    """
    #  reads the data member QSvgCssValues::EasingFunction
    #      QSvgAnimationProperty::easingFunction
    return QSvgCssValues.EasingFunction(self.uglySide.call(
        'ritual_get_21QSvgAnimationProperty14easingFunction',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView QSvgAnimationProperty::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QStringView QSvgAnimationProperty::name
    self.uglySide.call('ritual_set_21QSvgAnimationProperty4name', value)

  @duration.SET
  def _setDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSvgAnimationProperty::duration'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('duration', value, int)
    #  writes the data member int QSvgAnimationProperty::duration
    self.uglySide.call('ritual_set_21QSvgAnimationProperty8duration', value)

  @delay.SET
  def _setDelay(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSvgAnimationProperty::delay'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('delay', value, int)
    #  writes the data member int QSvgAnimationProperty::delay
    self.uglySide.call('ritual_set_21QSvgAnimationProperty5delay', value)

  @iteration.SET
  def _setIteration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSvgAnimationProperty::iteration'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('iteration', value, int)
    #  writes the data member int QSvgAnimationProperty::iteration
    self.uglySide.call('ritual_set_21QSvgAnimationProperty9iteration', value)

  @easingFunction.SET
  def _setEasingFunction(self, value: QSvgCssValues.EasingFunction) -> None:
    """
    Writes Qt's data member 'QSvgCssValues::EasingFunction
    QSvgAnimationProperty::easingFunction'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSvgCssValues.EasingFunction):
      raise TypeException(
          'easingFunction', value, QSvgCssValues.EasingFunction)
    #  writes the data member QSvgCssValues::EasingFunction
    #      QSvgAnimationProperty::easingFunction
    self.uglySide.call(
        'ritual_set_21QSvgAnimationProperty14easingFunction', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgAnimationProperty:
    """
    Gives a new QSvgAnimationProperty made by Qt's copy constructor: a C++
    QSvgAnimationProperty of its own, which Python owns, holding what this
    one holds.
    """
    return QSvgAnimationProperty(self)

  def __deepcopy__(self, memo: dict) -> QSvgAnimationProperty:
    """As '__copy__': C++ copies a QSvgAnimationProperty whole."""
    return QSvgAnimationProperty(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSvgAnimationProperty::QSvgAnimationProperty()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimationproperty.html#QSvgAnimationProperty
    """
    #  QSvgAnimationProperty::QSvgAnimationProperty()
    self._noteCreation(QSvgAnimationProperty, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN21QSvgAnimationPropertyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSvgAnimationProperty) -> None:
    """
    Notes what was given, for Qt's
    'QSvgAnimationProperty::QSvgAnimationProperty(const QSvgAnimationProperty
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimationproperty.html#QSvgAnimationProperty

    Parameters
    ----------

    other : QSvgAnimationProperty
      Passed on as a value: Qt reads the C++ QSvgAnimationProperty, which
      stays Python's own.
    """
    #  QSvgAnimationProperty::QSvgAnimationProperty(const
    #      QSvgAnimationProperty &other)
    self._noteCreation(QSvgAnimationProperty, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN21QSvgAnimationPropertyC1ERKS_',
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


#  Qt's 'QList<QSvgAnimationProperty>': the list of QSvgAnimationProperty,
#  which 'QList[QSvgAnimationProperty]' gives. It is made here, so that there
#  is one as soon as there can be a QSvgAnimationProperty.
QList.createSpecialization(
    QSvgAnimationProperty, 'value',
    make='ritual_list_make_QSvgAnimationProperty',
    add='ritual_list_add_QSvgAnimationProperty',
    size='ritual_list_size_QSvgAnimationProperty',
    at='ritual_list_at_QSvgAnimationProperty',
    drop='ritual_list_drop_QSvgAnimationProperty',
)
