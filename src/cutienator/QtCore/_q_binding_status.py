"""
QBindingStatus binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qbindingstorage.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBindingStatus(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBindingStatus: a plain Python object standing in
  front of one C++ QBindingStatus.

  C++ hands a QBindingStatus around as a copy, so every C++ QBindingStatus
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QBindingStatus yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QBindingStatus that Python
  can read are attributes, 4 in all: 'currentlyEvaluatingBinding',
  'currentCompatProperty', 'threadId', 'groupUpdateData'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBindingStatus::~QBindingStatus()': the destructor: Python removes
    its C++ QBindingStatus by it, and has no other use for it.
  - Qt's 'writes the data member Qt::HANDLE QBindingStatus::threadId': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPropertyDelayedNotifications *
    QBindingStatus::groupUpdateData': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QBindingStatus is created at the first use, not by
    'QBindingStatus(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBindingStatus back gives a copy the ritual made for
    Python, in a new cute QBindingStatus.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBindingStatus'

  #  Qt's '~QBindingStatus()'. Naming it makes this a value class: Python
  #  owns every C++ QBindingStatus behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QBindingStatusD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBindingStatus, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  currentlyEvaluatingBinding = Field()
  currentCompatProperty = Field()
  threadId = Field()
  groupUpdateData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentlyEvaluatingBinding.GET
  def _getCurrentlyEvaluatingBinding(
      self,
  ) -> Optional[QtPrivate.BindingEvaluationState]:
    """
    Reads Qt's data member 'QtPrivate::BindingEvaluationState *
    QBindingStatus::currentlyEvaluatingBinding'.
    """
    #  reads the data member QtPrivate::BindingEvaluationState *
    #      QBindingStatus::currentlyEvaluatingBinding
    address = self.uglySide.call(
        'ritual_get_14QBindingStatus26currentlyEvaluatingBinding',
    )
    return QtPrivate.BindingEvaluationState._cuteAt(address)

  @currentCompatProperty.GET
  def _getCurrentCompatProperty(
      self,
  ) -> Optional[QtPrivate.CompatPropertySafePoint]:
    """
    Reads Qt's data member 'QtPrivate::CompatPropertySafePoint *
    QBindingStatus::currentCompatProperty'.
    """
    #  reads the data member QtPrivate::CompatPropertySafePoint *
    #      QBindingStatus::currentCompatProperty
    address = self.uglySide.call(
        'ritual_get_14QBindingStatus21currentCompatProperty',
    )
    return QtPrivate.CompatPropertySafePoint._cuteAt(address)

  @threadId.GET
  def _getThreadId(self) -> Optional[int]:
    """
    Reads Qt's data member 'Qt::HANDLE QBindingStatus::threadId'.
    """
    #  reads the data member Qt::HANDLE QBindingStatus::threadId
    return self.uglySide.call('ritual_get_14QBindingStatus8threadId')

  @groupUpdateData.GET
  def _getGroupUpdateData(self) -> Optional[int]:
    """
    Reads Qt's data member 'QPropertyDelayedNotifications *
    QBindingStatus::groupUpdateData'.
    """
    #  reads the data member QPropertyDelayedNotifications *
    #      QBindingStatus::groupUpdateData
    return self.uglySide.call('ritual_get_14QBindingStatus15groupUpdateData')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentlyEvaluatingBinding.SET
  def _setCurrentlyEvaluatingBinding(
      self,
      value: QtPrivate.BindingEvaluationState,
  ) -> None:
    """
    Writes Qt's data member 'QtPrivate::BindingEvaluationState *
    QBindingStatus::currentlyEvaluatingBinding'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.BindingEvaluationState, NoneType)):
      raise TypeException(
          'currentlyEvaluatingBinding', value, QtPrivate.BindingEvaluationState, NoneType)
    #  writes the data member QtPrivate::BindingEvaluationState *
    #      QBindingStatus::currentlyEvaluatingBinding
    self.uglySide.call(
        'ritual_set_14QBindingStatus26currentlyEvaluatingBinding',
        self._addressOf(value),
    )

  @currentCompatProperty.SET
  def _setCurrentCompatProperty(
      self,
      value: QtPrivate.CompatPropertySafePoint,
  ) -> None:
    """
    Writes Qt's data member 'QtPrivate::CompatPropertySafePoint *
    QBindingStatus::currentCompatProperty'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.CompatPropertySafePoint, NoneType)):
      raise TypeException(
          'currentCompatProperty', value, QtPrivate.CompatPropertySafePoint, NoneType)
    #  writes the data member QtPrivate::CompatPropertySafePoint *
    #      QBindingStatus::currentCompatProperty
    self.uglySide.call(
        'ritual_set_14QBindingStatus21currentCompatProperty',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBindingStatus:
    """
    Gives a new QBindingStatus made by Qt's copy constructor: a C++
    QBindingStatus of its own, which Python owns, holding what this one
    holds.
    """
    return QBindingStatus(self)

  def __deepcopy__(self, memo: dict) -> QBindingStatus:
    """As '__copy__': C++ copies a QBindingStatus whole."""
    return QBindingStatus(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QBindingStatus::QBindingStatus()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbindingstatus.html#QBindingStatus
    """
    #  QBindingStatus::QBindingStatus()
    self._noteCreation(QBindingStatus, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QBindingStatusC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBindingStatus) -> None:
    """
    Notes what was given, for Qt's 'QBindingStatus::QBindingStatus(const
    QBindingStatus &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbindingstatus.html#QBindingStatus

    Parameters
    ----------

    other : QBindingStatus
      Passed on as a value: Qt reads the C++ QBindingStatus, which stays
      Python's own.
    """
    #  QBindingStatus::QBindingStatus(const QBindingStatus &other)
    self._noteCreation(QBindingStatus, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QBindingStatusC1ERKS_', self._valueOf(other),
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
