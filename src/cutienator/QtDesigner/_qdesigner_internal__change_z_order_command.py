"""
qdesigner_internal::ChangeZOrderCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::ChangeZOrderCommand to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtWidgets import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ChangeZOrderCommand(qdesigner_internal.QDesignerFormWindowCommand):
  """
  The cute side of Qt's qdesigner_internal::ChangeZOrderCommand: a plain
  Python object standing in front of one C++
  qdesigner_internal::ChangeZOrderCommand.

  It is built on the cute 'qdesigner_internal::QDesignerFormWindowCommand',
  as Qt's qdesigner_internal::ChangeZOrderCommand is built on Qt's
  qdesigner_internal::QDesignerFormWindowCommand, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::ChangeZOrderCommand that has a
  ritual and that Python can call so far, 5 names in all: 'init', 'redo',
  'undo', 'reorderWidget', 'reorder'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's qdesigner_internal::ChangeZOrderCommand that Python can read are
  attributes, 3 in all: 'm_widget', 'm_oldPreceding', 'm_oldParentZOrder';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QPointer<QWidget>
    qdesigner_internal::ChangeZOrderCommand::m_widget': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    qdesigner_internal::ChangeZOrderCommand::m_oldPreceding': a data member
    of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the Cute++ class does not fill in every function it leaves
  open.

  What to expect
  --------------

  - The C++ qdesigner_internal::ChangeZOrderCommand is created at the first
    use, not by 'qdesigner_internal::ChangeZOrderCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::ChangeZOrderCommand.
  - Each name of Qt's qdesigner_internal::ChangeZOrderCommand that has no
    cute function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::ChangeZOrderCommand'

  #  The functions Qt calls itself that
  #  qdesigner_internal::ChangeZOrderCommand is the first to declare. A class
  #  of a program built on it can write one anew, and Qt then calls that. For
  #  each name: the key C++ knows the function by, what it gives, and what it
  #  takes.
  __virtual_functions__ = {
      'reorderWidget': (
          ('_ZNK18qdesigner_internal19ChangeZOrderCommand13reorderWidgetERK'
           '5QListIP7QWidgetES3_',
           ('address', 'list', 'QList|QtWidgets:QWidget'),
           (
               ('address', 'list', 'QList|QtWidgets:QWidget'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'reorder': (
          ('_ZNK18qdesigner_internal19ChangeZOrderCommand7reorderEP7QWidget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::ChangeZOrderCommand, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_widget = Field()
  m_oldPreceding = Field()
  m_oldParentZOrder = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_widget.GET
  def _getM_widget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    qdesigner_internal::ChangeZOrderCommand::m_widget'.
    """
    #  reads the data member QPointer<QWidget>
    #      qdesigner_internal::ChangeZOrderCommand::m_widget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal19ChangeZOrderCommand8m_widget',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_oldPreceding.GET
  def _getM_oldPreceding(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    qdesigner_internal::ChangeZOrderCommand::m_oldPreceding'.
    """
    #  reads the data member QPointer<QWidget>
    #      qdesigner_internal::ChangeZOrderCommand::m_oldPreceding
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal19ChangeZOrderCommand14m_oldPrecedi'
        'ng',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_oldParentZOrder.GET
  def _getM_oldParentZOrder(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QWidgetList
    qdesigner_internal::ChangeZOrderCommand::m_oldParentZOrder' in place:
    what it gives stands for the member itself, and a change made through it
    changes this qdesigner_internal::ChangeZOrderCommand. It keeps this
    object alive while it is held.
    """
    #  reads the data member QWidgetList
    #      qdesigner_internal::ChangeZOrderCommand::m_oldParentZOrder
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal19ChangeZOrderCommand17m_oldParentZ'
        'Order',
    )
    from ..QtWidgets import QWidget
    return QList[QWidget]._cuteInside(address, self)

  @overload(QList[QWidget], QWidget)
  @overload(QList[QWidget], NoneType)
  @abstract
  def reorderWidget(
      self,
      list: QList[QWidget],
      widget: Optional[QWidget],
  ) -> QList[QWidget]:
    """
    Qt's 'QWidgetList
    qdesigner_internal::ChangeZOrderCommand::reorderWidget(const QWidgetList
    &list, QWidget *widget) const', an abstract method: a class built on
    ChangeZOrderCommand writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-changezordercommand.html

    Parameters
    ----------

    list : QList[QWidget]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QWidget]
      A new cute list around the copy Qt gave back. Python owns it.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_oldParentZOrder.SET
  def _setM_oldParentZOrder(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QWidgetList
    qdesigner_internal::ChangeZOrderCommand::m_oldParentZOrder'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('m_oldParentZOrder', value, QList[QWidget])
    #  writes the data member QWidgetList
    #      qdesigner_internal::ChangeZOrderCommand::m_oldParentZOrder
    self.uglySide.call(
        'ritual_set_18qdesigner_internal19ChangeZOrderCommand17m_oldParentZ'
        'Order',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'qdesigner_internal::ChangeZOrderCommand::ChangeZOrderCommand(
    QDesignerFormWindowInterface *formWindow)': the class is abstract, so C++
    cannot make one, and the Cute++ class does not fill in every function it
    leaves open.
    """
    raise NotImplementedError(
        "'qdesigner_internal.ChangeZOrderCommand.__init__' has no cute "
        "function yet. Qt's "
        "'qdesigner_internal::ChangeZOrderCommand::ChangeZOrderCommand(QDesi"
        "gnerFormWindowInterface *formWindow)': the class is abstract, so "
        "C++ cannot make one, and the Cute++ class does not fill in every "
        "function it leaves open.")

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

  @overload(QWidget)
  @overload(NoneType)
  def init(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ChangeZOrderCommand::init(QWidget
    *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-changezordercommand.html#init

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ChangeZOrderCommand::init(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal19ChangeZOrderCommand4initEP7QWidget',
        self._addressOf(widget),
    )

  def redo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ChangeZOrderCommand::redo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-changezordercommand.html#redo
    """
    #  void qdesigner_internal::ChangeZOrderCommand::redo()
    ritual = 'ritual_ZN18qdesigner_internal19ChangeZOrderCommand4redoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal19ChangeZOrderCommand4redoEv')
    self.uglySide.call(ritual)

  def undo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ChangeZOrderCommand::undo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-changezordercommand.html#undo
    """
    #  void qdesigner_internal::ChangeZOrderCommand::undo()
    ritual = 'ritual_ZN18qdesigner_internal19ChangeZOrderCommand4undoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal19ChangeZOrderCommand4undoEv')
    self.uglySide.call(ritual)

  @overload(QWidget)
  @overload(NoneType)
  @abstract
  def reorder(self, widget: Optional[QWidget]) -> None:
    """
    Qt's 'void qdesigner_internal::ChangeZOrderCommand::reorder(QWidget
    *widget) const', an abstract method: a class built on ChangeZOrderCommand
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-changezordercommand.html

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
