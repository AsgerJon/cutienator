"""
QQuickStateAction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickstate_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickStateAction to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject, QVariant
  from ..QtQml import QQmlProperty
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlProperty = WAIT['QQmlProperty']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickStateAction(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickStateAction: a plain Python object standing in
  front of one C++ QQuickStateAction.

  C++ hands a QQuickStateAction around as a copy, so every C++
  QQuickStateAction behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickStateAction that has a ritual and that Python
  can call so far, 1 name in all: 'deleteFromBinding'. It can be made from
  Python, in 4 ways; see '__init__'. The data members of Qt's
  QQuickStateAction that Python can read are attributes, 12 in all:
  'restore', 'actionDone', 'reverseEvent', 'deletableToBinding', 'property',
  'fromValue', 'toValue', 'fromBinding', 'toBinding', 'event',
  'specifiedObject', 'specifiedProperty'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickStateAction::~QQuickStateAction()': the destructor: Python
    removes its C++ QQuickStateAction by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickStateAction is created at the first use, not by
    'QQuickStateAction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickStateAction back gives a copy the ritual made
    for Python, in a new cute QQuickStateAction.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStateAction'

  #  Qt's '~QQuickStateAction()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickStateAction behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QQuickStateActionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickStateAction, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  restore = Field()
  actionDone = Field()
  reverseEvent = Field()
  deletableToBinding = Field()
  property = Field()
  fromValue = Field()
  toValue = Field()
  fromBinding = Field()
  toBinding = Field()
  event = Field()
  specifiedObject = Field()
  specifiedProperty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @restore.GET
  def _getRestore(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStateAction::restore'.
    """
    #  reads the data member bool QQuickStateAction::restore
    return self.uglySide.call('ritual_get_17QQuickStateAction7restore')

  @actionDone.GET
  def _getActionDone(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStateAction::actionDone'.
    """
    #  reads the data member bool QQuickStateAction::actionDone
    return self.uglySide.call('ritual_get_17QQuickStateAction10actionDone')

  @reverseEvent.GET
  def _getReverseEvent(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStateAction::reverseEvent'.
    """
    #  reads the data member bool QQuickStateAction::reverseEvent
    return self.uglySide.call('ritual_get_17QQuickStateAction12reverseEvent')

  @deletableToBinding.GET
  def _getDeletableToBinding(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStateAction::deletableToBinding'.
    """
    #  reads the data member bool QQuickStateAction::deletableToBinding
    return self.uglySide.call(
        'ritual_get_17QQuickStateAction18deletableToBinding',
    )

  @property.GET
  def _getProperty(self) -> QQmlProperty:
    """
    Reads Qt's data member 'QQmlProperty QQuickStateAction::property' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickStateAction. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQmlProperty QQuickStateAction::property
    address = self.uglySide.call('ritual_get_17QQuickStateAction8property')
    from ..QtQml import QQmlProperty
    return QQmlProperty._cuteInside(address, self)

  @fromValue.GET
  def _getFromValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QQuickStateAction::fromValue' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickStateAction. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVariant QQuickStateAction::fromValue
    address = self.uglySide.call('ritual_get_17QQuickStateAction9fromValue')
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @toValue.GET
  def _getToValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QQuickStateAction::toValue' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickStateAction. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVariant QQuickStateAction::toValue
    address = self.uglySide.call('ritual_get_17QQuickStateAction7toValue')
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @fromBinding.GET
  def _getFromBinding(self) -> QQmlAnyBinding:
    """
    Reads Qt's data member 'QQmlAnyBinding QQuickStateAction::fromBinding' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickStateAction. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQmlAnyBinding QQuickStateAction::fromBinding
    address = self.uglySide.call(
        'ritual_get_17QQuickStateAction11fromBinding',
    )
    from ..QtQml import QQmlAnyBinding
    return QQmlAnyBinding._cuteInside(address, self)

  @toBinding.GET
  def _getToBinding(self) -> QQmlAnyBinding:
    """
    Reads Qt's data member 'QQmlAnyBinding QQuickStateAction::toBinding' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickStateAction. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQmlAnyBinding QQuickStateAction::toBinding
    address = self.uglySide.call('ritual_get_17QQuickStateAction9toBinding')
    from ..QtQml import QQmlAnyBinding
    return QQmlAnyBinding._cuteInside(address, self)

  @event.GET
  def _getEvent(self) -> Optional[QQuickStateActionEvent]:
    """
    Reads Qt's data member 'QQuickStateActionEvent *
    QQuickStateAction::event'.
    """
    #  reads the data member QQuickStateActionEvent *
    #      QQuickStateAction::event
    address = self.uglySide.call('ritual_get_17QQuickStateAction5event')
    from . import QQuickStateActionEvent
    return QQuickStateActionEvent._cuteAt(address)

  @specifiedObject.GET
  def _getSpecifiedObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QQuickStateAction::specifiedObject'.
    """
    #  reads the data member QObject * QQuickStateAction::specifiedObject
    address = self.uglySide.call(
        'ritual_get_17QQuickStateAction15specifiedObject',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @specifiedProperty.GET
  def _getSpecifiedProperty(self) -> str:
    """
    Reads Qt's data member 'QString QQuickStateAction::specifiedProperty'.
    """
    #  reads the data member QString QQuickStateAction::specifiedProperty
    return self.uglySide.call(
        'ritual_get_17QQuickStateAction17specifiedProperty',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @restore.SET
  def _setRestore(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStateAction::restore'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('restore', value, bool)
    #  writes the data member bool QQuickStateAction::restore
    self.uglySide.call('ritual_set_17QQuickStateAction7restore', value)

  @actionDone.SET
  def _setActionDone(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStateAction::actionDone'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('actionDone', value, bool)
    #  writes the data member bool QQuickStateAction::actionDone
    self.uglySide.call('ritual_set_17QQuickStateAction10actionDone', value)

  @reverseEvent.SET
  def _setReverseEvent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStateAction::reverseEvent'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('reverseEvent', value, bool)
    #  writes the data member bool QQuickStateAction::reverseEvent
    self.uglySide.call('ritual_set_17QQuickStateAction12reverseEvent', value)

  @deletableToBinding.SET
  def _setDeletableToBinding(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStateAction::deletableToBinding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('deletableToBinding', value, bool)
    #  writes the data member bool QQuickStateAction::deletableToBinding
    self.uglySide.call(
        'ritual_set_17QQuickStateAction18deletableToBinding', value,
    )

  @property.SET
  def _setProperty(self, value: QQmlProperty) -> None:
    """
    Writes Qt's data member 'QQmlProperty QQuickStateAction::property'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlProperty
    if not isinstance(value, QQmlProperty):
      raise TypeException('property', value, QQmlProperty)
    #  writes the data member QQmlProperty QQuickStateAction::property
    self.uglySide.call(
        'ritual_set_17QQuickStateAction8property', self._valueOf(value),
    )

  @fromValue.SET
  def _setFromValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QQuickStateAction::fromValue'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('fromValue', value, QVariant)
    #  writes the data member QVariant QQuickStateAction::fromValue
    self.uglySide.call(
        'ritual_set_17QQuickStateAction9fromValue', self._valueOf(value),
    )

  @toValue.SET
  def _setToValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QQuickStateAction::toValue'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('toValue', value, QVariant)
    #  writes the data member QVariant QQuickStateAction::toValue
    self.uglySide.call(
        'ritual_set_17QQuickStateAction7toValue', self._valueOf(value),
    )

  @fromBinding.SET
  def _setFromBinding(self, value: QQmlAnyBinding) -> None:
    """
    Writes Qt's data member 'QQmlAnyBinding QQuickStateAction::fromBinding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlAnyBinding
    if not isinstance(value, QQmlAnyBinding):
      raise TypeException('fromBinding', value, QQmlAnyBinding)
    #  writes the data member QQmlAnyBinding QQuickStateAction::fromBinding
    self.uglySide.call(
        'ritual_set_17QQuickStateAction11fromBinding', self._valueOf(value),
    )

  @toBinding.SET
  def _setToBinding(self, value: QQmlAnyBinding) -> None:
    """
    Writes Qt's data member 'QQmlAnyBinding QQuickStateAction::toBinding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlAnyBinding
    if not isinstance(value, QQmlAnyBinding):
      raise TypeException('toBinding', value, QQmlAnyBinding)
    #  writes the data member QQmlAnyBinding QQuickStateAction::toBinding
    self.uglySide.call(
        'ritual_set_17QQuickStateAction9toBinding', self._valueOf(value),
    )

  @event.SET
  def _setEvent(self, value: QQuickStateActionEvent) -> None:
    """
    Writes Qt's data member 'QQuickStateActionEvent *
    QQuickStateAction::event'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QQuickStateActionEvent
    if not isinstance(value, (QQuickStateActionEvent, NoneType)):
      raise TypeException('event', value, QQuickStateActionEvent, NoneType)
    #  writes the data member QQuickStateActionEvent *
    #      QQuickStateAction::event
    self.uglySide.call(
        'ritual_set_17QQuickStateAction5event',
        self._addressOf(value, 'QQuickStateActionEvent'),
    )

  @specifiedObject.SET
  def _setSpecifiedObject(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QQuickStateAction::specifiedObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('specifiedObject', value, QObject, NoneType)
    #  writes the data member QObject * QQuickStateAction::specifiedObject
    self.uglySide.call(
        'ritual_set_17QQuickStateAction15specifiedObject',
        self._addressOf(value, 'QObject'),
    )

  @specifiedProperty.SET
  def _setSpecifiedProperty(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickStateAction::specifiedProperty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('specifiedProperty', value, str)
    #  writes the data member QString QQuickStateAction::specifiedProperty
    self.uglySide.call(
        'ritual_set_17QQuickStateAction17specifiedProperty', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickStateAction:
    """
    Gives a new QQuickStateAction made by Qt's copy constructor: a C++
    QQuickStateAction of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickStateAction(self)

  def __deepcopy__(self, memo: dict) -> QQuickStateAction:
    """As '__copy__': C++ copies a QQuickStateAction whole."""
    return QQuickStateAction(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickStateAction::QQuickStateAction()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstateaction.html#QQuickStateAction
    """
    #  QQuickStateAction::QQuickStateAction()
    self._noteCreation(QQuickStateAction, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickStateActionC1Ev',
    ))

  @overload(QObject, str, QVariant)
  @overload(NoneType, str, QVariant)
  def __init__(
      self,
      target: Optional[QObject],
      propertyName: str,
      value: QVariant,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStateAction::QQuickStateAction(QObject *a0, const QString &a1,
    const QVariant &a2)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstateaction.html#QQuickStateAction

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyName : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  QQuickStateAction::QQuickStateAction(QObject *a0, const QString &a1,
    #      const QVariant &a2)
    self._noteCreation(QQuickStateAction, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickStateActionC1EP7QObjectRK7QStringRK8QVariant',
        self._addressOf(target, 'QObject'), propertyName,
        self._valueOf(value),
    ))

  @overload(QObject, QQmlProperty, str, QVariant)
  @overload(NoneType, QQmlProperty, str, QVariant)
  def __init__(
      self,
      target: Optional[QObject],
      property: QQmlProperty,
      propertyName: str,
      value: QVariant,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStateAction::QQuickStateAction(QObject *a0, const QQmlProperty
    &property, const QString &a2, const QVariant &a3)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstateaction.html#QQuickStateAction

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    property : QQmlProperty
      Passed on as a value: Qt reads the C++ QQmlProperty, which stays
      Python's own.

    propertyName : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  QQuickStateAction::QQuickStateAction(QObject *a0, const QQmlProperty
    #      &property, const QString &a2, const QVariant &a3)
    self._noteCreation(QQuickStateAction, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickStateActionC1EP7QObjectRK12QQmlPropertyRK7QString'
        'RK8QVariant',
        self._addressOf(target, 'QObject'), self._valueOf(property),
        propertyName, self._valueOf(value),
    ))

  @overload(THIS)
  def __init__(self, other: QQuickStateAction) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStateAction::QQuickStateAction(const QQuickStateAction &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstateaction.html#QQuickStateAction

    Parameters
    ----------

    other : QQuickStateAction
      Passed on as a value: Qt reads the C++ QQuickStateAction, which stays
      Python's own.
    """
    #  QQuickStateAction::QQuickStateAction(const QQuickStateAction &other)
    self._noteCreation(QQuickStateAction, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickStateActionC1ERKS_',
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

  def deleteFromBinding(self) -> None:
    """
    Calls Qt's 'void QQuickStateAction::deleteFromBinding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstateaction.html#deleteFromBinding
    """
    #  void QQuickStateAction::deleteFromBinding()
    self.uglySide.call('ritual_ZN17QQuickStateAction17deleteFromBindingEv')


#  Qt's 'QList<QQuickStateAction>': the list of QQuickStateAction, which
#  'QList[QQuickStateAction]' gives. It is made here, so that there is one as
#  soon as there can be a QQuickStateAction. Qt has a name of its own for it.
QQuickStateActions = QList.createSpecialization(
    QQuickStateAction, 'value',
    name='QQuickStateActions',
    make='ritual_list_make_QQuickStateAction',
    add='ritual_list_add_QQuickStateAction',
    size='ritual_list_size_QQuickStateAction',
    at='ritual_list_at_QQuickStateAction',
    drop='ritual_list_drop_QQuickStateAction',
)
