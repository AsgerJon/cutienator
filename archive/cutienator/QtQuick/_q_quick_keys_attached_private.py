"""
QQuickKeysAttachedPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitem_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickKeysAttachedPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickKeysAttachedPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickKeysAttachedPrivate: a plain Python object
  standing in front of one C++ QQuickKeysAttachedPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQuickKeysAttachedPrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's QQuickKeysAttachedPrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickKeysAttachedPrivate that Python can read are attributes, 7 in all:
  'inPress', 'inRelease', 'inIM', 'enabled', 'imeItem', 'targets', 'item';
  see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQuickKeysAttachedPrivate is created at the first use, not by
    'QQuickKeysAttachedPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickKeysAttachedPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickKeysAttachedPrivate'

  #  A C++ QQuickKeysAttachedPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickKeysAttachedPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickKeysAttachedPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  inPress = Field()
  inRelease = Field()
  inIM = Field()
  enabled = Field()
  imeItem = Field()
  targets = Field()
  item = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inPress.GET
  def _getInPress(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickKeysAttachedPrivate::inPress'.
    """
    #  reads the data member bool QQuickKeysAttachedPrivate::inPress
    return self.uglySide.call(
        'ritual_get_25QQuickKeysAttachedPrivate7inPress',
    )

  @inRelease.GET
  def _getInRelease(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickKeysAttachedPrivate::inRelease'.
    """
    #  reads the data member bool QQuickKeysAttachedPrivate::inRelease
    return self.uglySide.call(
        'ritual_get_25QQuickKeysAttachedPrivate9inRelease',
    )

  @inIM.GET
  def _getInIM(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickKeysAttachedPrivate::inIM'.
    """
    #  reads the data member bool QQuickKeysAttachedPrivate::inIM
    return self.uglySide.call('ritual_get_25QQuickKeysAttachedPrivate4inIM')

  @enabled.GET
  def _getEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickKeysAttachedPrivate::enabled'.
    """
    #  reads the data member bool QQuickKeysAttachedPrivate::enabled
    return self.uglySide.call(
        'ritual_get_25QQuickKeysAttachedPrivate7enabled',
    )

  @imeItem.GET
  def _getImeItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickKeysAttachedPrivate::imeItem'.
    """
    #  reads the data member QQuickItem * QQuickKeysAttachedPrivate::imeItem
    address = self.uglySide.call(
        'ritual_get_25QQuickKeysAttachedPrivate7imeItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @targets.GET
  def _getTargets(self) -> QList[QQuickItem]:
    """
    Reads Qt's data member 'QList<QQuickItem *>
    QQuickKeysAttachedPrivate::targets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickKeysAttachedPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickItem *>
    #      QQuickKeysAttachedPrivate::targets
    address = self.uglySide.call(
        'ritual_get_25QQuickKeysAttachedPrivate7targets',
    )
    from . import QQuickItem
    return QList[QQuickItem]._cuteInside(address, self)

  @item.GET
  def _getItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickKeysAttachedPrivate::item'.
    """
    #  reads the data member QQuickItem * QQuickKeysAttachedPrivate::item
    address = self.uglySide.call(
        'ritual_get_25QQuickKeysAttachedPrivate4item',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inPress.SET
  def _setInPress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickKeysAttachedPrivate::inPress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inPress', value, bool)
    #  writes the data member bool QQuickKeysAttachedPrivate::inPress
    self.uglySide.call(
        'ritual_set_25QQuickKeysAttachedPrivate7inPress', value,
    )

  @inRelease.SET
  def _setInRelease(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickKeysAttachedPrivate::inRelease'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inRelease', value, bool)
    #  writes the data member bool QQuickKeysAttachedPrivate::inRelease
    self.uglySide.call(
        'ritual_set_25QQuickKeysAttachedPrivate9inRelease', value,
    )

  @inIM.SET
  def _setInIM(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickKeysAttachedPrivate::inIM'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inIM', value, bool)
    #  writes the data member bool QQuickKeysAttachedPrivate::inIM
    self.uglySide.call('ritual_set_25QQuickKeysAttachedPrivate4inIM', value)

  @enabled.SET
  def _setEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickKeysAttachedPrivate::enabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enabled', value, bool)
    #  writes the data member bool QQuickKeysAttachedPrivate::enabled
    self.uglySide.call(
        'ritual_set_25QQuickKeysAttachedPrivate7enabled', value,
    )

  @imeItem.SET
  def _setImeItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickKeysAttachedPrivate::imeItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('imeItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickKeysAttachedPrivate::imeItem
    self.uglySide.call(
        'ritual_set_25QQuickKeysAttachedPrivate7imeItem',
        self._addressOf(value),
    )

  @targets.SET
  def _setTargets(self, value: QList[QQuickItem]) -> None:
    """
    Writes Qt's data member 'QList<QQuickItem *>
    QQuickKeysAttachedPrivate::targets'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickItem
    if isinstance(value, (list, tuple)):
      value = QList[QQuickItem](value)
    if not isinstance(value, QList[QQuickItem]):
      raise TypeException('targets', value, QList[QQuickItem])
    #  writes the data member QList<QQuickItem *>
    #      QQuickKeysAttachedPrivate::targets
    self.uglySide.call(
        'ritual_set_25QQuickKeysAttachedPrivate7targets',
        self._valueOf(value),
    )

  @item.SET
  def _setItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickKeysAttachedPrivate::item'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('item', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickKeysAttachedPrivate::item
    self.uglySide.call(
        'ritual_set_25QQuickKeysAttachedPrivate4item',
        self._addressOf(value),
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
    'QQuickKeysAttachedPrivate::QQuickKeysAttachedPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickkeysattachedprivate.html
    """
    #  QQuickKeysAttachedPrivate::QQuickKeysAttachedPrivate()
    self._noteCreation(QQuickKeysAttachedPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QQuickKeysAttachedPrivateC1Ev',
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
