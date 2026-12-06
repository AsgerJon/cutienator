"""
qdesigner_internal::TabWidgetCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::TabWidgetCommand to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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

  from ..QtWidgets import QTabWidget
  from . import QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QTabWidget = WAIT['QTabWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TabWidgetCommand(qdesigner_internal.QDesignerFormWindowCommand):
  """
  The cute side of Qt's qdesigner_internal::TabWidgetCommand: a plain Python
  object standing in front of one C++ qdesigner_internal::TabWidgetCommand.

  It is built on the cute 'qdesigner_internal::QDesignerFormWindowCommand',
  as Qt's qdesigner_internal::TabWidgetCommand is built on Qt's
  qdesigner_internal::QDesignerFormWindowCommand, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::TabWidgetCommand that has a
  ritual and that Python can call so far, 3 names in all: 'init',
  'removePage', 'addPage'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's qdesigner_internal::TabWidgetCommand
  that Python can read are attributes, 5 in all: 'm_tabWidget', 'm_widget',
  'm_index', 'm_itemText', 'm_itemIcon'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::TabWidgetCommand::~TabWidgetCommand()': the
    destructor: Python never removes a C++
    qdesigner_internal::TabWidgetCommand.
  - Qt's 'writes the data member QPointer<QTabWidget>
    qdesigner_internal::TabWidgetCommand::m_tabWidget': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    qdesigner_internal::TabWidgetCommand::m_widget': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ qdesigner_internal::TabWidgetCommand is created at the first use,
    not by 'qdesigner_internal::TabWidgetCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::TabWidgetCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::TabWidgetCommand'

  #  A C++ qdesigner_internal::TabWidgetCommand Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_TabWidgetCommand'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::TabWidgetCommand, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_tabWidget = Field()
  m_widget = Field()
  m_index = Field()
  m_itemText = Field()
  m_itemIcon = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_tabWidget.GET
  def _getM_tabWidget(self) -> Optional[QTabWidget]:
    """
    Reads Qt's data member 'QPointer<QTabWidget>
    qdesigner_internal::TabWidgetCommand::m_tabWidget'.
    """
    #  reads the data member QPointer<QTabWidget>
    #      qdesigner_internal::TabWidgetCommand::m_tabWidget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16TabWidgetCommand11m_tabWidget',
    )
    from ..QtWidgets import QTabWidget
    return QTabWidget._cuteAt(address)

  @m_widget.GET
  def _getM_widget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    qdesigner_internal::TabWidgetCommand::m_widget'.
    """
    #  reads the data member QPointer<QWidget>
    #      qdesigner_internal::TabWidgetCommand::m_widget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16TabWidgetCommand8m_widget',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int
    qdesigner_internal::TabWidgetCommand::m_index'.
    """
    #  reads the data member int
    #      qdesigner_internal::TabWidgetCommand::m_index
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16TabWidgetCommand7m_index',
    )

  @m_itemText.GET
  def _getM_itemText(self) -> str:
    """
    Reads Qt's data member 'QString
    qdesigner_internal::TabWidgetCommand::m_itemText'.
    """
    #  reads the data member QString
    #      qdesigner_internal::TabWidgetCommand::m_itemText
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16TabWidgetCommand10m_itemText',
    )

  @m_itemIcon.GET
  def _getM_itemIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon
    qdesigner_internal::TabWidgetCommand::m_itemIcon' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::TabWidgetCommand. It keeps this object alive while it
    is held.
    """
    #  reads the data member QIcon
    #      qdesigner_internal::TabWidgetCommand::m_itemIcon
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16TabWidgetCommand10m_itemIcon',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    qdesigner_internal::TabWidgetCommand::m_index'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int
    #      qdesigner_internal::TabWidgetCommand::m_index
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16TabWidgetCommand7m_index', value,
    )

  @m_itemText.SET
  def _setM_itemText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    qdesigner_internal::TabWidgetCommand::m_itemText'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_itemText', value, str)
    #  writes the data member QString
    #      qdesigner_internal::TabWidgetCommand::m_itemText
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16TabWidgetCommand10m_itemText',
        value,
    )

  @m_itemIcon.SET
  def _setM_itemIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon
    qdesigner_internal::TabWidgetCommand::m_itemIcon'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('m_itemIcon', value, QIcon)
    #  writes the data member QIcon
    #      qdesigner_internal::TabWidgetCommand::m_itemIcon
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16TabWidgetCommand10m_itemIcon',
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
    'qdesigner_internal::TabWidgetCommand::TabWidgetCommand(
    QDesignerFormWindowInterface *formWindow)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-tabwidgetcommand.html

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::TabWidgetCommand::TabWidgetCommand(
    #      QDesignerFormWindowInterface *formWindow)
    self._noteCreation(TabWidgetCommand, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal16TabWidgetCommandC1EP28QDesignerForm'
        'WindowInterface',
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

  @overload(QTabWidget)
  @overload(NoneType)
  def init(self, tabWidget: Optional[QTabWidget]) -> None:
    """
    Calls Qt's 'void qdesigner_internal::TabWidgetCommand::init(QTabWidget
    *tabWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-tabwidgetcommand.html#init

    Parameters
    ----------

    tabWidget : Optional[QTabWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::TabWidgetCommand::init(QTabWidget *tabWidget)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal16TabWidgetCommand4initEP10QTabWidget',
        self._addressOf(tabWidget),
    )

  def removePage(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::TabWidgetCommand::removePage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-tabwidgetcommand.html
    """
    #  void qdesigner_internal::TabWidgetCommand::removePage()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal16TabWidgetCommand10removePageEv',
    )

  def addPage(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::TabWidgetCommand::addPage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-tabwidgetcommand.html#addPage
    """
    #  void qdesigner_internal::TabWidgetCommand::addPage()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal16TabWidgetCommand7addPageEv',
    )
