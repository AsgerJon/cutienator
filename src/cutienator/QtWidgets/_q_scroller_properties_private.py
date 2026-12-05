"""
QScrollerPropertiesPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qscrollerproperties_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScrollerPropertiesPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QScrollerProperties

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QScrollerPropertiesPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScrollerPropertiesPrivate: a plain Python object
  standing in front of one C++ QScrollerPropertiesPrivate.

  C++ hands a QScrollerPropertiesPrivate around as a copy, so every C++
  QScrollerPropertiesPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QScrollerPropertiesPrivate that has a ritual and
  that Python can call so far, 1 name in all: '__eq__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QScrollerPropertiesPrivate that Python can read are attributes, 20 in all:
  'mousePressEventDelay', 'dragStartDistance', 'dragVelocitySmoothingFactor',
  'axisLockThreshold', 'scrollingCurve', 'decelerationFactor',
  'minimumVelocity', 'maximumVelocity', 'maximumClickThroughVelocity',
  'acceleratingFlickMaximumTime', 'acceleratingFlickSpeedupFactor',
  'snapPositionRatio', 'snapTime', 'overshootDragResistanceFactor',
  'overshootDragDistanceFactor', 'overshootScrollDistanceFactor',
  'overshootScrollTime', 'hOvershootPolicy', 'vOvershootPolicy', 'frameRate';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScrollerPropertiesPrivate::~QScrollerPropertiesPrivate()': the
    destructor: Python removes its C++ QScrollerPropertiesPrivate by it, and
    has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QScrollerPropertiesPrivate is created at the first use, not by
    'QScrollerPropertiesPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScrollerPropertiesPrivate back gives a copy the
    ritual made for Python, in a new cute QScrollerPropertiesPrivate.
  - Each name of Qt's QScrollerPropertiesPrivate that has no cute function
    yet, 'defaults', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScrollerPropertiesPrivate'

  #  Qt's '~QScrollerPropertiesPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QScrollerPropertiesPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QScrollerPropertiesPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScrollerPropertiesPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  mousePressEventDelay = Field()
  dragStartDistance = Field()
  dragVelocitySmoothingFactor = Field()
  axisLockThreshold = Field()
  scrollingCurve = Field()
  decelerationFactor = Field()
  minimumVelocity = Field()
  maximumVelocity = Field()
  maximumClickThroughVelocity = Field()
  acceleratingFlickMaximumTime = Field()
  acceleratingFlickSpeedupFactor = Field()
  snapPositionRatio = Field()
  snapTime = Field()
  overshootDragResistanceFactor = Field()
  overshootDragDistanceFactor = Field()
  overshootScrollDistanceFactor = Field()
  overshootScrollTime = Field()
  hOvershootPolicy = Field()
  vOvershootPolicy = Field()
  frameRate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mousePressEventDelay.GET
  def _getMousePressEventDelay(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::mousePressEventDelay'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::mousePressEventDelay
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate20mousePressEventDelay',
    )

  @dragStartDistance.GET
  def _getDragStartDistance(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::dragStartDistance'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::dragStartDistance
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate17dragStartDistance',
    )

  @dragVelocitySmoothingFactor.GET
  def _getDragVelocitySmoothingFactor(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::dragVelocitySmoothingFactor'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::dragVelocitySmoothingFactor
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate27dragVelocitySmoothingFact'
        'or',
    )

  @axisLockThreshold.GET
  def _getAxisLockThreshold(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::axisLockThreshold'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::axisLockThreshold
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate17axisLockThreshold',
    )

  @scrollingCurve.GET
  def _getScrollingCurve(self) -> QEasingCurve:
    """
    Reads Qt's data member 'QEasingCurve
    QScrollerPropertiesPrivate::scrollingCurve' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QScrollerPropertiesPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QEasingCurve
    #      QScrollerPropertiesPrivate::scrollingCurve
    address = self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate14scrollingCurve',
    )
    from ..QtCore import QEasingCurve
    return QEasingCurve._cuteInside(address, self)

  @decelerationFactor.GET
  def _getDecelerationFactor(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::decelerationFactor'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::decelerationFactor
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate18decelerationFactor',
    )

  @minimumVelocity.GET
  def _getMinimumVelocity(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::minimumVelocity'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::minimumVelocity
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate15minimumVelocity',
    )

  @maximumVelocity.GET
  def _getMaximumVelocity(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::maximumVelocity'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::maximumVelocity
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate15maximumVelocity',
    )

  @maximumClickThroughVelocity.GET
  def _getMaximumClickThroughVelocity(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::maximumClickThroughVelocity'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::maximumClickThroughVelocity
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate27maximumClickThroughVeloci'
        'ty',
    )

  @acceleratingFlickMaximumTime.GET
  def _getAcceleratingFlickMaximumTime(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::acceleratingFlickMaximumTime'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::acceleratingFlickMaximumTime
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate28acceleratingFlickMaximumT'
        'ime',
    )

  @acceleratingFlickSpeedupFactor.GET
  def _getAcceleratingFlickSpeedupFactor(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::acceleratingFlickSpeedupFactor'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::acceleratingFlickSpeedupFactor
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate30acceleratingFlickSpeedupF'
        'actor',
    )

  @snapPositionRatio.GET
  def _getSnapPositionRatio(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::snapPositionRatio'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::snapPositionRatio
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate17snapPositionRatio',
    )

  @snapTime.GET
  def _getSnapTime(self) -> float:
    """
    Reads Qt's data member 'qreal QScrollerPropertiesPrivate::snapTime'.
    """
    #  reads the data member qreal QScrollerPropertiesPrivate::snapTime
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate8snapTime',
    )

  @overshootDragResistanceFactor.GET
  def _getOvershootDragResistanceFactor(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::overshootDragResistanceFactor'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::overshootDragResistanceFactor
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate29overshootDragResistanceFa'
        'ctor',
    )

  @overshootDragDistanceFactor.GET
  def _getOvershootDragDistanceFactor(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::overshootDragDistanceFactor'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::overshootDragDistanceFactor
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate27overshootDragDistanceFact'
        'or',
    )

  @overshootScrollDistanceFactor.GET
  def _getOvershootScrollDistanceFactor(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::overshootScrollDistanceFactor'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::overshootScrollDistanceFactor
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate29overshootScrollDistanceFa'
        'ctor',
    )

  @overshootScrollTime.GET
  def _getOvershootScrollTime(self) -> float:
    """
    Reads Qt's data member 'qreal
    QScrollerPropertiesPrivate::overshootScrollTime'.
    """
    #  reads the data member qreal
    #      QScrollerPropertiesPrivate::overshootScrollTime
    return self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate19overshootScrollTime',
    )

  @hOvershootPolicy.GET
  def _getHOvershootPolicy(self) -> QScrollerProperties.OvershootPolicy:
    """
    Reads Qt's data member 'QScrollerProperties::OvershootPolicy
    QScrollerPropertiesPrivate::hOvershootPolicy'.
    """
    #  reads the data member QScrollerProperties::OvershootPolicy
    #      QScrollerPropertiesPrivate::hOvershootPolicy
    return QScrollerProperties.OvershootPolicy(self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate16hOvershootPolicy',
    ))

  @vOvershootPolicy.GET
  def _getVOvershootPolicy(self) -> QScrollerProperties.OvershootPolicy:
    """
    Reads Qt's data member 'QScrollerProperties::OvershootPolicy
    QScrollerPropertiesPrivate::vOvershootPolicy'.
    """
    #  reads the data member QScrollerProperties::OvershootPolicy
    #      QScrollerPropertiesPrivate::vOvershootPolicy
    return QScrollerProperties.OvershootPolicy(self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate16vOvershootPolicy',
    ))

  @frameRate.GET
  def _getFrameRate(self) -> QScrollerProperties.FrameRates:
    """
    Reads Qt's data member 'QScrollerProperties::FrameRates
    QScrollerPropertiesPrivate::frameRate'.
    """
    #  reads the data member QScrollerProperties::FrameRates
    #      QScrollerPropertiesPrivate::frameRate
    return QScrollerProperties.FrameRates(self.uglySide.call(
        'ritual_get_26QScrollerPropertiesPrivate9frameRate',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mousePressEventDelay.SET
  def _setMousePressEventDelay(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::mousePressEventDelay'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('mousePressEventDelay', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::mousePressEventDelay
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate20mousePressEventDelay',
        value,
    )

  @dragStartDistance.SET
  def _setDragStartDistance(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::dragStartDistance'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dragStartDistance', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::dragStartDistance
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate17dragStartDistance', value,
    )

  @dragVelocitySmoothingFactor.SET
  def _setDragVelocitySmoothingFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::dragVelocitySmoothingFactor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dragVelocitySmoothingFactor', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::dragVelocitySmoothingFactor
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate27dragVelocitySmoothingFact'
        'or',
        value,
    )

  @axisLockThreshold.SET
  def _setAxisLockThreshold(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::axisLockThreshold'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('axisLockThreshold', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::axisLockThreshold
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate17axisLockThreshold', value,
    )

  @scrollingCurve.SET
  def _setScrollingCurve(self, value: QEasingCurve) -> None:
    """
    Writes Qt's data member 'QEasingCurve
    QScrollerPropertiesPrivate::scrollingCurve'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QEasingCurve
    if not isinstance(value, QEasingCurve):
      raise TypeException('scrollingCurve', value, QEasingCurve)
    #  writes the data member QEasingCurve
    #      QScrollerPropertiesPrivate::scrollingCurve
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate14scrollingCurve',
        self._valueOf(value),
    )

  @decelerationFactor.SET
  def _setDecelerationFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::decelerationFactor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('decelerationFactor', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::decelerationFactor
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate18decelerationFactor', value,
    )

  @minimumVelocity.SET
  def _setMinimumVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::minimumVelocity'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('minimumVelocity', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::minimumVelocity
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate15minimumVelocity', value,
    )

  @maximumVelocity.SET
  def _setMaximumVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::maximumVelocity'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maximumVelocity', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::maximumVelocity
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate15maximumVelocity', value,
    )

  @maximumClickThroughVelocity.SET
  def _setMaximumClickThroughVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::maximumClickThroughVelocity'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maximumClickThroughVelocity', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::maximumClickThroughVelocity
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate27maximumClickThroughVeloci'
        'ty',
        value,
    )

  @acceleratingFlickMaximumTime.SET
  def _setAcceleratingFlickMaximumTime(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::acceleratingFlickMaximumTime'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('acceleratingFlickMaximumTime', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::acceleratingFlickMaximumTime
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate28acceleratingFlickMaximumT'
        'ime',
        value,
    )

  @acceleratingFlickSpeedupFactor.SET
  def _setAcceleratingFlickSpeedupFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::acceleratingFlickSpeedupFactor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException(
          'acceleratingFlickSpeedupFactor', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::acceleratingFlickSpeedupFactor
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate30acceleratingFlickSpeedupF'
        'actor',
        value,
    )

  @snapPositionRatio.SET
  def _setSnapPositionRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::snapPositionRatio'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('snapPositionRatio', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::snapPositionRatio
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate17snapPositionRatio', value,
    )

  @snapTime.SET
  def _setSnapTime(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QScrollerPropertiesPrivate::snapTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('snapTime', value, int, float)
    #  writes the data member qreal QScrollerPropertiesPrivate::snapTime
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate8snapTime', value,
    )

  @overshootDragResistanceFactor.SET
  def _setOvershootDragResistanceFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::overshootDragResistanceFactor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('overshootDragResistanceFactor', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::overshootDragResistanceFactor
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate29overshootDragResistanceFa'
        'ctor',
        value,
    )

  @overshootDragDistanceFactor.SET
  def _setOvershootDragDistanceFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::overshootDragDistanceFactor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('overshootDragDistanceFactor', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::overshootDragDistanceFactor
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate27overshootDragDistanceFact'
        'or',
        value,
    )

  @overshootScrollDistanceFactor.SET
  def _setOvershootScrollDistanceFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::overshootScrollDistanceFactor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('overshootScrollDistanceFactor', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::overshootScrollDistanceFactor
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate29overshootScrollDistanceFa'
        'ctor',
        value,
    )

  @overshootScrollTime.SET
  def _setOvershootScrollTime(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QScrollerPropertiesPrivate::overshootScrollTime'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('overshootScrollTime', value, int, float)
    #  writes the data member qreal
    #      QScrollerPropertiesPrivate::overshootScrollTime
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate19overshootScrollTime',
        value,
    )

  @hOvershootPolicy.SET
  def _setHOvershootPolicy(
      self,
      value: QScrollerProperties.OvershootPolicy,
  ) -> None:
    """
    Writes Qt's data member 'QScrollerProperties::OvershootPolicy
    QScrollerPropertiesPrivate::hOvershootPolicy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QScrollerProperties.OvershootPolicy):
      raise TypeException(
          'hOvershootPolicy', value, QScrollerProperties.OvershootPolicy)
    #  writes the data member QScrollerProperties::OvershootPolicy
    #      QScrollerPropertiesPrivate::hOvershootPolicy
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate16hOvershootPolicy',
        value.value,
    )

  @vOvershootPolicy.SET
  def _setVOvershootPolicy(
      self,
      value: QScrollerProperties.OvershootPolicy,
  ) -> None:
    """
    Writes Qt's data member 'QScrollerProperties::OvershootPolicy
    QScrollerPropertiesPrivate::vOvershootPolicy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QScrollerProperties.OvershootPolicy):
      raise TypeException(
          'vOvershootPolicy', value, QScrollerProperties.OvershootPolicy)
    #  writes the data member QScrollerProperties::OvershootPolicy
    #      QScrollerPropertiesPrivate::vOvershootPolicy
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate16vOvershootPolicy',
        value.value,
    )

  @frameRate.SET
  def _setFrameRate(self, value: QScrollerProperties.FrameRates) -> None:
    """
    Writes Qt's data member 'QScrollerProperties::FrameRates
    QScrollerPropertiesPrivate::frameRate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QScrollerProperties.FrameRates):
      raise TypeException('frameRate', value, QScrollerProperties.FrameRates)
    #  writes the data member QScrollerProperties::FrameRates
    #      QScrollerPropertiesPrivate::frameRate
    self.uglySide.call(
        'ritual_set_26QScrollerPropertiesPrivate9frameRate', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QScrollerPropertiesPrivate:
    """
    Gives a new QScrollerPropertiesPrivate made by Qt's copy constructor: a
    C++ QScrollerPropertiesPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QScrollerPropertiesPrivate(self)

  def __deepcopy__(self, memo: dict) -> QScrollerPropertiesPrivate:
    """As '__copy__': C++ copies a QScrollerPropertiesPrivate whole."""
    return QScrollerPropertiesPrivate(self)

  @overload(THIS)
  def __eq__(self, p: QScrollerPropertiesPrivate) -> bool:
    """
    Calls Qt's 'bool QScrollerPropertiesPrivate::operator==(const
    QScrollerPropertiesPrivate &a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollerpropertiesprivate.html#operator==

    Parameters
    ----------

    p : QScrollerPropertiesPrivate
      Passed on as a value: Qt reads the C++ QScrollerPropertiesPrivate,
      which stays Python's own.
    """
    #  bool QScrollerPropertiesPrivate::operator==(const
    #      QScrollerPropertiesPrivate &a0) const
    return self.uglySide.call(
        'ritual_ZNK26QScrollerPropertiesPrivateeqERKS_', self._valueOf(p),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScrollerPropertiesPrivate::QScrollerPropertiesPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollerpropertiesprivate.html
    """
    #  QScrollerPropertiesPrivate::QScrollerPropertiesPrivate()
    self._noteCreation(QScrollerPropertiesPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN26QScrollerPropertiesPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QScrollerPropertiesPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QScrollerPropertiesPrivate::QScrollerPropertiesPrivate(const
    QScrollerPropertiesPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollerpropertiesprivate.html

    Parameters
    ----------

    other : QScrollerPropertiesPrivate
      Passed on as a value: Qt reads the C++ QScrollerPropertiesPrivate,
      which stays Python's own.
    """
    #  QScrollerPropertiesPrivate::QScrollerPropertiesPrivate(const
    #      QScrollerPropertiesPrivate &other)
    self._noteCreation(QScrollerPropertiesPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN26QScrollerPropertiesPrivateC1ERKS_',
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

  @staticmethod
  def defaults(*__, **_) -> Never:
    """
    Qt's 'QScrollerPropertiesPrivate
    *QScrollerPropertiesPrivate::defaults()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'systemDefaults'.
    """
    raise NotImplementedError(
        "'QScrollerPropertiesPrivate.defaults' has no cute function yet. "
        "Qt's 'QScrollerPropertiesPrivate "
        "*QScrollerPropertiesPrivate::defaults()': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'systemDefaults'.")
