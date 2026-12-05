"""
QQuickItemDelegatePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickitemdelegate_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickItemDelegatePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQuickAbstractButtonPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QPalette
  from . import QQuickItemDelegate


class QQuickItemDelegatePrivate(QQuickAbstractButtonPrivate):
  """
  The cute side of Qt's QQuickItemDelegatePrivate: a plain Python object
  standing in front of one C++ QQuickItemDelegatePrivate.

  It is built on the cute 'QQuickAbstractButtonPrivate', as Qt's
  QQuickItemDelegatePrivate is built on Qt's QQuickAbstractButtonPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickItemDelegatePrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'defaultPalette'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickItemDelegatePrivate that Python can read are attributes, 1 in all:
  'highlighted'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickItemDelegate *QQuickItemDelegatePrivate::q_func()
    const': takes in Python what 'QQuickItemDelegate
    *QQuickItemDelegatePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickItemDelegatePrivate is created at the first use, not by
    'QQuickItemDelegatePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickItemDelegatePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickItemDelegatePrivate'

  #  A C++ QQuickItemDelegatePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickItemDelegatePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickItemDelegatePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  highlighted = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @highlighted.GET
  def _getHighlighted(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemDelegatePrivate::highlighted'.
    """
    #  reads the data member bool QQuickItemDelegatePrivate::highlighted
    return self.uglySide.call(
        'ritual_get_25QQuickItemDelegatePrivate11highlighted',
    )

  def defaultPalette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QQuickItemDelegatePrivate::defaultPalette() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemdelegateprivate.html#defaultPalette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QQuickItemDelegatePrivate::defaultPalette() const
    ritual = 'ritual_ZNK25QQuickItemDelegatePrivate14defaultPaletteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QQuickItemDelegatePrivate14defaultPaletteEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @highlighted.SET
  def _setHighlighted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemDelegatePrivate::highlighted'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('highlighted', value, bool)
    #  writes the data member bool QQuickItemDelegatePrivate::highlighted
    self.uglySide.call(
        'ritual_set_25QQuickItemDelegatePrivate11highlighted', value,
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
    'QQuickItemDelegatePrivate::QQuickItemDelegatePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemdelegateprivate.html
    """
    #  QQuickItemDelegatePrivate::QQuickItemDelegatePrivate()
    self._noteCreation(QQuickItemDelegatePrivate, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN25QQuickItemDelegatePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickItemDelegate]:
    """
    Calls Qt's 'QQuickItemDelegate *QQuickItemDelegatePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemdelegateprivate.html#q_func

    Returns
    -------

    Optional[QQuickItemDelegate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItemDelegate *QQuickItemDelegatePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QQuickItemDelegatePrivate6q_funcEv',
    )
    from . import QQuickItemDelegate
    return QQuickItemDelegate._cuteAt(address)
