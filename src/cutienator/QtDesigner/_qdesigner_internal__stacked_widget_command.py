"""
qdesigner_internal::StackedWidgetCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::StackedWidgetCommand to be private: it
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
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QStackedWidget
  from . import QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QStackedWidget = WAIT['QStackedWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class StackedWidgetCommand(qdesigner_internal.QDesignerFormWindowCommand):
  """
  The cute side of Qt's qdesigner_internal::StackedWidgetCommand: a plain
  Python object standing in front of one C++
  qdesigner_internal::StackedWidgetCommand.

  It is built on the cute 'qdesigner_internal::QDesignerFormWindowCommand',
  as Qt's qdesigner_internal::StackedWidgetCommand is built on Qt's
  qdesigner_internal::QDesignerFormWindowCommand, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::StackedWidgetCommand that has a
  ritual and that Python can call so far, 3 names in all: 'init',
  'removePage', 'addPage'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's
  qdesigner_internal::StackedWidgetCommand that Python can read are
  attributes, 3 in all: 'm_stackedWidget', 'm_widget', 'm_index'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::StackedWidgetCommand::~StackedWidgetCommand()':
    the destructor: Python never removes a C++
    qdesigner_internal::StackedWidgetCommand.
  - Qt's 'writes the data member QPointer<QStackedWidget>
    qdesigner_internal::StackedWidgetCommand::m_stackedWidget': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    qdesigner_internal::StackedWidgetCommand::m_widget': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ qdesigner_internal::StackedWidgetCommand is created at the first
    use, not by 'qdesigner_internal::StackedWidgetCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::StackedWidgetCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::StackedWidgetCommand'

  #  A C++ qdesigner_internal::StackedWidgetCommand Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_StackedWidgetCommand'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::StackedWidgetCommand, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_stackedWidget = Field()
  m_widget = Field()
  m_index = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_stackedWidget.GET
  def _getM_stackedWidget(self) -> Optional[QStackedWidget]:
    """
    Reads Qt's data member 'QPointer<QStackedWidget>
    qdesigner_internal::StackedWidgetCommand::m_stackedWidget'.
    """
    #  reads the data member QPointer<QStackedWidget>
    #      qdesigner_internal::StackedWidgetCommand::m_stackedWidget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal20StackedWidgetCommand15m_stackedWi'
        'dget',
    )
    from ..QtWidgets import QStackedWidget
    return QStackedWidget._cuteAt(address)

  @m_widget.GET
  def _getM_widget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    qdesigner_internal::StackedWidgetCommand::m_widget'.
    """
    #  reads the data member QPointer<QWidget>
    #      qdesigner_internal::StackedWidgetCommand::m_widget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal20StackedWidgetCommand8m_widget',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int
    qdesigner_internal::StackedWidgetCommand::m_index'.
    """
    #  reads the data member int
    #      qdesigner_internal::StackedWidgetCommand::m_index
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal20StackedWidgetCommand7m_index',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    qdesigner_internal::StackedWidgetCommand::m_index'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int
    #      qdesigner_internal::StackedWidgetCommand::m_index
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20StackedWidgetCommand7m_index',
        value,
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
    'qdesigner_internal::StackedWidgetCommand::StackedWidgetCommand(
    QDesignerFormWindowInterface *formWindow)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stackedwidgetcommand.html

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::StackedWidgetCommand::StackedWidgetCommand(
    #      QDesignerFormWindowInterface *formWindow)
    self._noteCreation(StackedWidgetCommand, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20StackedWidgetCommandC1EP28QDesigner'
        'FormWindowInterface',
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

  @overload(QStackedWidget)
  @overload(NoneType)
  def init(self, stackedWidget: Optional[QStackedWidget]) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::StackedWidgetCommand::init(QStackedWidget
    *stackedWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stackedwidgetcommand.html#init

    Parameters
    ----------

    stackedWidget : Optional[QStackedWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::StackedWidgetCommand::init(QStackedWidget
    #      *stackedWidget)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal20StackedWidgetCommand4initEP14QStack'
        'edWidget',
        self._addressOf(stackedWidget),
    )

  def removePage(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::StackedWidgetCommand::removePage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stackedwidgetcommand.html
    """
    #  void qdesigner_internal::StackedWidgetCommand::removePage()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal20StackedWidgetCommand10removePageEv',
    )

  def addPage(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::StackedWidgetCommand::addPage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stackedwidgetcommand.html
    """
    #  void qdesigner_internal::StackedWidgetCommand::addPage()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal20StackedWidgetCommand7addPageEv',
    )
