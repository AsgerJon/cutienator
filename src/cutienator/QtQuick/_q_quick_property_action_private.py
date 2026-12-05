"""
QQuickPropertyActionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimation_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickPropertyActionPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QQuickAbstractAnimationPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickPropertyAction

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPropertyActionPrivate(QQuickAbstractAnimationPrivate):
  """
  The cute side of Qt's QQuickPropertyActionPrivate: a plain Python object
  standing in front of one C++ QQuickPropertyActionPrivate.

  It is built on the cute 'QQuickAbstractAnimationPrivate', as Qt's
  QQuickPropertyActionPrivate is built on Qt's
  QQuickAbstractAnimationPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPropertyActionPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickPropertyActionPrivate that Python can read are attributes, 5 in all:
  'target', 'propertyName', 'properties', 'targets', 'exclude'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickPropertyAction *QQuickPropertyActionPrivate::q_func()
    const': takes in Python what 'QQuickPropertyAction
    *QQuickPropertyActionPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickPropertyActionPrivate is created at the first use, not by
    'QQuickPropertyActionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPropertyActionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPropertyActionPrivate'

  #  A C++ QQuickPropertyActionPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPropertyActionPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPropertyActionPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  target = Field()
  propertyName = Field()
  properties = Field()
  targets = Field()
  exclude = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.GET
  def _getTarget(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QQuickPropertyActionPrivate::target'.
    """
    #  reads the data member QObject * QQuickPropertyActionPrivate::target
    address = self.uglySide.call(
        'ritual_get_27QQuickPropertyActionPrivate6target',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @propertyName.GET
  def _getPropertyName(self) -> str:
    """
    Reads Qt's data member 'QString
    QQuickPropertyActionPrivate::propertyName'.
    """
    #  reads the data member QString
    #      QQuickPropertyActionPrivate::propertyName
    return self.uglySide.call(
        'ritual_get_27QQuickPropertyActionPrivate12propertyName',
    )

  @properties.GET
  def _getProperties(self) -> str:
    """
    Reads Qt's data member 'QString QQuickPropertyActionPrivate::properties'.
    """
    #  reads the data member QString QQuickPropertyActionPrivate::properties
    return self.uglySide.call(
        'ritual_get_27QQuickPropertyActionPrivate10properties',
    )

  @targets.GET
  def _getTargets(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QQuickPropertyActionPrivate::targets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickPropertyActionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QObject *>
    #      QQuickPropertyActionPrivate::targets
    address = self.uglySide.call(
        'ritual_get_27QQuickPropertyActionPrivate7targets',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  @exclude.GET
  def _getExclude(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QQuickPropertyActionPrivate::exclude' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickPropertyActionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QObject *>
    #      QQuickPropertyActionPrivate::exclude
    address = self.uglySide.call(
        'ritual_get_27QQuickPropertyActionPrivate7exclude',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.SET
  def _setTarget(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QQuickPropertyActionPrivate::target'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('target', value, QObject, NoneType)
    #  writes the data member QObject * QQuickPropertyActionPrivate::target
    self.uglySide.call(
        'ritual_set_27QQuickPropertyActionPrivate6target',
        self._addressOf(value, 'QObject'),
    )

  @propertyName.SET
  def _setPropertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickPropertyActionPrivate::propertyName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('propertyName', value, str)
    #  writes the data member QString
    #      QQuickPropertyActionPrivate::propertyName
    self.uglySide.call(
        'ritual_set_27QQuickPropertyActionPrivate12propertyName', value,
    )

  @properties.SET
  def _setProperties(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickPropertyActionPrivate::properties'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('properties', value, str)
    #  writes the data member QString QQuickPropertyActionPrivate::properties
    self.uglySide.call(
        'ritual_set_27QQuickPropertyActionPrivate10properties', value,
    )

  @targets.SET
  def _setTargets(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QQuickPropertyActionPrivate::targets'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('targets', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QQuickPropertyActionPrivate::targets
    self.uglySide.call(
        'ritual_set_27QQuickPropertyActionPrivate7targets',
        self._valueOf(value),
    )

  @exclude.SET
  def _setExclude(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QQuickPropertyActionPrivate::exclude'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('exclude', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QQuickPropertyActionPrivate::exclude
    self.uglySide.call(
        'ritual_set_27QQuickPropertyActionPrivate7exclude',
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
    'QQuickPropertyActionPrivate::QQuickPropertyActionPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpropertyactionprivate.html
    """
    #  QQuickPropertyActionPrivate::QQuickPropertyActionPrivate()
    self._noteCreation(QQuickPropertyActionPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN27QQuickPropertyActionPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickPropertyAction]:
    """
    Calls Qt's 'QQuickPropertyAction *QQuickPropertyActionPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpropertyactionprivate.html#q_func

    Returns
    -------

    Optional[QQuickPropertyAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPropertyAction *QQuickPropertyActionPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QQuickPropertyActionPrivate6q_funcEv',
    )
    from . import QQuickPropertyAction
    return QQuickPropertyAction._cuteAt(address)
