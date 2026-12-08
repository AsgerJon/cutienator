"""
QQuickRevertAction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickstate_p_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickRevertAction to be private: it declares the class in a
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

  from ..QtQml import QQmlProperty
  from . import QQuickStateActionEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlProperty = WAIT['QQmlProperty']
  QQuickStateActionEvent = WAIT['QQuickStateActionEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickRevertAction(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickRevertAction: a plain Python object standing in
  front of one C++ QQuickRevertAction.

  C++ hands a QQuickRevertAction around as a copy, so every C++
  QQuickRevertAction behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuickRevertAction yet. It can be made from Python, in
  4 ways; see '__init__'. The data members of Qt's QQuickRevertAction that
  Python can read are attributes, 2 in all: 'property', 'event'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickRevertAction::~QQuickRevertAction()': the destructor: Python
    removes its C++ QQuickRevertAction by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickRevertAction is created at the first use, not by
    'QQuickRevertAction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickRevertAction back gives a copy the ritual made
    for Python, in a new cute QQuickRevertAction.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickRevertAction'

  #  What C++ makes a QQuickRevertAction of, unasked, where a
  #  QQuickRevertAction is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickRevertAction is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlProperty', 'QQuickStateActionEvent',)

  #  Qt's '~QQuickRevertAction()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickRevertAction behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQuickRevertActionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickRevertAction, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  property = Field()
  event = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @property.GET
  def _getProperty(self) -> QQmlProperty:
    """
    Reads Qt's data member 'QQmlProperty QQuickRevertAction::property' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickRevertAction. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQmlProperty QQuickRevertAction::property
    address = self.uglySide.call('ritual_get_18QQuickRevertAction8property')
    from ..QtQml import QQmlProperty
    return QQmlProperty._cuteInside(address, self)

  @event.GET
  def _getEvent(self) -> Optional[QQuickStateActionEvent]:
    """
    Reads Qt's data member 'QQuickStateActionEvent *
    QQuickRevertAction::event'.
    """
    #  reads the data member QQuickStateActionEvent *
    #      QQuickRevertAction::event
    address = self.uglySide.call('ritual_get_18QQuickRevertAction5event')
    from . import QQuickStateActionEvent
    return QQuickStateActionEvent._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @property.SET
  def _setProperty(self, value: QQmlProperty) -> None:
    """
    Writes Qt's data member 'QQmlProperty QQuickRevertAction::property'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlProperty
    if not isinstance(value, QQmlProperty):
      raise TypeException('property', value, QQmlProperty)
    #  writes the data member QQmlProperty QQuickRevertAction::property
    self.uglySide.call(
        'ritual_set_18QQuickRevertAction8property', self._valueOf(value),
    )

  @event.SET
  def _setEvent(self, value: QQuickStateActionEvent) -> None:
    """
    Writes Qt's data member 'QQuickStateActionEvent *
    QQuickRevertAction::event'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QQuickStateActionEvent
    if not isinstance(value, (QQuickStateActionEvent, NoneType)):
      raise TypeException('event', value, QQuickStateActionEvent, NoneType)
    #  writes the data member QQuickStateActionEvent *
    #      QQuickRevertAction::event
    self.uglySide.call(
        'ritual_set_18QQuickRevertAction5event',
        self._addressOf(value, 'QQuickStateActionEvent'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickRevertAction:
    """
    Gives a new QQuickRevertAction made by Qt's copy constructor: a C++
    QQuickRevertAction of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickRevertAction(self)

  def __deepcopy__(self, memo: dict) -> QQuickRevertAction:
    """As '__copy__': C++ copies a QQuickRevertAction whole."""
    return QQuickRevertAction(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickRevertAction::QQuickRevertAction()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrevertaction.html#QQuickRevertAction
    """
    #  QQuickRevertAction::QQuickRevertAction()
    self._noteCreation(QQuickRevertAction, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickRevertActionC1Ev',
    ))

  @overload(QQmlProperty)
  def __init__(self, prop: QQmlProperty) -> None:
    """
    Notes what was given, for Qt's
    'QQuickRevertAction::QQuickRevertAction(const QQmlProperty &prop)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrevertaction.html#QQuickRevertAction

    Parameters
    ----------

    prop : QQmlProperty
      Passed on as a value: Qt reads the C++ QQmlProperty, which stays
      Python's own.
    """
    #  QQuickRevertAction::QQuickRevertAction(const QQmlProperty &prop)
    self._noteCreation(QQuickRevertAction, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickRevertActionC1ERK12QQmlProperty',
        self._valueOf(prop),
    ))

  @overload(QQuickStateActionEvent)
  @overload(NoneType)
  def __init__(self, e: Optional[QQuickStateActionEvent]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickRevertAction::QQuickRevertAction(QQuickStateActionEvent *e)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrevertaction.html#QQuickRevertAction

    Parameters
    ----------

    e : Optional[QQuickStateActionEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickRevertAction::QQuickRevertAction(QQuickStateActionEvent *e)
    self._noteCreation(QQuickRevertAction, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickRevertActionC1EP22QQuickStateActionEvent',
        self._addressOf(e, 'QQuickStateActionEvent'),
    ))

  @overload(THIS)
  def __init__(self, other: QQuickRevertAction) -> None:
    """
    Notes what was given, for Qt's
    'QQuickRevertAction::QQuickRevertAction(const QQuickRevertAction
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrevertaction.html#QQuickRevertAction

    Parameters
    ----------

    other : QQuickRevertAction
      Passed on as a value: Qt reads the C++ QQuickRevertAction, which stays
      Python's own.
    """
    #  QQuickRevertAction::QQuickRevertAction(const QQuickRevertAction
    #      &other)
    self._noteCreation(QQuickRevertAction, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickRevertActionC1ERKS_',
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


#  Qt's 'QList<QQuickRevertAction>': the list of QQuickRevertAction, which
#  'QList[QQuickRevertAction]' gives. It is made here, so that there is one
#  as soon as there can be a QQuickRevertAction.
QList.createSpecialization(
    QQuickRevertAction, 'value',
    make='ritual_list_make_QQuickRevertAction',
    add='ritual_list_add_QQuickRevertAction',
    size='ritual_list_size_QQuickRevertAction',
    at='ritual_list_at_QQuickRevertAction',
    drop='ritual_list_drop_QQuickRevertAction',
)
