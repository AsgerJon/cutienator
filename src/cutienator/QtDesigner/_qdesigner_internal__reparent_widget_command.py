"""
qdesigner_internal::ReparentWidgetCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::ReparentWidgetCommand to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QWidget
  from . import QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ReparentWidgetCommand(qdesigner_internal.QDesignerFormWindowCommand):
  """
  The cute side of Qt's qdesigner_internal::ReparentWidgetCommand: a plain
  Python object standing in front of one C++
  qdesigner_internal::ReparentWidgetCommand.

  It is built on the cute 'qdesigner_internal::QDesignerFormWindowCommand',
  as Qt's qdesigner_internal::ReparentWidgetCommand is built on Qt's
  qdesigner_internal::QDesignerFormWindowCommand, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::ReparentWidgetCommand that has a
  ritual and that Python can call so far, 3 names in all: 'init', 'redo',
  'undo'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's qdesigner_internal::ReparentWidgetCommand that Python can
  read are attributes, 7 in all: 'm_widget', 'm_oldPos', 'm_newPos',
  'm_oldParentWidget', 'm_newParentWidget', 'm_oldParentList',
  'm_oldParentZOrder'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QPointer<QWidget>
    qdesigner_internal::ReparentWidgetCommand::m_widget': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    qdesigner_internal::ReparentWidgetCommand::m_oldParentWidget': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    qdesigner_internal::ReparentWidgetCommand::m_newParentWidget': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ qdesigner_internal::ReparentWidgetCommand is created at the first
    use, not by 'qdesigner_internal::ReparentWidgetCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::ReparentWidgetCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::ReparentWidgetCommand'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::ReparentWidgetCommand, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_widget = Field()
  m_oldPos = Field()
  m_newPos = Field()
  m_oldParentWidget = Field()
  m_newParentWidget = Field()
  m_oldParentList = Field()
  m_oldParentZOrder = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_widget.GET
  def _getM_widget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    qdesigner_internal::ReparentWidgetCommand::m_widget'.
    """
    #  reads the data member QPointer<QWidget>
    #      qdesigner_internal::ReparentWidgetCommand::m_widget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21ReparentWidgetCommand8m_widget',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_oldPos.GET
  def _getM_oldPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    qdesigner_internal::ReparentWidgetCommand::m_oldPos' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::ReparentWidgetCommand. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPoint
    #      qdesigner_internal::ReparentWidgetCommand::m_oldPos
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21ReparentWidgetCommand8m_oldPos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_newPos.GET
  def _getM_newPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    qdesigner_internal::ReparentWidgetCommand::m_newPos' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::ReparentWidgetCommand. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPoint
    #      qdesigner_internal::ReparentWidgetCommand::m_newPos
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21ReparentWidgetCommand8m_newPos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_oldParentWidget.GET
  def _getM_oldParentWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    qdesigner_internal::ReparentWidgetCommand::m_oldParentWidget'.
    """
    #  reads the data member QPointer<QWidget>
    #      qdesigner_internal::ReparentWidgetCommand::m_oldParentWidget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21ReparentWidgetCommand17m_oldParen'
        'tWidget',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_newParentWidget.GET
  def _getM_newParentWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    qdesigner_internal::ReparentWidgetCommand::m_newParentWidget'.
    """
    #  reads the data member QPointer<QWidget>
    #      qdesigner_internal::ReparentWidgetCommand::m_newParentWidget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21ReparentWidgetCommand17m_newParen'
        'tWidget',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_oldParentList.GET
  def _getM_oldParentList(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QWidgetList
    qdesigner_internal::ReparentWidgetCommand::m_oldParentList' in place:
    what it gives stands for the member itself, and a change made through it
    changes this qdesigner_internal::ReparentWidgetCommand. It keeps this
    object alive while it is held.
    """
    #  reads the data member QWidgetList
    #      qdesigner_internal::ReparentWidgetCommand::m_oldParentList
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21ReparentWidgetCommand15m_oldParen'
        'tList',
    )
    from ..QtWidgets import QWidget
    return QList[QWidget]._cuteInside(address, self)

  @m_oldParentZOrder.GET
  def _getM_oldParentZOrder(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QWidgetList
    qdesigner_internal::ReparentWidgetCommand::m_oldParentZOrder' in place:
    what it gives stands for the member itself, and a change made through it
    changes this qdesigner_internal::ReparentWidgetCommand. It keeps this
    object alive while it is held.
    """
    #  reads the data member QWidgetList
    #      qdesigner_internal::ReparentWidgetCommand::m_oldParentZOrder
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21ReparentWidgetCommand17m_oldParen'
        'tZOrder',
    )
    from ..QtWidgets import QWidget
    return QList[QWidget]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_oldPos.SET
  def _setM_oldPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    qdesigner_internal::ReparentWidgetCommand::m_oldPos'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_oldPos', value, QPoint)
    #  writes the data member QPoint
    #      qdesigner_internal::ReparentWidgetCommand::m_oldPos
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21ReparentWidgetCommand8m_oldPos',
        self._valueOf(value),
    )

  @m_newPos.SET
  def _setM_newPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    qdesigner_internal::ReparentWidgetCommand::m_newPos'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_newPos', value, QPoint)
    #  writes the data member QPoint
    #      qdesigner_internal::ReparentWidgetCommand::m_newPos
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21ReparentWidgetCommand8m_newPos',
        self._valueOf(value),
    )

  @m_oldParentList.SET
  def _setM_oldParentList(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QWidgetList
    qdesigner_internal::ReparentWidgetCommand::m_oldParentList'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('m_oldParentList', value, QList[QWidget])
    #  writes the data member QWidgetList
    #      qdesigner_internal::ReparentWidgetCommand::m_oldParentList
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21ReparentWidgetCommand15m_oldParen'
        'tList',
        self._valueOf(value),
    )

  @m_oldParentZOrder.SET
  def _setM_oldParentZOrder(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QWidgetList
    qdesigner_internal::ReparentWidgetCommand::m_oldParentZOrder'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('m_oldParentZOrder', value, QList[QWidget])
    #  writes the data member QWidgetList
    #      qdesigner_internal::ReparentWidgetCommand::m_oldParentZOrder
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21ReparentWidgetCommand17m_oldParen'
        'tZOrder',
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

  @overload(QDesignerFormWindowInterface)
  @overload(NoneType)
  def __init__(
      self,
      formWindow: Optional[QDesignerFormWindowInterface],
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::ReparentWidgetCommand::ReparentWidgetCommand(
    QDesignerFormWindowInterface *formWindow)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-reparentwidgetcommand.html

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::ReparentWidgetCommand::ReparentWidgetCommand(
    #      QDesignerFormWindowInterface *formWindow)
    self._noteCreation(ReparentWidgetCommand, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal21ReparentWidgetCommandC1EP28QDesigne'
        'rFormWindowInterface',
        self._addressOf(formWindow),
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

  @overload(QWidget, QWidget)
  @overload(QWidget, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def init(
      self,
      widget: Optional[QWidget],
      parentWidget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ReparentWidgetCommand::init(QWidget
    *widget, QWidget *parentWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-reparentwidgetcommand.html#init

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ReparentWidgetCommand::init(QWidget *widget,
    #      QWidget *parentWidget)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal21ReparentWidgetCommand4initEP7QWidge'
        'tS2_',
        self._addressOf(widget), self._addressOf(parentWidget),
    )

  def redo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ReparentWidgetCommand::redo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-reparentwidgetcommand.html#redo
    """
    #  void qdesigner_internal::ReparentWidgetCommand::redo()
    ritual = 'ritual_ZN18qdesigner_internal21ReparentWidgetCommand4redoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal21ReparentWidgetCommand4redoEv')
    self.uglySide.call(ritual)

  def undo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ReparentWidgetCommand::undo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-reparentwidgetcommand.html#undo
    """
    #  void qdesigner_internal::ReparentWidgetCommand::undo()
    ritual = 'ritual_ZN18qdesigner_internal21ReparentWidgetCommand4undoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal21ReparentWidgetCommand4undoEv')
    self.uglySide.call(ritual)
