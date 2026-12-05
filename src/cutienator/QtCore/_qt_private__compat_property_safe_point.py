"""
QtPrivate::CompatPropertySafePoint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QtPrivate::CompatPropertySafePoint to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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

  from . import QBindingStatus, QUntypedPropertyData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBindingStatus = WAIT['QBindingStatus']
  QUntypedPropertyData = WAIT['QUntypedPropertyData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CompatPropertySafePoint(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::CompatPropertySafePoint: a plain Python
  object standing in front of one C++ QtPrivate::CompatPropertySafePoint.

  C++ hands a QtPrivate::CompatPropertySafePoint around as a copy, so every
  C++ QtPrivate::CompatPropertySafePoint behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QtPrivate::CompatPropertySafePoint yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtPrivate::CompatPropertySafePoint that Python can read are attributes, 5
  in all: 'property', 'previousState', 'currentState',
  'currentlyEvaluatingBindingList', 'bindingState'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::CompatPropertySafePoint::~CompatPropertySafePoint()':
    the destructor: Python removes its C++ QtPrivate::CompatPropertySafePoint
    by it, and has no other use for it.
  - Qt's 'writes the data member CompatPropertySafePoint **
    QtPrivate::CompatPropertySafePoint::currentState': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QtPrivate::BindingEvaluationState **
    QtPrivate::CompatPropertySafePoint::currentlyEvaluatingBindingList': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtPrivate::CompatPropertySafePoint is created at the first use,
    not by 'QtPrivate::CompatPropertySafePoint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::CompatPropertySafePoint back gives a copy
    the ritual made for Python, in a new cute
    QtPrivate::CompatPropertySafePoint.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::CompatPropertySafePoint'

  #  Qt's '~QtPrivate::CompatPropertySafePoint()'. Naming it makes this a
  #  value class: Python owns every C++ QtPrivate::CompatPropertySafePoint
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate23CompatPropertySafePointD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::CompatPropertySafePoint, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  property = Field()
  previousState = Field()
  currentState = Field()
  currentlyEvaluatingBindingList = Field()
  bindingState = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @property.GET
  def _getProperty(self) -> Optional[QUntypedPropertyData]:
    """
    Reads Qt's data member 'QUntypedPropertyData *
    QtPrivate::CompatPropertySafePoint::property'.
    """
    #  reads the data member QUntypedPropertyData *
    #      QtPrivate::CompatPropertySafePoint::property
    address = self.uglySide.call(
        'ritual_get_9QtPrivate23CompatPropertySafePoint8property',
    )
    from . import QUntypedPropertyData
    return QUntypedPropertyData._cuteAt(address)

  @previousState.GET
  def _getPreviousState(self) -> Optional[CompatPropertySafePoint]:
    """
    Reads Qt's data member 'QtPrivate::CompatPropertySafePoint *
    QtPrivate::CompatPropertySafePoint::previousState'.
    """
    #  reads the data member CompatPropertySafePoint *
    #      QtPrivate::CompatPropertySafePoint::previousState
    address = self.uglySide.call(
        'ritual_get_9QtPrivate23CompatPropertySafePoint13previousState',
    )
    return CompatPropertySafePoint._cuteAt(address)

  @currentState.GET
  def _getCurrentState(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::CompatPropertySafePoint **
    QtPrivate::CompatPropertySafePoint::currentState'.
    """
    #  reads the data member CompatPropertySafePoint **
    #      QtPrivate::CompatPropertySafePoint::currentState
    return self.uglySide.call(
        'ritual_get_9QtPrivate23CompatPropertySafePoint12currentState',
    )

  @currentlyEvaluatingBindingList.GET
  def _getCurrentlyEvaluatingBindingList(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPrivate::BindingEvaluationState **
    QtPrivate::CompatPropertySafePoint::currentlyEvaluatingBindingList'.
    """
    #  reads the data member QtPrivate::BindingEvaluationState **
    #      QtPrivate::CompatPropertySafePoint::currentlyEvaluatingBindingList
    return self.uglySide.call(
        'ritual_get_9QtPrivate23CompatPropertySafePoint30currentlyEvaluatin'
        'gBindingList',
    )

  @bindingState.GET
  def _getBindingState(self) -> Optional[QtPrivate.BindingEvaluationState]:
    """
    Reads Qt's data member 'QtPrivate::BindingEvaluationState *
    QtPrivate::CompatPropertySafePoint::bindingState'.
    """
    #  reads the data member QtPrivate::BindingEvaluationState *
    #      QtPrivate::CompatPropertySafePoint::bindingState
    address = self.uglySide.call(
        'ritual_get_9QtPrivate23CompatPropertySafePoint12bindingState',
    )
    return QtPrivate.BindingEvaluationState._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @property.SET
  def _setProperty(self, value: QUntypedPropertyData) -> None:
    """
    Writes Qt's data member 'QUntypedPropertyData *
    QtPrivate::CompatPropertySafePoint::property'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QUntypedPropertyData
    if not isinstance(value, (QUntypedPropertyData, NoneType)):
      raise TypeException('property', value, QUntypedPropertyData, NoneType)
    #  writes the data member QUntypedPropertyData *
    #      QtPrivate::CompatPropertySafePoint::property
    self.uglySide.call(
        'ritual_set_9QtPrivate23CompatPropertySafePoint8property',
        self._addressOf(value),
    )

  @previousState.SET
  def _setPreviousState(self, value: CompatPropertySafePoint) -> None:
    """
    Writes Qt's data member 'QtPrivate::CompatPropertySafePoint *
    QtPrivate::CompatPropertySafePoint::previousState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (CompatPropertySafePoint, NoneType)):
      raise TypeException(
          'previousState', value, CompatPropertySafePoint, NoneType)
    #  writes the data member CompatPropertySafePoint *
    #      QtPrivate::CompatPropertySafePoint::previousState
    self.uglySide.call(
        'ritual_set_9QtPrivate23CompatPropertySafePoint13previousState',
        self._addressOf(value),
    )

  @bindingState.SET
  def _setBindingState(
      self,
      value: QtPrivate.BindingEvaluationState,
  ) -> None:
    """
    Writes Qt's data member 'QtPrivate::BindingEvaluationState *
    QtPrivate::CompatPropertySafePoint::bindingState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.BindingEvaluationState, NoneType)):
      raise TypeException(
          'bindingState', value, QtPrivate.BindingEvaluationState, NoneType)
    #  writes the data member QtPrivate::BindingEvaluationState *
    #      QtPrivate::CompatPropertySafePoint::bindingState
    self.uglySide.call(
        'ritual_set_9QtPrivate23CompatPropertySafePoint12bindingState',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CompatPropertySafePoint:
    """
    Gives a new QtPrivate::CompatPropertySafePoint made by Qt's copy
    constructor: a C++ QtPrivate::CompatPropertySafePoint of its own, which
    Python owns, holding what this one holds.
    """
    return CompatPropertySafePoint(self)

  def __deepcopy__(self, memo: dict) -> CompatPropertySafePoint:
    """As '__copy__': C++ copies a QtPrivate::CompatPropertySafePoint whole."""
    return CompatPropertySafePoint(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QBindingStatus, QUntypedPropertyData)
  @overload(QBindingStatus, NoneType)
  @overload(NoneType, QUntypedPropertyData)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      status: Optional[QBindingStatus],
      property: Optional[QUntypedPropertyData],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::CompatPropertySafePoint::CompatPropertySafePoint(
    QBindingStatus *status, QUntypedPropertyData *property)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-compatpropertysafepoint.html

    Parameters
    ----------

    status : Optional[QBindingStatus]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    property : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QtPrivate::CompatPropertySafePoint::CompatPropertySafePoint(
    #      QBindingStatus *status, QUntypedPropertyData *property)
    self._noteCreation(CompatPropertySafePoint, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QtPrivate23CompatPropertySafePointC1EP14QBindingStatusP2'
        '0QUntypedPropertyData',
        self._addressOf(status), self._addressOf(property),
    ))

  @overload(THIS)
  def __init__(self, other: CompatPropertySafePoint) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::CompatPropertySafePoint::CompatPropertySafePoint(const
    QtPrivate::CompatPropertySafePoint &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-compatpropertysafepoint.html

    Parameters
    ----------

    other : CompatPropertySafePoint
      Passed on as a value: Qt reads the C++
      QtPrivate::CompatPropertySafePoint, which stays Python's own.
    """
    #  QtPrivate::CompatPropertySafePoint::CompatPropertySafePoint(const
    #      QtPrivate::CompatPropertySafePoint &other)
    self._noteCreation(CompatPropertySafePoint, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate23CompatPropertySafePointC1ERKS0_',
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
