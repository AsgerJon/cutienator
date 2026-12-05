"""
QAbstractSliderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qabstractslider_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAbstractSliderPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import Qt
from . import QAbstractSlider, QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QAbstractSliderPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QAbstractSliderPrivate: a plain Python object
  standing in front of one C++ QAbstractSliderPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QAbstractSliderPrivate is
  built on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractSliderPrivate that has a ritual and that
  Python can call so far, 8 names in all: 'q_func', 'setSteps',
  'effectiveSingleStep', 'itemviewChangeSingleStep', 'bound',
  'overflowSafeAdd', 'setAdjustedSliderPosition', 'scrollByDelta'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstractSliderPrivate that Python can read are attributes, 18 in all:
  'minimum', 'maximum', 'pageStep', 'value', 'position', 'pressValue',
  'singleStep', 'singleStepFromItemView', 'viewMayChangeSingleStep',
  'offset_accumulated', 'tracking', 'blocktracking', 'pressed',
  'invertedAppearance', 'invertedControls', 'orientation',
  'repeatActionTime', 'repeatAction'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractSlider *QAbstractSliderPrivate::q_func() const':
    takes in Python what 'QAbstractSlider *QAbstractSliderPrivate::q_func()'
    takes.
  - Qt's 'QAbstractSliderPrivate::~QAbstractSliderPrivate()': the destructor:
    Python never removes a C++ QAbstractSliderPrivate.

  What to expect
  --------------

  - The C++ QAbstractSliderPrivate is created at the first use, not by
    'QAbstractSliderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractSliderPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractSliderPrivate'

  #  A C++ QAbstractSliderPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractSliderPrivate'

  #  The functions Qt calls itself that QAbstractSliderPrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'bound': (
          ('_ZNK22QAbstractSliderPrivate5boundEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractSliderPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  minimum = Field()
  maximum = Field()
  pageStep = Field()
  value = Field()
  position = Field()
  pressValue = Field()
  singleStep = Field()
  singleStepFromItemView = Field()
  viewMayChangeSingleStep = Field()
  offset_accumulated = Field()
  tracking = Field()
  blocktracking = Field()
  pressed = Field()
  invertedAppearance = Field()
  invertedControls = Field()
  orientation = Field()
  repeatActionTime = Field()
  repeatAction = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @minimum.GET
  def _getMinimum(self) -> int:
    """
    Reads Qt's data member 'int QAbstractSliderPrivate::minimum'.
    """
    #  reads the data member int QAbstractSliderPrivate::minimum
    return self.uglySide.call('ritual_get_22QAbstractSliderPrivate7minimum')

  @maximum.GET
  def _getMaximum(self) -> int:
    """
    Reads Qt's data member 'int QAbstractSliderPrivate::maximum'.
    """
    #  reads the data member int QAbstractSliderPrivate::maximum
    return self.uglySide.call('ritual_get_22QAbstractSliderPrivate7maximum')

  @pageStep.GET
  def _getPageStep(self) -> int:
    """
    Reads Qt's data member 'int QAbstractSliderPrivate::pageStep'.
    """
    #  reads the data member int QAbstractSliderPrivate::pageStep
    return self.uglySide.call('ritual_get_22QAbstractSliderPrivate8pageStep')

  @value.GET
  def _getValue(self) -> int:
    """
    Reads Qt's data member 'int QAbstractSliderPrivate::value'.
    """
    #  reads the data member int QAbstractSliderPrivate::value
    return self.uglySide.call('ritual_get_22QAbstractSliderPrivate5value')

  @position.GET
  def _getPosition(self) -> int:
    """
    Reads Qt's data member 'int QAbstractSliderPrivate::position'.
    """
    #  reads the data member int QAbstractSliderPrivate::position
    return self.uglySide.call('ritual_get_22QAbstractSliderPrivate8position')

  @pressValue.GET
  def _getPressValue(self) -> int:
    """
    Reads Qt's data member 'int QAbstractSliderPrivate::pressValue'.
    """
    #  reads the data member int QAbstractSliderPrivate::pressValue
    return self.uglySide.call(
        'ritual_get_22QAbstractSliderPrivate10pressValue',
    )

  @singleStep.GET
  def _getSingleStep(self) -> int:
    """
    Reads Qt's data member 'int QAbstractSliderPrivate::singleStep'.
    """
    #  reads the data member int QAbstractSliderPrivate::singleStep
    return self.uglySide.call(
        'ritual_get_22QAbstractSliderPrivate10singleStep',
    )

  @singleStepFromItemView.GET
  def _getSingleStepFromItemView(self) -> int:
    """
    Reads Qt's data member 'int
    QAbstractSliderPrivate::singleStepFromItemView'.
    """
    #  reads the data member int
    #      QAbstractSliderPrivate::singleStepFromItemView
    return self.uglySide.call(
        'ritual_get_22QAbstractSliderPrivate22singleStepFromItemView',
    )

  @viewMayChangeSingleStep.GET
  def _getViewMayChangeSingleStep(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractSliderPrivate::viewMayChangeSingleStep'.
    """
    #  reads the data member bool
    #      QAbstractSliderPrivate::viewMayChangeSingleStep
    return self.uglySide.call(
        'ritual_get_22QAbstractSliderPrivate23viewMayChangeSingleStep',
    )

  @offset_accumulated.GET
  def _getOffset_accumulated(self) -> float:
    """
    Reads Qt's data member 'float
    QAbstractSliderPrivate::offset_accumulated'.
    """
    #  reads the data member float QAbstractSliderPrivate::offset_accumulated
    return self.uglySide.call(
        'ritual_get_22QAbstractSliderPrivate18offset_accumulated',
    )

  @tracking.GET
  def _getTracking(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSliderPrivate::tracking'.
    """
    #  reads the data member uint QAbstractSliderPrivate::tracking
    return self.uglySide.call('ritual_get_22QAbstractSliderPrivate8tracking')

  @blocktracking.GET
  def _getBlocktracking(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSliderPrivate::blocktracking'.
    """
    #  reads the data member uint QAbstractSliderPrivate::blocktracking
    return self.uglySide.call(
        'ritual_get_22QAbstractSliderPrivate13blocktracking',
    )

  @pressed.GET
  def _getPressed(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSliderPrivate::pressed'.
    """
    #  reads the data member uint QAbstractSliderPrivate::pressed
    return self.uglySide.call('ritual_get_22QAbstractSliderPrivate7pressed')

  @invertedAppearance.GET
  def _getInvertedAppearance(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSliderPrivate::invertedAppearance'.
    """
    #  reads the data member uint QAbstractSliderPrivate::invertedAppearance
    return self.uglySide.call(
        'ritual_get_22QAbstractSliderPrivate18invertedAppearance',
    )

  @invertedControls.GET
  def _getInvertedControls(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractSliderPrivate::invertedControls'.
    """
    #  reads the data member uint QAbstractSliderPrivate::invertedControls
    return self.uglySide.call(
        'ritual_get_22QAbstractSliderPrivate16invertedControls',
    )

  @orientation.GET
  def _getOrientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation
    QAbstractSliderPrivate::orientation'.
    """
    #  reads the data member Qt::Orientation
    #      QAbstractSliderPrivate::orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_22QAbstractSliderPrivate11orientation',
    ))

  @repeatActionTime.GET
  def _getRepeatActionTime(self) -> int:
    """
    Reads Qt's data member 'int QAbstractSliderPrivate::repeatActionTime'.
    """
    #  reads the data member int QAbstractSliderPrivate::repeatActionTime
    return self.uglySide.call(
        'ritual_get_22QAbstractSliderPrivate16repeatActionTime',
    )

  @repeatAction.GET
  def _getRepeatAction(self) -> QAbstractSlider.SliderAction:
    """
    Reads Qt's data member 'QAbstractSlider::SliderAction
    QAbstractSliderPrivate::repeatAction'.
    """
    #  reads the data member QAbstractSlider::SliderAction
    #      QAbstractSliderPrivate::repeatAction
    return QAbstractSlider.SliderAction(self.uglySide.call(
        'ritual_get_22QAbstractSliderPrivate12repeatAction',
    ))

  def effectiveSingleStep(self) -> int:
    """
    Calls Qt's 'int QAbstractSliderPrivate::effectiveSingleStep() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsliderprivate.html#effectiveSingleStep
    """
    #  int QAbstractSliderPrivate::effectiveSingleStep() const
    return self.uglySide.call(
        'ritual_ZNK22QAbstractSliderPrivate19effectiveSingleStepEv',
    )

  @overload(int)
  def bound(self, val: int) -> int:
    """
    Calls Qt's 'int QAbstractSliderPrivate::bound(int val) const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsliderprivate.html#bound

    Parameters
    ----------

    val : int
      Passed on as it is.
    """
    #  int QAbstractSliderPrivate::bound(int val) const
    ritual = 'ritual_ZNK22QAbstractSliderPrivate5boundEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QAbstractSliderPrivate5boundEi'
    return self.uglySide.call(ritual, val)

  @overload(int)
  def overflowSafeAdd(self, add: int) -> int:
    """
    Calls Qt's 'int QAbstractSliderPrivate::overflowSafeAdd(int add) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsliderprivate.html#overflowSafeAdd

    Parameters
    ----------

    add : int
      Passed on as it is.
    """
    #  int QAbstractSliderPrivate::overflowSafeAdd(int add) const
    return self.uglySide.call(
        'ritual_ZNK22QAbstractSliderPrivate15overflowSafeAddEi', add,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @minimum.SET
  def _setMinimum(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractSliderPrivate::minimum'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minimum', value, int)
    #  writes the data member int QAbstractSliderPrivate::minimum
    self.uglySide.call('ritual_set_22QAbstractSliderPrivate7minimum', value)

  @maximum.SET
  def _setMaximum(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractSliderPrivate::maximum'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximum', value, int)
    #  writes the data member int QAbstractSliderPrivate::maximum
    self.uglySide.call('ritual_set_22QAbstractSliderPrivate7maximum', value)

  @pageStep.SET
  def _setPageStep(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractSliderPrivate::pageStep'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pageStep', value, int)
    #  writes the data member int QAbstractSliderPrivate::pageStep
    self.uglySide.call('ritual_set_22QAbstractSliderPrivate8pageStep', value)

  @value.SET
  def _setValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractSliderPrivate::value'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('value', value, int)
    #  writes the data member int QAbstractSliderPrivate::value
    self.uglySide.call('ritual_set_22QAbstractSliderPrivate5value', value)

  @position.SET
  def _setPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractSliderPrivate::position'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('position', value, int)
    #  writes the data member int QAbstractSliderPrivate::position
    self.uglySide.call('ritual_set_22QAbstractSliderPrivate8position', value)

  @pressValue.SET
  def _setPressValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractSliderPrivate::pressValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pressValue', value, int)
    #  writes the data member int QAbstractSliderPrivate::pressValue
    self.uglySide.call(
        'ritual_set_22QAbstractSliderPrivate10pressValue', value,
    )

  @singleStep.SET
  def _setSingleStep(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractSliderPrivate::singleStep'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('singleStep', value, int)
    #  writes the data member int QAbstractSliderPrivate::singleStep
    self.uglySide.call(
        'ritual_set_22QAbstractSliderPrivate10singleStep', value,
    )

  @singleStepFromItemView.SET
  def _setSingleStepFromItemView(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QAbstractSliderPrivate::singleStepFromItemView'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('singleStepFromItemView', value, int)
    #  writes the data member int
    #      QAbstractSliderPrivate::singleStepFromItemView
    self.uglySide.call(
        'ritual_set_22QAbstractSliderPrivate22singleStepFromItemView', value,
    )

  @viewMayChangeSingleStep.SET
  def _setViewMayChangeSingleStep(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractSliderPrivate::viewMayChangeSingleStep'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('viewMayChangeSingleStep', value, bool)
    #  writes the data member bool
    #      QAbstractSliderPrivate::viewMayChangeSingleStep
    self.uglySide.call(
        'ritual_set_22QAbstractSliderPrivate23viewMayChangeSingleStep',
        value,
    )

  @offset_accumulated.SET
  def _setOffset_accumulated(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QAbstractSliderPrivate::offset_accumulated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('offset_accumulated', value, int, float)
    #  writes the data member float
    #      QAbstractSliderPrivate::offset_accumulated
    self.uglySide.call(
        'ritual_set_22QAbstractSliderPrivate18offset_accumulated', value,
    )

  @tracking.SET
  def _setTracking(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractSliderPrivate::tracking'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tracking', value, int)
    #  writes the data member uint QAbstractSliderPrivate::tracking
    self.uglySide.call('ritual_set_22QAbstractSliderPrivate8tracking', value)

  @blocktracking.SET
  def _setBlocktracking(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractSliderPrivate::blocktracking'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('blocktracking', value, int)
    #  writes the data member uint QAbstractSliderPrivate::blocktracking
    self.uglySide.call(
        'ritual_set_22QAbstractSliderPrivate13blocktracking', value,
    )

  @pressed.SET
  def _setPressed(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractSliderPrivate::pressed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pressed', value, int)
    #  writes the data member uint QAbstractSliderPrivate::pressed
    self.uglySide.call('ritual_set_22QAbstractSliderPrivate7pressed', value)

  @invertedAppearance.SET
  def _setInvertedAppearance(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QAbstractSliderPrivate::invertedAppearance'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('invertedAppearance', value, int)
    #  writes the data member uint QAbstractSliderPrivate::invertedAppearance
    self.uglySide.call(
        'ritual_set_22QAbstractSliderPrivate18invertedAppearance', value,
    )

  @invertedControls.SET
  def _setInvertedControls(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractSliderPrivate::invertedControls'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('invertedControls', value, int)
    #  writes the data member uint QAbstractSliderPrivate::invertedControls
    self.uglySide.call(
        'ritual_set_22QAbstractSliderPrivate16invertedControls', value,
    )

  @orientation.SET
  def _setOrientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QAbstractSliderPrivate::orientation'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation
    #      QAbstractSliderPrivate::orientation
    self.uglySide.call(
        'ritual_set_22QAbstractSliderPrivate11orientation', value.value,
    )

  @repeatActionTime.SET
  def _setRepeatActionTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractSliderPrivate::repeatActionTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('repeatActionTime', value, int)
    #  writes the data member int QAbstractSliderPrivate::repeatActionTime
    self.uglySide.call(
        'ritual_set_22QAbstractSliderPrivate16repeatActionTime', value,
    )

  @repeatAction.SET
  def _setRepeatAction(self, value: QAbstractSlider.SliderAction) -> None:
    """
    Writes Qt's data member 'QAbstractSlider::SliderAction
    QAbstractSliderPrivate::repeatAction'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSlider.SliderAction):
      raise TypeException(
          'repeatAction', value, QAbstractSlider.SliderAction)
    #  writes the data member QAbstractSlider::SliderAction
    #      QAbstractSliderPrivate::repeatAction
    self.uglySide.call(
        'ritual_set_22QAbstractSliderPrivate12repeatAction', value.value,
    )

  @overload(int, int)
  def setSteps(self, single: int, page: int) -> None:
    """
    Calls Qt's 'void QAbstractSliderPrivate::setSteps(int single, int page)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsliderprivate.html#setSteps

    Parameters
    ----------

    single : int
      Passed on as it is.

    page : int
      Passed on as it is.
    """
    #  void QAbstractSliderPrivate::setSteps(int single, int page)
    self.uglySide.call(
        'ritual_ZN22QAbstractSliderPrivate8setStepsEii', single, page,
    )

  @overload(int)
  def setAdjustedSliderPosition(self, position: int) -> None:
    """
    Calls Qt's 'void QAbstractSliderPrivate::setAdjustedSliderPosition(int
    position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsliderprivate.html

    Parameters
    ----------

    position : int
      Passed on as it is.
    """
    #  void QAbstractSliderPrivate::setAdjustedSliderPosition(int position)
    self.uglySide.call(
        'ritual_ZN22QAbstractSliderPrivate25setAdjustedSliderPositionEi',
        position,
    )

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
    'QAbstractSliderPrivate::QAbstractSliderPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsliderprivate.html#QAbstractSliderPrivate
    """
    #  QAbstractSliderPrivate::QAbstractSliderPrivate()
    self._noteCreation(QAbstractSliderPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QAbstractSliderPrivateC1Ev',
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

  def q_func(self) -> Optional[QAbstractSlider]:
    """
    Calls Qt's 'QAbstractSlider *QAbstractSliderPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsliderprivate.html#q_func

    Returns
    -------

    Optional[QAbstractSlider]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractSlider *QAbstractSliderPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QAbstractSliderPrivate6q_funcEv',
    )
    return QAbstractSlider._cuteAt(address)

  @overload(int)
  def itemviewChangeSingleStep(self, step: int) -> None:
    """
    Calls Qt's 'void QAbstractSliderPrivate::itemviewChangeSingleStep(int
    step)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsliderprivate.html

    Parameters
    ----------

    step : int
      Passed on as it is.
    """
    #  void QAbstractSliderPrivate::itemviewChangeSingleStep(int step)
    self.uglySide.call(
        'ritual_ZN22QAbstractSliderPrivate24itemviewChangeSingleStepEi',
        step,
    )

  @overload(Qt.Orientation, Qt.KeyboardModifiers, int)
  def scrollByDelta(
      self,
      orientation: Qt.Orientation,
      modifiers: Qt.KeyboardModifiers,
      delta: int,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractSliderPrivate::scrollByDelta(Qt::Orientation
    orientation, Qt::KeyboardModifiers modifiers, int delta)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsliderprivate.html#scrollByDelta

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    delta : int
      Passed on as it is.
    """
    #  bool QAbstractSliderPrivate::scrollByDelta(Qt::Orientation
    #      orientation, Qt::KeyboardModifiers modifiers, int delta)
    return self.uglySide.call(
        'ritual_ZN22QAbstractSliderPrivate13scrollByDeltaEN2Qt11Orientation'
        'E6QFlagsINS0_16KeyboardModifierEEi',
        orientation.value, modifiers.value, delta,
    )
