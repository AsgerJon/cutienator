"""
qdesigner_internal::ContainerWidgetCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::ContainerWidgetCommand to be private: it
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

  from ..QtWidgets import QWidget
  from . import QDesignerContainerExtension, QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ContainerWidgetCommand(qdesigner_internal.QDesignerFormWindowCommand):
  """
  The cute side of Qt's qdesigner_internal::ContainerWidgetCommand: a plain
  Python object standing in front of one C++
  qdesigner_internal::ContainerWidgetCommand.

  It is built on the cute 'qdesigner_internal::QDesignerFormWindowCommand',
  as Qt's qdesigner_internal::ContainerWidgetCommand is built on Qt's
  qdesigner_internal::QDesignerFormWindowCommand, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::ContainerWidgetCommand that has
  a ritual and that Python can call so far, 4 names in all:
  'containerExtension', 'init', 'removePage', 'addPage'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  qdesigner_internal::ContainerWidgetCommand that Python can read are
  attributes, 3 in all: 'm_containerWidget', 'm_widget', 'm_index'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'qdesigner_internal::ContainerWidgetCommand::~ContainerWidgetCommand()':
    the destructor: Python never removes a C++
    qdesigner_internal::ContainerWidgetCommand.
  - Qt's 'writes the data member QPointer<QWidget>
    qdesigner_internal::ContainerWidgetCommand::m_containerWidget': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    qdesigner_internal::ContainerWidgetCommand::m_widget': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ qdesigner_internal::ContainerWidgetCommand is created at the
    first use, not by 'qdesigner_internal::ContainerWidgetCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::ContainerWidgetCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::ContainerWidgetCommand'

  #  A C++ qdesigner_internal::ContainerWidgetCommand Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_ContainerWidgetCommand'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::ContainerWidgetCommand,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_containerWidget = Field()
  m_widget = Field()
  m_index = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_containerWidget.GET
  def _getM_containerWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    qdesigner_internal::ContainerWidgetCommand::m_containerWidget'.
    """
    #  reads the data member QPointer<QWidget>
    #      qdesigner_internal::ContainerWidgetCommand::m_containerWidget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22ContainerWidgetCommand17m_contain'
        'erWidget',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_widget.GET
  def _getM_widget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    qdesigner_internal::ContainerWidgetCommand::m_widget'.
    """
    #  reads the data member QPointer<QWidget>
    #      qdesigner_internal::ContainerWidgetCommand::m_widget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22ContainerWidgetCommand8m_widget',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int
    qdesigner_internal::ContainerWidgetCommand::m_index'.
    """
    #  reads the data member int
    #      qdesigner_internal::ContainerWidgetCommand::m_index
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal22ContainerWidgetCommand7m_index',
    )

  def containerExtension(self) -> Optional[QDesignerContainerExtension]:
    """
    Calls Qt's 'QDesignerContainerExtension
    *qdesigner_internal::ContainerWidgetCommand::containerExtension() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-containerwidgetcommand.html

    Returns
    -------

    Optional[QDesignerContainerExtension]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDesignerContainerExtension
    #      *qdesigner_internal::ContainerWidgetCommand::containerExtension()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal22ContainerWidgetCommand18containerE'
        'xtensionEv',
    )
    from . import QDesignerContainerExtension
    return QDesignerContainerExtension._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    qdesigner_internal::ContainerWidgetCommand::m_index'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int
    #      qdesigner_internal::ContainerWidgetCommand::m_index
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22ContainerWidgetCommand7m_index',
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
    'qdesigner_internal::ContainerWidgetCommand::ContainerWidgetCommand(
    QDesignerFormWindowInterface *formWindow)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-containerwidgetcommand.html

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::ContainerWidgetCommand::
    #      ContainerWidgetCommand(QDesignerFormWindowInterface *formWindow)
    self._noteCreation(ContainerWidgetCommand, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal22ContainerWidgetCommandC1EP28QDesign'
        'erFormWindowInterface',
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

  @overload(QWidget)
  @overload(NoneType)
  def init(self, containerWidget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ContainerWidgetCommand::init(QWidget
    *containerWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-containerwidgetcommand.html

    Parameters
    ----------

    containerWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ContainerWidgetCommand::init(QWidget
    #      *containerWidget)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22ContainerWidgetCommand4initEP7QWidg'
        'et',
        self._addressOf(containerWidget),
    )

  def removePage(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ContainerWidgetCommand::removePage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-containerwidgetcommand.html
    """
    #  void qdesigner_internal::ContainerWidgetCommand::removePage()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22ContainerWidgetCommand10removePageE'
        'v',
    )

  def addPage(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ContainerWidgetCommand::addPage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-containerwidgetcommand.html
    """
    #  void qdesigner_internal::ContainerWidgetCommand::addPage()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22ContainerWidgetCommand7addPageEv',
    )
