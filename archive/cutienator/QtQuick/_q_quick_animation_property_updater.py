"""
QQuickAnimationPropertyUpdater binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimation_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickAnimationPropertyUpdater to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuickBulkValueUpdater

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']


class QQuickAnimationPropertyUpdater(QQuickBulkValueUpdater):
  """
  The cute side of Qt's QQuickAnimationPropertyUpdater: a plain Python object
  standing in front of one C++ QQuickAnimationPropertyUpdater.

  It is built on the cute 'QQuickBulkValueUpdater', as Qt's
  QQuickAnimationPropertyUpdater is built on Qt's QQuickBulkValueUpdater, and
  has everything that class has.

  C++ hands a QQuickAnimationPropertyUpdater around as a copy, so every C++
  QQuickAnimationPropertyUpdater behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuickAnimationPropertyUpdater that has a ritual and
  that Python can call so far, 2 names in all: 'setValue', 'debugUpdater'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QQuickAnimationPropertyUpdater that Python can read are attributes, 8
  in all: 'actions', 'interpolatorType', 'interpolator',
  'extendedInterpolator', 'prevInterpolatorType', 'reverse', 'fromIsSourced',
  'fromIsDefined'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickAnimationPropertyUpdater::~QQuickAnimationPropertyUpdater()':
    the destructor: Python removes its C++ QQuickAnimationPropertyUpdater by
    it, and has no other use for it.
  - Qt's 'writes the data member QVariantAnimation::Interpolator
    QQuickAnimationPropertyUpdater::interpolator': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member
    QQuickPropertyAnimationPrivate::ExtendedInterpolator
    QQuickAnimationPropertyUpdater::extendedInterpolator': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickAnimationPropertyUpdater is created at the first use, not
    by 'QQuickAnimationPropertyUpdater(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickAnimationPropertyUpdater back gives a copy the
    ritual made for Python, in a new cute QQuickAnimationPropertyUpdater.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickAnimationPropertyUpdater'

  #  A C++ QQuickAnimationPropertyUpdater Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickAnimationPropertyUpdater'

  #  Qt's '~QQuickAnimationPropertyUpdater()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickAnimationPropertyUpdater behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QQuickAnimationPropertyUpdaterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickAnimationPropertyUpdater, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  actions = Field()
  interpolatorType = Field()
  interpolator = Field()
  extendedInterpolator = Field()
  prevInterpolatorType = Field()
  reverse = Field()
  fromIsSourced = Field()
  fromIsDefined = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @actions.GET
  def _getActions(self) -> QList[QQuickStateAction]:
    """
    Reads Qt's data member 'QQuickStateActions
    QQuickAnimationPropertyUpdater::actions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickAnimationPropertyUpdater. It keeps this object alive while it is
    held.
    """
    #  reads the data member QQuickStateActions
    #      QQuickAnimationPropertyUpdater::actions
    address = self.uglySide.call(
        'ritual_get_30QQuickAnimationPropertyUpdater7actions',
    )
    from . import QQuickStateAction
    return QList[QQuickStateAction]._cuteInside(address, self)

  @interpolatorType.GET
  def _getInterpolatorType(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickAnimationPropertyUpdater::interpolatorType'.
    """
    #  reads the data member int
    #      QQuickAnimationPropertyUpdater::interpolatorType
    return self.uglySide.call(
        'ritual_get_30QQuickAnimationPropertyUpdater16interpolatorType',
    )

  @interpolator.GET
  def _getInterpolator(self) -> Optional[int]:
    """
    Reads Qt's data member 'QVariantAnimation::Interpolator
    QQuickAnimationPropertyUpdater::interpolator'.
    """
    #  reads the data member QVariantAnimation::Interpolator
    #      QQuickAnimationPropertyUpdater::interpolator
    return self.uglySide.call(
        'ritual_get_30QQuickAnimationPropertyUpdater12interpolator',
    )

  @extendedInterpolator.GET
  def _getExtendedInterpolator(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QQuickPropertyAnimationPrivate::ExtendedInterpolator
    QQuickAnimationPropertyUpdater::extendedInterpolator'.
    """
    #  reads the data member
    #      QQuickPropertyAnimationPrivate::ExtendedInterpolator
    #      QQuickAnimationPropertyUpdater::extendedInterpolator
    return self.uglySide.call(
        'ritual_get_30QQuickAnimationPropertyUpdater20extendedInterpolator',
    )

  @prevInterpolatorType.GET
  def _getPrevInterpolatorType(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickAnimationPropertyUpdater::prevInterpolatorType'.
    """
    #  reads the data member int
    #      QQuickAnimationPropertyUpdater::prevInterpolatorType
    return self.uglySide.call(
        'ritual_get_30QQuickAnimationPropertyUpdater20prevInterpolatorType',
    )

  @reverse.GET
  def _getReverse(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAnimationPropertyUpdater::reverse'.
    """
    #  reads the data member bool QQuickAnimationPropertyUpdater::reverse
    return self.uglySide.call(
        'ritual_get_30QQuickAnimationPropertyUpdater7reverse',
    )

  @fromIsSourced.GET
  def _getFromIsSourced(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickAnimationPropertyUpdater::fromIsSourced'.
    """
    #  reads the data member bool
    #      QQuickAnimationPropertyUpdater::fromIsSourced
    return self.uglySide.call(
        'ritual_get_30QQuickAnimationPropertyUpdater13fromIsSourced',
    )

  @fromIsDefined.GET
  def _getFromIsDefined(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickAnimationPropertyUpdater::fromIsDefined'.
    """
    #  reads the data member bool
    #      QQuickAnimationPropertyUpdater::fromIsDefined
    return self.uglySide.call(
        'ritual_get_30QQuickAnimationPropertyUpdater13fromIsDefined',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @actions.SET
  def _setActions(self, value: QList[QQuickStateAction]) -> None:
    """
    Writes Qt's data member 'QQuickStateActions
    QQuickAnimationPropertyUpdater::actions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickStateAction
    if isinstance(value, (list, tuple)):
      value = QList[QQuickStateAction](value)
    if not isinstance(value, QList[QQuickStateAction]):
      raise TypeException('actions', value, QList[QQuickStateAction])
    #  writes the data member QQuickStateActions
    #      QQuickAnimationPropertyUpdater::actions
    self.uglySide.call(
        'ritual_set_30QQuickAnimationPropertyUpdater7actions',
        self._valueOf(value),
    )

  @interpolatorType.SET
  def _setInterpolatorType(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickAnimationPropertyUpdater::interpolatorType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('interpolatorType', value, int)
    #  writes the data member int
    #      QQuickAnimationPropertyUpdater::interpolatorType
    self.uglySide.call(
        'ritual_set_30QQuickAnimationPropertyUpdater16interpolatorType',
        value,
    )

  @prevInterpolatorType.SET
  def _setPrevInterpolatorType(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickAnimationPropertyUpdater::prevInterpolatorType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('prevInterpolatorType', value, int)
    #  writes the data member int
    #      QQuickAnimationPropertyUpdater::prevInterpolatorType
    self.uglySide.call(
        'ritual_set_30QQuickAnimationPropertyUpdater20prevInterpolatorType',
        value,
    )

  @reverse.SET
  def _setReverse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAnimationPropertyUpdater::reverse'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('reverse', value, bool)
    #  writes the data member bool QQuickAnimationPropertyUpdater::reverse
    self.uglySide.call(
        'ritual_set_30QQuickAnimationPropertyUpdater7reverse', value,
    )

  @fromIsSourced.SET
  def _setFromIsSourced(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickAnimationPropertyUpdater::fromIsSourced'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fromIsSourced', value, bool)
    #  writes the data member bool
    #      QQuickAnimationPropertyUpdater::fromIsSourced
    self.uglySide.call(
        'ritual_set_30QQuickAnimationPropertyUpdater13fromIsSourced', value,
    )

  @fromIsDefined.SET
  def _setFromIsDefined(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickAnimationPropertyUpdater::fromIsDefined'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fromIsDefined', value, bool)
    #  writes the data member bool
    #      QQuickAnimationPropertyUpdater::fromIsDefined
    self.uglySide.call(
        'ritual_set_30QQuickAnimationPropertyUpdater13fromIsDefined', value,
    )

  @overload(float)
  def setValue(self, v: float) -> None:
    """
    Calls Qt's 'void QQuickAnimationPropertyUpdater::setValue(qreal v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationpropertyupdater.html#setValue

    Parameters
    ----------

    v : float
      Passed on as it is.
    """
    #  void QQuickAnimationPropertyUpdater::setValue(qreal v)
    ritual = 'ritual_ZN30QQuickAnimationPropertyUpdater8setValueEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN30QQuickAnimationPropertyUpdater8setValueEd'
    self.uglySide.call(ritual, v)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickAnimationPropertyUpdater:
    """
    Gives a new QQuickAnimationPropertyUpdater made by Qt's copy constructor:
    a C++ QQuickAnimationPropertyUpdater of its own, which Python owns,
    holding what this one holds.
    """
    return QQuickAnimationPropertyUpdater(self)

  def __deepcopy__(self, memo: dict) -> QQuickAnimationPropertyUpdater:
    """As '__copy__': C++ copies a QQuickAnimationPropertyUpdater whole."""
    return QQuickAnimationPropertyUpdater(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickAnimationPropertyUpdater::QQuickAnimationPropertyUpdater()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationpropertyupdater.html
    """
    #  QQuickAnimationPropertyUpdater::QQuickAnimationPropertyUpdater()
    self._noteCreation(
        QQuickAnimationPropertyUpdater, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN30QQuickAnimationPropertyUpdaterC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQuickAnimationPropertyUpdater) -> None:
    """
    Notes what was given, for Qt's
    'QQuickAnimationPropertyUpdater::QQuickAnimationPropertyUpdater(const
    QQuickAnimationPropertyUpdater &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationpropertyupdater.html

    Parameters
    ----------

    other : QQuickAnimationPropertyUpdater
      Passed on as a value: Qt reads the C++ QQuickAnimationPropertyUpdater,
      which stays Python's own.
    """
    #  QQuickAnimationPropertyUpdater::QQuickAnimationPropertyUpdater(const
    #      QQuickAnimationPropertyUpdater &other)
    self._noteCreation(
        QQuickAnimationPropertyUpdater, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN30QQuickAnimationPropertyUpdaterC1ERKS_',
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

  @overload(QDebug, int)
  def debugUpdater(self, d: QDebug, indentLevel: int) -> None:
    """
    Calls Qt's 'void QQuickAnimationPropertyUpdater::debugUpdater(QDebug d,
    int indentLevel) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationpropertyupdater.html#debugUpdater

    Parameters
    ----------

    d : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    indentLevel : int
      Passed on as it is.
    """
    #  void QQuickAnimationPropertyUpdater::debugUpdater(QDebug d, int
    #      indentLevel) const
    ritual = (
        'ritual_ZNK30QQuickAnimationPropertyUpdater12debugUpdaterE6QDebugi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK30QQuickAnimationPropertyUpdater12debugUpdaterE6QD'
          'ebugi')
    self.uglySide.call(ritual, self._valueOf(d), indentLevel)
