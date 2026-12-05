"""
QQuickPointingDeviceExtra binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickdeliveryagent_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickPointingDeviceExtra to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QQuickPointingDeviceExtra(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickPointingDeviceExtra: a plain Python object
  standing in front of one C++ QQuickPointingDeviceExtra.

  C++ hands a QQuickPointingDeviceExtra around as a copy, so every C++
  QQuickPointingDeviceExtra behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuickPointingDeviceExtra yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuickPointingDeviceExtra that Python can read are attributes, 1 in all:
  'deliveryTargets'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickPointingDeviceExtra::~QQuickPointingDeviceExtra()': the
    destructor: Python removes its C++ QQuickPointingDeviceExtra by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuickPointingDeviceExtra is created at the first use, not by
    'QQuickPointingDeviceExtra(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickPointingDeviceExtra back gives a copy the
    ritual made for Python, in a new cute QQuickPointingDeviceExtra.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPointingDeviceExtra'

  #  Qt's '~QQuickPointingDeviceExtra()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickPointingDeviceExtra behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QQuickPointingDeviceExtraD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPointingDeviceExtra, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  deliveryTargets = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @deliveryTargets.GET
  def _getDeliveryTargets(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QQuickPointingDeviceExtra::deliveryTargets' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickPointingDeviceExtra. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QObject *>
    #      QQuickPointingDeviceExtra::deliveryTargets
    address = self.uglySide.call(
        'ritual_get_25QQuickPointingDeviceExtra15deliveryTargets',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @deliveryTargets.SET
  def _setDeliveryTargets(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QQuickPointingDeviceExtra::deliveryTargets'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('deliveryTargets', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QQuickPointingDeviceExtra::deliveryTargets
    self.uglySide.call(
        'ritual_set_25QQuickPointingDeviceExtra15deliveryTargets',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickPointingDeviceExtra:
    """
    Gives a new QQuickPointingDeviceExtra made by Qt's copy constructor: a
    C++ QQuickPointingDeviceExtra of its own, which Python owns, holding what
    this one holds.
    """
    return QQuickPointingDeviceExtra(self)

  def __deepcopy__(self, memo: dict) -> QQuickPointingDeviceExtra:
    """As '__copy__': C++ copies a QQuickPointingDeviceExtra whole."""
    return QQuickPointingDeviceExtra(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickPointingDeviceExtra::QQuickPointingDeviceExtra()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpointingdeviceextra.html
    """
    #  QQuickPointingDeviceExtra::QQuickPointingDeviceExtra()
    self._noteCreation(QQuickPointingDeviceExtra, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QQuickPointingDeviceExtraC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickPointingDeviceExtra) -> None:
    """
    Notes what was given, for Qt's
    'QQuickPointingDeviceExtra::QQuickPointingDeviceExtra(const
    QQuickPointingDeviceExtra &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpointingdeviceextra.html

    Parameters
    ----------

    other : QQuickPointingDeviceExtra
      Passed on as a value: Qt reads the C++ QQuickPointingDeviceExtra, which
      stays Python's own.
    """
    #  QQuickPointingDeviceExtra::QQuickPointingDeviceExtra(const
    #      QQuickPointingDeviceExtra &other)
    self._noteCreation(QQuickPointingDeviceExtra, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QQuickPointingDeviceExtraC1ERKS_',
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
