"""
QQuickTableViewDelegatePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquicktableviewdelegate_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickTableViewDelegatePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQuickItemDelegatePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QPalette
  from . import QQuickTableViewDelegate


class QQuickTableViewDelegatePrivate(QQuickItemDelegatePrivate):
  """
  The cute side of Qt's QQuickTableViewDelegatePrivate: a plain Python object
  standing in front of one C++ QQuickTableViewDelegatePrivate.

  It is built on the cute 'QQuickItemDelegatePrivate', as Qt's
  QQuickTableViewDelegatePrivate is built on Qt's QQuickItemDelegatePrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTableViewDelegatePrivate that has a ritual and
  that Python can call so far, 2 names in all: 'q_func', 'defaultPalette'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickTableViewDelegatePrivate that Python can read are attributes, 4 in
  all: 'm_tableView', 'current', 'selected', 'editing'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickTableViewDelegate
    *QQuickTableViewDelegatePrivate::q_func() const': takes in Python what
    'QQuickTableViewDelegate *QQuickTableViewDelegatePrivate::q_func()'
    takes.
  - Qt's 'writes the data member QPointer<QQuickTableView>
    QQuickTableViewDelegatePrivate::m_tableView': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickTableViewDelegatePrivate is created at the first use, not
    by 'QQuickTableViewDelegatePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTableViewDelegatePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTableViewDelegatePrivate'

  #  A C++ QQuickTableViewDelegatePrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTableViewDelegatePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTableViewDelegatePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_tableView = Field()
  current = Field()
  selected = Field()
  editing = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_tableView.GET
  def _getM_tableView(self) -> Optional[QQuickTableView]:
    """
    Reads Qt's data member 'QPointer<QQuickTableView>
    QQuickTableViewDelegatePrivate::m_tableView'.
    """
    #  reads the data member QPointer<QQuickTableView>
    #      QQuickTableViewDelegatePrivate::m_tableView
    address = self.uglySide.call(
        'ritual_get_30QQuickTableViewDelegatePrivate11m_tableView',
    )
    from ..QtQuick import QQuickTableView
    return QQuickTableView._cuteAt(address)

  @current.GET
  def _getCurrent(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTableViewDelegatePrivate::current'.
    """
    #  reads the data member bool QQuickTableViewDelegatePrivate::current
    return self.uglySide.call(
        'ritual_get_30QQuickTableViewDelegatePrivate7current',
    )

  @selected.GET
  def _getSelected(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTableViewDelegatePrivate::selected'.
    """
    #  reads the data member bool QQuickTableViewDelegatePrivate::selected
    return self.uglySide.call(
        'ritual_get_30QQuickTableViewDelegatePrivate8selected',
    )

  @editing.GET
  def _getEditing(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTableViewDelegatePrivate::editing'.
    """
    #  reads the data member bool QQuickTableViewDelegatePrivate::editing
    return self.uglySide.call(
        'ritual_get_30QQuickTableViewDelegatePrivate7editing',
    )

  def defaultPalette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QQuickTableViewDelegatePrivate::defaultPalette()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewdelegateprivate.html#defaultPalette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QQuickTableViewDelegatePrivate::defaultPalette() const
    ritual = 'ritual_ZNK30QQuickTableViewDelegatePrivate14defaultPaletteEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK30QQuickTableViewDelegatePrivate14defaultPaletteEv')
    address = self.uglySide.call(ritual)
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @current.SET
  def _setCurrent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTableViewDelegatePrivate::current'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('current', value, bool)
    #  writes the data member bool QQuickTableViewDelegatePrivate::current
    self.uglySide.call(
        'ritual_set_30QQuickTableViewDelegatePrivate7current', value,
    )

  @selected.SET
  def _setSelected(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTableViewDelegatePrivate::selected'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selected', value, bool)
    #  writes the data member bool QQuickTableViewDelegatePrivate::selected
    self.uglySide.call(
        'ritual_set_30QQuickTableViewDelegatePrivate8selected', value,
    )

  @editing.SET
  def _setEditing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTableViewDelegatePrivate::editing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('editing', value, bool)
    #  writes the data member bool QQuickTableViewDelegatePrivate::editing
    self.uglySide.call(
        'ritual_set_30QQuickTableViewDelegatePrivate7editing', value,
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
    'QQuickTableViewDelegatePrivate::QQuickTableViewDelegatePrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewdelegateprivate.html
    """
    #  QQuickTableViewDelegatePrivate::QQuickTableViewDelegatePrivate()
    self._noteCreation(
        QQuickTableViewDelegatePrivate, lambda: Rituals.callFrom(
            'QtQuickTemplates2',
            'ritual_ZN30QQuickTableViewDelegatePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickTableViewDelegate]:
    """
    Calls Qt's 'QQuickTableViewDelegate
    *QQuickTableViewDelegatePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewdelegateprivate.html#q_func

    Returns
    -------

    Optional[QQuickTableViewDelegate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTableViewDelegate *QQuickTableViewDelegatePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN30QQuickTableViewDelegatePrivate6q_funcEv',
    )
    from . import QQuickTableViewDelegate
    return QQuickTableViewDelegate._cuteAt(address)
