"""
QQuickKeyNavigationAttachedPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitem_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickKeyNavigationAttachedPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QQuickKeyNavigationAttachedPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickKeyNavigationAttachedPrivate: a plain Python
  object standing in front of one C++ QQuickKeyNavigationAttachedPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QQuickKeyNavigationAttachedPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QQuickKeyNavigationAttachedPrivate yet. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickKeyNavigationAttachedPrivate that Python can read are attributes, 12
  in all: 'left', 'right', 'up', 'down', 'tab', 'backtab', 'leftSet',
  'rightSet', 'upSet', 'downSet', 'tabSet', 'backtabSet'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickKeyNavigationAttachedPrivate::left': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickKeyNavigationAttachedPrivate::right': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickKeyNavigationAttachedPrivate::up': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickKeyNavigationAttachedPrivate::down': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickKeyNavigationAttachedPrivate::tab': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickKeyNavigationAttachedPrivate::backtab': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickKeyNavigationAttachedPrivate is created at the first use,
    not by 'QQuickKeyNavigationAttachedPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickKeyNavigationAttachedPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickKeyNavigationAttachedPrivate'

  #  A C++ QQuickKeyNavigationAttachedPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickKeyNavigationAttachedPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickKeyNavigationAttachedPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  left = Field()
  right = Field()
  up = Field()
  down = Field()
  tab = Field()
  backtab = Field()
  leftSet = Field()
  rightSet = Field()
  upSet = Field()
  downSet = Field()
  tabSet = Field()
  backtabSet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @left.GET
  def _getLeft(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickKeyNavigationAttachedPrivate::left'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickKeyNavigationAttachedPrivate::left
    address = self.uglySide.call(
        'ritual_get_34QQuickKeyNavigationAttachedPrivate4left',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @right.GET
  def _getRight(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickKeyNavigationAttachedPrivate::right'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickKeyNavigationAttachedPrivate::right
    address = self.uglySide.call(
        'ritual_get_34QQuickKeyNavigationAttachedPrivate5right',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @up.GET
  def _getUp(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickKeyNavigationAttachedPrivate::up'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickKeyNavigationAttachedPrivate::up
    address = self.uglySide.call(
        'ritual_get_34QQuickKeyNavigationAttachedPrivate2up',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @down.GET
  def _getDown(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickKeyNavigationAttachedPrivate::down'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickKeyNavigationAttachedPrivate::down
    address = self.uglySide.call(
        'ritual_get_34QQuickKeyNavigationAttachedPrivate4down',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @tab.GET
  def _getTab(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickKeyNavigationAttachedPrivate::tab'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickKeyNavigationAttachedPrivate::tab
    address = self.uglySide.call(
        'ritual_get_34QQuickKeyNavigationAttachedPrivate3tab',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @backtab.GET
  def _getBacktab(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickKeyNavigationAttachedPrivate::backtab'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickKeyNavigationAttachedPrivate::backtab
    address = self.uglySide.call(
        'ritual_get_34QQuickKeyNavigationAttachedPrivate7backtab',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @leftSet.GET
  def _getLeftSet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickKeyNavigationAttachedPrivate::leftSet'.
    """
    #  reads the data member bool QQuickKeyNavigationAttachedPrivate::leftSet
    return self.uglySide.call(
        'ritual_get_34QQuickKeyNavigationAttachedPrivate7leftSet',
    )

  @rightSet.GET
  def _getRightSet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickKeyNavigationAttachedPrivate::rightSet'.
    """
    #  reads the data member bool
    #      QQuickKeyNavigationAttachedPrivate::rightSet
    return self.uglySide.call(
        'ritual_get_34QQuickKeyNavigationAttachedPrivate8rightSet',
    )

  @upSet.GET
  def _getUpSet(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickKeyNavigationAttachedPrivate::upSet'.
    """
    #  reads the data member bool QQuickKeyNavigationAttachedPrivate::upSet
    return self.uglySide.call(
        'ritual_get_34QQuickKeyNavigationAttachedPrivate5upSet',
    )

  @downSet.GET
  def _getDownSet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickKeyNavigationAttachedPrivate::downSet'.
    """
    #  reads the data member bool QQuickKeyNavigationAttachedPrivate::downSet
    return self.uglySide.call(
        'ritual_get_34QQuickKeyNavigationAttachedPrivate7downSet',
    )

  @tabSet.GET
  def _getTabSet(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickKeyNavigationAttachedPrivate::tabSet'.
    """
    #  reads the data member bool QQuickKeyNavigationAttachedPrivate::tabSet
    return self.uglySide.call(
        'ritual_get_34QQuickKeyNavigationAttachedPrivate6tabSet',
    )

  @backtabSet.GET
  def _getBacktabSet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickKeyNavigationAttachedPrivate::backtabSet'.
    """
    #  reads the data member bool
    #      QQuickKeyNavigationAttachedPrivate::backtabSet
    return self.uglySide.call(
        'ritual_get_34QQuickKeyNavigationAttachedPrivate10backtabSet',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @leftSet.SET
  def _setLeftSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickKeyNavigationAttachedPrivate::leftSet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('leftSet', value, bool)
    #  writes the data member bool
    #      QQuickKeyNavigationAttachedPrivate::leftSet
    self.uglySide.call(
        'ritual_set_34QQuickKeyNavigationAttachedPrivate7leftSet', value,
    )

  @rightSet.SET
  def _setRightSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickKeyNavigationAttachedPrivate::rightSet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('rightSet', value, bool)
    #  writes the data member bool
    #      QQuickKeyNavigationAttachedPrivate::rightSet
    self.uglySide.call(
        'ritual_set_34QQuickKeyNavigationAttachedPrivate8rightSet', value,
    )

  @upSet.SET
  def _setUpSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickKeyNavigationAttachedPrivate::upSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('upSet', value, bool)
    #  writes the data member bool QQuickKeyNavigationAttachedPrivate::upSet
    self.uglySide.call(
        'ritual_set_34QQuickKeyNavigationAttachedPrivate5upSet', value,
    )

  @downSet.SET
  def _setDownSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickKeyNavigationAttachedPrivate::downSet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('downSet', value, bool)
    #  writes the data member bool
    #      QQuickKeyNavigationAttachedPrivate::downSet
    self.uglySide.call(
        'ritual_set_34QQuickKeyNavigationAttachedPrivate7downSet', value,
    )

  @tabSet.SET
  def _setTabSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickKeyNavigationAttachedPrivate::tabSet'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('tabSet', value, bool)
    #  writes the data member bool QQuickKeyNavigationAttachedPrivate::tabSet
    self.uglySide.call(
        'ritual_set_34QQuickKeyNavigationAttachedPrivate6tabSet', value,
    )

  @backtabSet.SET
  def _setBacktabSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickKeyNavigationAttachedPrivate::backtabSet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('backtabSet', value, bool)
    #  writes the data member bool
    #      QQuickKeyNavigationAttachedPrivate::backtabSet
    self.uglySide.call(
        'ritual_set_34QQuickKeyNavigationAttachedPrivate10backtabSet', value,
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
    'QQuickKeyNavigationAttachedPrivate::QQuickKeyNavigationAttachedPrivate(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickkeynavigationattachedprivate.html
    """
    #  QQuickKeyNavigationAttachedPrivate::
    #      QQuickKeyNavigationAttachedPrivate()
    self._noteCreation(
        QQuickKeyNavigationAttachedPrivate, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN34QQuickKeyNavigationAttachedPrivateC1Ev',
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
