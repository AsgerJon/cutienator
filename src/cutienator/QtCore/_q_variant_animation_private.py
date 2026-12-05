"""
QVariantAnimationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qvariantanimation_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QVariantAnimationPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QAbstractAnimationPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QEasingCurve, QVariant, QVariantAnimation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEasingCurve = WAIT['QEasingCurve']
  QVariant = WAIT['QVariant']
  QVariantAnimation = WAIT['QVariantAnimation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVariantAnimationPrivate(QAbstractAnimationPrivate):
  """
  The cute side of Qt's QVariantAnimationPrivate: a plain Python object
  standing in front of one C++ QVariantAnimationPrivate.

  It is built on the cute 'QAbstractAnimationPrivate', as Qt's
  QVariantAnimationPrivate is built on Qt's QAbstractAnimationPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QVariantAnimationPrivate that has a ritual and that
  Python can call so far, 14 names in all: 'q_func', 'get',
  'setDefaultStartEndValue', 'setEasingCurve', '_qt_property_easing_offset',
  'setDuration', '_qt_property_duration_offset',
  'setCurrentValueForProgress', 'recalculateCurrentInterval', 'setValueAt',
  'valueAt', 'convertValues', 'updateInterpolator', 'getInterpolator'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QVariantAnimationPrivate that Python can read are attributes, 3 in all:
  'currentValue', 'defaultStartEndValue', 'interpolator'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QVariantAnimation *QVariantAnimationPrivate::q_func() const':
    takes in Python what 'QVariantAnimation
    *QVariantAnimationPrivate::q_func()' takes.
  - Qt's 'QVariantAnimationPrivate::~QVariantAnimationPrivate()': the
    destructor: Python never removes a C++ QVariantAnimationPrivate.
  - Qt's 'writes the data member QVariantAnimation::Interpolator
    QVariantAnimationPrivate::interpolator': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QVariantAnimationPrivate is created at the first use, not by
    'QVariantAnimationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVariantAnimationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QVariantAnimation)
  @overload(NoneType)
  def get(
      q: Optional[QVariantAnimation],
  ) -> Optional[QVariantAnimationPrivate]:
    """
    Calls Qt's 'QVariantAnimationPrivate
    *QVariantAnimationPrivate::get(QVariantAnimation *q)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariantanimationprivate.html#get

    Parameters
    ----------

    q : Optional[QVariantAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QVariantAnimationPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QVariantAnimationPrivate
    #      *QVariantAnimationPrivate::get(QVariantAnimation *q)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN24QVariantAnimationPrivate3getEP17QVariantAnimation',
        CuteMixin._addressOf(q),
    )
    return QVariantAnimationPrivate._cuteAt(address)

  @staticmethod
  def _qt_property_easing_offset() -> int:
    """
    Calls Qt's 'size_t
    QVariantAnimationPrivate::_qt_property_easing_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html
    """
    #  size_t QVariantAnimationPrivate::_qt_property_easing_offset()
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN24QVariantAnimationPrivate26_qt_property_easing_offsetEv',
    )

  @staticmethod
  def _qt_property_duration_offset() -> int:
    """
    Calls Qt's 'size_t
    QVariantAnimationPrivate::_qt_property_duration_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html
    """
    #  size_t QVariantAnimationPrivate::_qt_property_duration_offset()
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN24QVariantAnimationPrivate28_qt_property_duration_offsetE'
        'v',
    )

  @staticmethod
  @overload(int)
  def getInterpolator(interpolationType: int) -> Optional[int]:
    """
    Calls Qt's 'QVariantAnimation::Interpolator
    QVariantAnimationPrivate::getInterpolator(int interpolationType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html#getInterpolator

    Parameters
    ----------

    interpolationType : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QVariant (*)(const void *, const void *,
      qreal)', as a number; None when Qt gave back no address.
    """
    #  QVariantAnimation::Interpolator
    #      QVariantAnimationPrivate::getInterpolator(int interpolationType)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN24QVariantAnimationPrivate15getInterpolatorEi',
        interpolationType,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVariantAnimationPrivate'

  #  A C++ QVariantAnimationPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVariantAnimationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVariantAnimationPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  currentValue = Field()
  defaultStartEndValue = Field()
  interpolator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentValue.GET
  def _getCurrentValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QVariantAnimationPrivate::currentValue'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QVariantAnimationPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant QVariantAnimationPrivate::currentValue
    address = self.uglySide.call(
        'ritual_get_24QVariantAnimationPrivate12currentValue',
    )
    from . import QVariant
    return QVariant._cuteInside(address, self)

  @defaultStartEndValue.GET
  def _getDefaultStartEndValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    QVariantAnimationPrivate::defaultStartEndValue' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QVariantAnimationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariant
    #      QVariantAnimationPrivate::defaultStartEndValue
    address = self.uglySide.call(
        'ritual_get_24QVariantAnimationPrivate20defaultStartEndValue',
    )
    from . import QVariant
    return QVariant._cuteInside(address, self)

  @interpolator.GET
  def _getInterpolator(self) -> Optional[int]:
    """
    Reads Qt's data member 'QVariantAnimation::Interpolator
    QVariantAnimationPrivate::interpolator'.
    """
    #  reads the data member QVariantAnimation::Interpolator
    #      QVariantAnimationPrivate::interpolator
    return self.uglySide.call(
        'ritual_get_24QVariantAnimationPrivate12interpolator',
    )

  @overload(float)
  def valueAt(self, step: float) -> QVariant:
    """
    Calls Qt's 'QVariant QVariantAnimationPrivate::valueAt(qreal step)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html#valueAt

    Parameters
    ----------

    step : float
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QVariantAnimationPrivate::valueAt(qreal step) const
    address = self.uglySide.call(
        'ritual_ZNK24QVariantAnimationPrivate7valueAtEd', step,
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentValue.SET
  def _setCurrentValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QVariantAnimationPrivate::currentValue'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('currentValue', value, QVariant)
    #  writes the data member QVariant QVariantAnimationPrivate::currentValue
    self.uglySide.call(
        'ritual_set_24QVariantAnimationPrivate12currentValue',
        self._valueOf(value),
    )

  @defaultStartEndValue.SET
  def _setDefaultStartEndValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QVariantAnimationPrivate::defaultStartEndValue'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('defaultStartEndValue', value, QVariant)
    #  writes the data member QVariant
    #      QVariantAnimationPrivate::defaultStartEndValue
    self.uglySide.call(
        'ritual_set_24QVariantAnimationPrivate20defaultStartEndValue',
        self._valueOf(value),
    )

  @overload(QVariant)
  def setDefaultStartEndValue(self, value: QVariant) -> None:
    """
    Calls Qt's 'void QVariantAnimationPrivate::setDefaultStartEndValue(const
    QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QVariantAnimationPrivate::setDefaultStartEndValue(const QVariant
    #      &value)
    self.uglySide.call(
        'ritual_ZN24QVariantAnimationPrivate23setDefaultStartEndValueERK8QV'
        'ariant',
        self._valueOf(value),
    )

  @overload(QEasingCurve)
  def setEasingCurve(self, easing: QEasingCurve) -> None:
    """
    Calls Qt's 'void QVariantAnimationPrivate::setEasingCurve(const
    QEasingCurve &easing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html#setEasingCurve

    Parameters
    ----------

    easing : QEasingCurve
      Passed on as a value: Qt reads the C++ QEasingCurve, which stays
      Python's own.
    """
    #  void QVariantAnimationPrivate::setEasingCurve(const QEasingCurve
    #      &easing)
    self.uglySide.call(
        'ritual_ZN24QVariantAnimationPrivate14setEasingCurveERK12QEasingCur'
        've',
        self._valueOf(easing),
    )

  @overload(int)
  def setDuration(self, msecs: int) -> None:
    """
    Calls Qt's 'void QVariantAnimationPrivate::setDuration(int msecs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html#setDuration

    Parameters
    ----------

    msecs : int
      Passed on as it is.
    """
    #  void QVariantAnimationPrivate::setDuration(int msecs)
    self.uglySide.call(
        'ritual_ZN24QVariantAnimationPrivate11setDurationEi', msecs,
    )

  @overload(float)
  def setCurrentValueForProgress(self, progress: float) -> None:
    """
    Calls Qt's 'void
    QVariantAnimationPrivate::setCurrentValueForProgress(const qreal
    progress)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html

    Parameters
    ----------

    progress : float
      Passed on as it is.
    """
    #  void QVariantAnimationPrivate::setCurrentValueForProgress(const qreal
    #      progress)
    self.uglySide.call(
        'ritual_ZN24QVariantAnimationPrivate26setCurrentValueForProgressEd',
        progress,
    )

  @overload(float, QVariant)
  def setValueAt(self, step: float, value: QVariant) -> None:
    """
    Calls Qt's 'void QVariantAnimationPrivate::setValueAt(qreal a0, const
    QVariant &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html#setValueAt

    Parameters
    ----------

    step : float
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QVariantAnimationPrivate::setValueAt(qreal a0, const QVariant
    #      &a1)
    self.uglySide.call(
        'ritual_ZN24QVariantAnimationPrivate10setValueAtEdRK8QVariant',
        step, self._valueOf(value),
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
    'QVariantAnimationPrivate::QVariantAnimationPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html
    """
    #  QVariantAnimationPrivate::QVariantAnimationPrivate()
    self._noteCreation(QVariantAnimationPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN24QVariantAnimationPrivateC1Ev',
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

  def q_func(self) -> Optional[QVariantAnimation]:
    """
    Calls Qt's 'QVariantAnimation *QVariantAnimationPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html#q_func

    Returns
    -------

    Optional[QVariantAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QVariantAnimation *QVariantAnimationPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QVariantAnimationPrivate6q_funcEv',
    )
    from . import QVariantAnimation
    return QVariantAnimation._cuteAt(address)

  @overload()
  @overload(bool)
  def recalculateCurrentInterval(self, force: bool = False) -> None:
    """
    Calls Qt's 'void
    QVariantAnimationPrivate::recalculateCurrentInterval(bool force)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html

    Parameters
    ----------

    force : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QVariantAnimationPrivate::recalculateCurrentInterval(bool force)
    self.uglySide.call(
        'ritual_ZN24QVariantAnimationPrivate26recalculateCurrentIntervalEb',
        force,
    )

  @overload(int)
  def convertValues(self, t: int) -> None:
    """
    Calls Qt's 'void QVariantAnimationPrivate::convertValues(int t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html#convertValues

    Parameters
    ----------

    t : int
      Passed on as it is.
    """
    #  void QVariantAnimationPrivate::convertValues(int t)
    self.uglySide.call(
        'ritual_ZN24QVariantAnimationPrivate13convertValuesEi', t,
    )

  def updateInterpolator(self) -> None:
    """
    Calls Qt's 'void QVariantAnimationPrivate::updateInterpolator()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariantanimationprivate.html#updateInterpolator
    """
    #  void QVariantAnimationPrivate::updateInterpolator()
    self.uglySide.call(
        'ritual_ZN24QVariantAnimationPrivate18updateInterpolatorEv',
    )
