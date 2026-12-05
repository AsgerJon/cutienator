"""
QQuickPropertyAnimationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimation_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickPropertyAnimationPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuickAbstractAnimationPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaType, QVariant
  from ..QtQml import QAbstractAnimationJob
  from . import QQuickPropertyAnimation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractAnimationJob = WAIT['QAbstractAnimationJob']
  QMetaType = WAIT['QMetaType']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPropertyAnimationPrivate(QQuickAbstractAnimationPrivate):
  """
  The cute side of Qt's QQuickPropertyAnimationPrivate: a plain Python object
  standing in front of one C++ QQuickPropertyAnimationPrivate.

  It is built on the cute 'QQuickAbstractAnimationPrivate', as Qt's
  QQuickPropertyAnimationPrivate is built on Qt's
  QQuickAbstractAnimationPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPropertyAnimationPrivate that has a ritual and
  that Python can call so far, 3 names in all: 'q_func',
  'animationCurrentLoopChanged', 'convertVariant'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickPropertyAnimationPrivate that Python can read are attributes, 17 in
  all: 'from_', 'to', 'target', 'propertyName', 'properties', 'exclude',
  'defaultProperties', 'fromIsDefined', 'toIsDefined', 'ourPropertiesDirty',
  'defaultToInterpolatorType', 'interpolatorType', 'interpolator',
  'extendedInterpolator', 'duration', 'easing', 'actions'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickPropertyAnimation
    *QQuickPropertyAnimationPrivate::q_func() const': takes in Python what
    'QQuickPropertyAnimation *QQuickPropertyAnimationPrivate::q_func()'
    takes.
  - Qt's 'writes the data member QVariantAnimation::Interpolator
    QQuickPropertyAnimationPrivate::interpolator': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member ExtendedInterpolator
    QQuickPropertyAnimationPrivate::extendedInterpolator': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QQuickStateActions *
    QQuickPropertyAnimationPrivate::actions': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickPropertyAnimationPrivate is created at the first use, not
    by 'QQuickPropertyAnimationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPropertyAnimationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QVariant, QMetaType)
  def convertVariant(variant: QVariant, type: QMetaType) -> None:
    """
    Calls Qt's 'void QQuickPropertyAnimationPrivate::convertVariant(QVariant
    &variant, QMetaType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpropertyanimationprivate.html#convertVariant

    Parameters
    ----------

    variant : QVariant
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QQuickPropertyAnimationPrivate::convertVariant(QVariant &variant,
    #      QMetaType type)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN30QQuickPropertyAnimationPrivate14convertVariantER8QVaria'
        'nt9QMetaType',
        CuteMixin._addressOf(variant), CuteMixin._valueOf(type),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPropertyAnimationPrivate'

  #  A C++ QQuickPropertyAnimationPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPropertyAnimationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPropertyAnimationPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  from_ = Field()
  to = Field()
  target = Field()
  propertyName = Field()
  properties = Field()
  exclude = Field()
  defaultProperties = Field()
  fromIsDefined = Field()
  toIsDefined = Field()
  ourPropertiesDirty = Field()
  defaultToInterpolatorType = Field()
  interpolatorType = Field()
  interpolator = Field()
  extendedInterpolator = Field()
  duration = Field()
  easing = Field()
  actions = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @from_.GET
  def _getFrom_(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QQuickPropertyAnimationPrivate::from' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPropertyAnimationPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVariant QQuickPropertyAnimationPrivate::from
    address = self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate4from',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @to.GET
  def _getTo(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QQuickPropertyAnimationPrivate::to' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPropertyAnimationPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVariant QQuickPropertyAnimationPrivate::to
    address = self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate2to',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @target.GET
  def _getTarget(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    QQuickPropertyAnimationPrivate::target'.
    """
    #  reads the data member QObject * QQuickPropertyAnimationPrivate::target
    address = self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate6target',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @propertyName.GET
  def _getPropertyName(self) -> str:
    """
    Reads Qt's data member 'QString
    QQuickPropertyAnimationPrivate::propertyName'.
    """
    #  reads the data member QString
    #      QQuickPropertyAnimationPrivate::propertyName
    return self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate12propertyName',
    )

  @properties.GET
  def _getProperties(self) -> str:
    """
    Reads Qt's data member 'QString
    QQuickPropertyAnimationPrivate::properties'.
    """
    #  reads the data member QString
    #      QQuickPropertyAnimationPrivate::properties
    return self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate10properties',
    )

  @exclude.GET
  def _getExclude(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QQuickPropertyAnimationPrivate::exclude' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickPropertyAnimationPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QObject *>
    #      QQuickPropertyAnimationPrivate::exclude
    address = self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate7exclude',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  @defaultProperties.GET
  def _getDefaultProperties(self) -> str:
    """
    Reads Qt's data member 'QString
    QQuickPropertyAnimationPrivate::defaultProperties'.
    """
    #  reads the data member QString
    #      QQuickPropertyAnimationPrivate::defaultProperties
    return self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate17defaultProperties',
    )

  @fromIsDefined.GET
  def _getFromIsDefined(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickPropertyAnimationPrivate::fromIsDefined'.
    """
    #  reads the data member bool
    #      QQuickPropertyAnimationPrivate::fromIsDefined
    return self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate13fromIsDefined',
    )

  @toIsDefined.GET
  def _getToIsDefined(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickPropertyAnimationPrivate::toIsDefined'.
    """
    #  reads the data member bool QQuickPropertyAnimationPrivate::toIsDefined
    return self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate11toIsDefined',
    )

  @ourPropertiesDirty.GET
  def _getOurPropertiesDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickPropertyAnimationPrivate::ourPropertiesDirty'.
    """
    #  reads the data member bool
    #      QQuickPropertyAnimationPrivate::ourPropertiesDirty
    return self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate18ourPropertiesDirty',
    )

  @defaultToInterpolatorType.GET
  def _getDefaultToInterpolatorType(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickPropertyAnimationPrivate::defaultToInterpolatorType'.
    """
    #  reads the data member bool
    #      QQuickPropertyAnimationPrivate::defaultToInterpolatorType
    return self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate25defaultToInterpolator'
        'Type',
    )

  @interpolatorType.GET
  def _getInterpolatorType(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickPropertyAnimationPrivate::interpolatorType'.
    """
    #  reads the data member int
    #      QQuickPropertyAnimationPrivate::interpolatorType
    return self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate16interpolatorType',
    )

  @interpolator.GET
  def _getInterpolator(self) -> Optional[int]:
    """
    Reads Qt's data member 'QVariantAnimation::Interpolator
    QQuickPropertyAnimationPrivate::interpolator'.
    """
    #  reads the data member QVariantAnimation::Interpolator
    #      QQuickPropertyAnimationPrivate::interpolator
    return self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate12interpolator',
    )

  @extendedInterpolator.GET
  def _getExtendedInterpolator(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QQuickPropertyAnimationPrivate::ExtendedInterpolator
    QQuickPropertyAnimationPrivate::extendedInterpolator'.
    """
    #  reads the data member ExtendedInterpolator
    #      QQuickPropertyAnimationPrivate::extendedInterpolator
    return self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate20extendedInterpolator',
    )

  @duration.GET
  def _getDuration(self) -> int:
    """
    Reads Qt's data member 'int QQuickPropertyAnimationPrivate::duration'.
    """
    #  reads the data member int QQuickPropertyAnimationPrivate::duration
    return self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate8duration',
    )

  @easing.GET
  def _getEasing(self) -> QEasingCurve:
    """
    Reads Qt's data member 'QEasingCurve
    QQuickPropertyAnimationPrivate::easing' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickPropertyAnimationPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QEasingCurve
    #      QQuickPropertyAnimationPrivate::easing
    address = self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate6easing',
    )
    from ..QtCore import QEasingCurve
    return QEasingCurve._cuteInside(address, self)

  @actions.GET
  def _getActions(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQuickStateActions *
    QQuickPropertyAnimationPrivate::actions'.
    """
    #  reads the data member QQuickStateActions *
    #      QQuickPropertyAnimationPrivate::actions
    return self.uglySide.call(
        'ritual_get_30QQuickPropertyAnimationPrivate7actions',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @from_.SET
  def _setFrom_(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QQuickPropertyAnimationPrivate::from'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('from_', value, QVariant)
    #  writes the data member QVariant QQuickPropertyAnimationPrivate::from
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate4from',
        self._valueOf(value),
    )

  @to.SET
  def _setTo(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QQuickPropertyAnimationPrivate::to'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('to', value, QVariant)
    #  writes the data member QVariant QQuickPropertyAnimationPrivate::to
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate2to',
        self._valueOf(value),
    )

  @target.SET
  def _setTarget(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    QQuickPropertyAnimationPrivate::target'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('target', value, QObject, NoneType)
    #  writes the data member QObject *
    #      QQuickPropertyAnimationPrivate::target
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate6target',
        self._addressOf(value, 'QObject'),
    )

  @propertyName.SET
  def _setPropertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickPropertyAnimationPrivate::propertyName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('propertyName', value, str)
    #  writes the data member QString
    #      QQuickPropertyAnimationPrivate::propertyName
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate12propertyName', value,
    )

  @properties.SET
  def _setProperties(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickPropertyAnimationPrivate::properties'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('properties', value, str)
    #  writes the data member QString
    #      QQuickPropertyAnimationPrivate::properties
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate10properties', value,
    )

  @exclude.SET
  def _setExclude(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QQuickPropertyAnimationPrivate::exclude'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('exclude', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QQuickPropertyAnimationPrivate::exclude
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate7exclude',
        self._valueOf(value),
    )

  @defaultProperties.SET
  def _setDefaultProperties(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickPropertyAnimationPrivate::defaultProperties'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('defaultProperties', value, str)
    #  writes the data member QString
    #      QQuickPropertyAnimationPrivate::defaultProperties
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate17defaultProperties',
        value,
    )

  @fromIsDefined.SET
  def _setFromIsDefined(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickPropertyAnimationPrivate::fromIsDefined'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fromIsDefined', value, bool)
    #  writes the data member bool
    #      QQuickPropertyAnimationPrivate::fromIsDefined
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate13fromIsDefined', value,
    )

  @toIsDefined.SET
  def _setToIsDefined(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickPropertyAnimationPrivate::toIsDefined'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('toIsDefined', value, bool)
    #  writes the data member bool
    #      QQuickPropertyAnimationPrivate::toIsDefined
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate11toIsDefined', value,
    )

  @ourPropertiesDirty.SET
  def _setOurPropertiesDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickPropertyAnimationPrivate::ourPropertiesDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ourPropertiesDirty', value, bool)
    #  writes the data member bool
    #      QQuickPropertyAnimationPrivate::ourPropertiesDirty
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate18ourPropertiesDirty',
        value,
    )

  @defaultToInterpolatorType.SET
  def _setDefaultToInterpolatorType(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickPropertyAnimationPrivate::defaultToInterpolatorType'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('defaultToInterpolatorType', value, bool)
    #  writes the data member bool
    #      QQuickPropertyAnimationPrivate::defaultToInterpolatorType
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate25defaultToInterpolator'
        'Type',
        value,
    )

  @interpolatorType.SET
  def _setInterpolatorType(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickPropertyAnimationPrivate::interpolatorType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('interpolatorType', value, int)
    #  writes the data member int
    #      QQuickPropertyAnimationPrivate::interpolatorType
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate16interpolatorType',
        value,
    )

  @duration.SET
  def _setDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPropertyAnimationPrivate::duration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('duration', value, int)
    #  writes the data member int QQuickPropertyAnimationPrivate::duration
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate8duration', value,
    )

  @easing.SET
  def _setEasing(self, value: QEasingCurve) -> None:
    """
    Writes Qt's data member 'QEasingCurve
    QQuickPropertyAnimationPrivate::easing'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QEasingCurve
    if not isinstance(value, QEasingCurve):
      raise TypeException('easing', value, QEasingCurve)
    #  writes the data member QEasingCurve
    #      QQuickPropertyAnimationPrivate::easing
    self.uglySide.call(
        'ritual_set_30QQuickPropertyAnimationPrivate6easing',
        self._valueOf(value),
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
    'QQuickPropertyAnimationPrivate::QQuickPropertyAnimationPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpropertyanimationprivate.html
    """
    #  QQuickPropertyAnimationPrivate::QQuickPropertyAnimationPrivate()
    self._noteCreation(
        QQuickPropertyAnimationPrivate, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN30QQuickPropertyAnimationPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickPropertyAnimation]:
    """
    Calls Qt's 'QQuickPropertyAnimation
    *QQuickPropertyAnimationPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpropertyanimationprivate.html#q_func

    Returns
    -------

    Optional[QQuickPropertyAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPropertyAnimation *QQuickPropertyAnimationPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN30QQuickPropertyAnimationPrivate6q_funcEv',
    )
    from . import QQuickPropertyAnimation
    return QQuickPropertyAnimation._cuteAt(address)

  @overload(QAbstractAnimationJob)
  @overload(NoneType)
  def animationCurrentLoopChanged(
      self,
      job: Optional[QAbstractAnimationJob],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickPropertyAnimationPrivate::animationCurrentLoopChanged(
    QAbstractAnimationJob *job)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpropertyanimationprivate.html

    Parameters
    ----------

    job : Optional[QAbstractAnimationJob]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPropertyAnimationPrivate::animationCurrentLoopChanged(
    #      QAbstractAnimationJob *job)
    ritual = (
        'ritual_ZN30QQuickPropertyAnimationPrivate27animationCurrentLoopCha'
        'ngedEP21QAbstractAnimationJob')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuickPropertyAnimationPrivate27animationCurrentL'
          'oopChangedEP21QAbstractAnimationJob')
    self.uglySide.call(ritual, self._addressOf(job, 'QAbstractAnimationJob'))
