"""
qdesigner_internal::DeleteWidgetCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::DeleteWidgetCommand to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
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


class DeleteWidgetCommand(qdesigner_internal.QDesignerFormWindowCommand):
  """
  The cute side of Qt's qdesigner_internal::DeleteWidgetCommand: a plain
  Python object standing in front of one C++
  qdesigner_internal::DeleteWidgetCommand.

  It is built on the cute 'qdesigner_internal::QDesignerFormWindowCommand',
  as Qt's qdesigner_internal::DeleteWidgetCommand is built on Qt's
  qdesigner_internal::QDesignerFormWindowCommand, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::DeleteWidgetCommand that has a
  ritual and that Python can call so far, 3 names in all: 'init', 'redo',
  'undo'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's qdesigner_internal::DeleteWidgetCommand that Python can
  read are attributes, 14 in all: 'm_widget', 'm_parentWidget', 'm_geometry',
  'm_layoutType', 'm_layoutHelper', 'm_flags', 'm_layoutPosition',
  'm_splitterIndex', 'm_layoutSimplified', 'm_formItem', 'm_tabOrderIndex',
  'm_widgetOrderIndex', 'm_zOrderIndex', 'm_manageHelper'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::DeleteWidgetCommand::~DeleteWidgetCommand()':
    the destructor: Python never removes a C++
    qdesigner_internal::DeleteWidgetCommand.
  - Qt's 'writes the data member QPointer<QWidget>
    qdesigner_internal::DeleteWidgetCommand::m_widget': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    qdesigner_internal::DeleteWidgetCommand::m_parentWidget': a data member
    of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ qdesigner_internal::DeleteWidgetCommand is created at the first
    use, not by 'qdesigner_internal::DeleteWidgetCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::DeleteWidgetCommand.
  """

  #  The enums Qt writes inside qdesigner_internal::DeleteWidgetCommand, each
  #  a class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class DeleteFlags(CuteNum):
    """
    The enum 'qdesigner_internal::DeleteWidgetCommand::DeleteFlags' of Qt,
    with the 2 names Qt gives in it.
    """

    DoNotUnmanage = Kee[int](1)
    DoNotSimplifyLayout = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::DeleteWidgetCommand'

  #  A C++ qdesigner_internal::DeleteWidgetCommand Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_DeleteWidgetCommand'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::DeleteWidgetCommand, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_widget = Field()
  m_parentWidget = Field()
  m_geometry = Field()
  m_layoutType = Field()
  m_layoutHelper = Field()
  m_flags = Field()
  m_layoutPosition = Field()
  m_splitterIndex = Field()
  m_layoutSimplified = Field()
  m_formItem = Field()
  m_tabOrderIndex = Field()
  m_widgetOrderIndex = Field()
  m_zOrderIndex = Field()
  m_manageHelper = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_widget.GET
  def _getM_widget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    qdesigner_internal::DeleteWidgetCommand::m_widget'.
    """
    #  reads the data member QPointer<QWidget>
    #      qdesigner_internal::DeleteWidgetCommand::m_widget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand8m_widget',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_parentWidget.GET
  def _getM_parentWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    qdesigner_internal::DeleteWidgetCommand::m_parentWidget'.
    """
    #  reads the data member QPointer<QWidget>
    #      qdesigner_internal::DeleteWidgetCommand::m_parentWidget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand14m_parentWidg'
        'et',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_geometry.GET
  def _getM_geometry(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    qdesigner_internal::DeleteWidgetCommand::m_geometry' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::DeleteWidgetCommand. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect
    #      qdesigner_internal::DeleteWidgetCommand::m_geometry
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand10m_geometry',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_layoutType.GET
  def _getM_layoutType(self) -> qdesigner_internal.LayoutInfo.Type:
    """
    Reads Qt's data member 'qdesigner_internal::LayoutInfo::Type
    qdesigner_internal::DeleteWidgetCommand::m_layoutType'.
    """
    #  reads the data member LayoutInfo::Type
    #      qdesigner_internal::DeleteWidgetCommand::m_layoutType
    return qdesigner_internal.LayoutInfo.Type(self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand12m_layoutType',
    ))

  @m_layoutHelper.GET
  def _getM_layoutHelper(self) -> Optional[qdesigner_internal.LayoutHelper]:
    """
    Reads Qt's data member 'qdesigner_internal::LayoutHelper *
    qdesigner_internal::DeleteWidgetCommand::m_layoutHelper'.
    """
    #  reads the data member LayoutHelper *
    #      qdesigner_internal::DeleteWidgetCommand::m_layoutHelper
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand14m_layoutHelp'
        'er',
    )
    return qdesigner_internal.LayoutHelper._cuteAt(address)

  @m_flags.GET
  def _getM_flags(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    qdesigner_internal::DeleteWidgetCommand::m_flags'.
    """
    #  reads the data member unsigned int
    #      qdesigner_internal::DeleteWidgetCommand::m_flags
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand7m_flags',
    )

  @m_layoutPosition.GET
  def _getM_layoutPosition(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    qdesigner_internal::DeleteWidgetCommand::m_layoutPosition' in place: what
    it gives stands for the member itself, and a change made through it
    changes this qdesigner_internal::DeleteWidgetCommand. It keeps this
    object alive while it is held.
    """
    #  reads the data member QRect
    #      qdesigner_internal::DeleteWidgetCommand::m_layoutPosition
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand16m_layoutPosi'
        'tion',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_splitterIndex.GET
  def _getM_splitterIndex(self) -> int:
    """
    Reads Qt's data member 'int
    qdesigner_internal::DeleteWidgetCommand::m_splitterIndex'.
    """
    #  reads the data member int
    #      qdesigner_internal::DeleteWidgetCommand::m_splitterIndex
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand15m_splitterIn'
        'dex',
    )

  @m_layoutSimplified.GET
  def _getM_layoutSimplified(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::DeleteWidgetCommand::m_layoutSimplified'.
    """
    #  reads the data member bool
    #      qdesigner_internal::DeleteWidgetCommand::m_layoutSimplified
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand18m_layoutSimp'
        'lified',
    )

  @m_formItem.GET
  def _getM_formItem(self) -> Optional[QDesignerMetaDataBaseItemInterface]:
    """
    Reads Qt's data member 'QDesignerMetaDataBaseItemInterface *
    qdesigner_internal::DeleteWidgetCommand::m_formItem'.
    """
    #  reads the data member QDesignerMetaDataBaseItemInterface *
    #      qdesigner_internal::DeleteWidgetCommand::m_formItem
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand10m_formItem',
    )
    from . import QDesignerMetaDataBaseItemInterface
    return QDesignerMetaDataBaseItemInterface._cuteAt(address)

  @m_tabOrderIndex.GET
  def _getM_tabOrderIndex(self) -> int:
    """
    Reads Qt's data member 'int
    qdesigner_internal::DeleteWidgetCommand::m_tabOrderIndex'.
    """
    #  reads the data member int
    #      qdesigner_internal::DeleteWidgetCommand::m_tabOrderIndex
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand15m_tabOrderIn'
        'dex',
    )

  @m_widgetOrderIndex.GET
  def _getM_widgetOrderIndex(self) -> int:
    """
    Reads Qt's data member 'int
    qdesigner_internal::DeleteWidgetCommand::m_widgetOrderIndex'.
    """
    #  reads the data member int
    #      qdesigner_internal::DeleteWidgetCommand::m_widgetOrderIndex
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand18m_widgetOrde'
        'rIndex',
    )

  @m_zOrderIndex.GET
  def _getM_zOrderIndex(self) -> int:
    """
    Reads Qt's data member 'int
    qdesigner_internal::DeleteWidgetCommand::m_zOrderIndex'.
    """
    #  reads the data member int
    #      qdesigner_internal::DeleteWidgetCommand::m_zOrderIndex
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand13m_zOrderInde'
        'x',
    )

  @m_manageHelper.GET
  def _getM_manageHelper(
      self,
  ) -> qdesigner_internal.ManageWidgetCommandHelper:
    """
    Reads Qt's data member 'qdesigner_internal::ManageWidgetCommandHelper
    qdesigner_internal::DeleteWidgetCommand::m_manageHelper' in place: what
    it gives stands for the member itself, and a change made through it
    changes this qdesigner_internal::DeleteWidgetCommand. It keeps this
    object alive while it is held.
    """
    #  reads the data member ManageWidgetCommandHelper
    #      qdesigner_internal::DeleteWidgetCommand::m_manageHelper
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal19DeleteWidgetCommand14m_manageHelp'
        'er',
    )
    return qdesigner_internal.ManageWidgetCommandHelper._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_geometry.SET
  def _setM_geometry(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    qdesigner_internal::DeleteWidgetCommand::m_geometry'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_geometry', value, QRect)
    #  writes the data member QRect
    #      qdesigner_internal::DeleteWidgetCommand::m_geometry
    self.uglySide.call(
        'ritual_set_18qdesigner_internal19DeleteWidgetCommand10m_geometry',
        self._valueOf(value),
    )

  @m_layoutType.SET
  def _setM_layoutType(
      self,
      value: qdesigner_internal.LayoutInfo.Type,
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::LayoutInfo::Type
    qdesigner_internal::DeleteWidgetCommand::m_layoutType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, qdesigner_internal.LayoutInfo.Type):
      raise TypeException(
          'm_layoutType', value, qdesigner_internal.LayoutInfo.Type)
    #  writes the data member LayoutInfo::Type
    #      qdesigner_internal::DeleteWidgetCommand::m_layoutType
    self.uglySide.call(
        'ritual_set_18qdesigner_internal19DeleteWidgetCommand12m_layoutType',
        value.value,
    )

  @m_layoutHelper.SET
  def _setM_layoutHelper(
      self,
      value: qdesigner_internal.LayoutHelper,
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::LayoutHelper *
    qdesigner_internal::DeleteWidgetCommand::m_layoutHelper'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (qdesigner_internal.LayoutHelper, NoneType)):
      raise TypeException(
          'm_layoutHelper', value, qdesigner_internal.LayoutHelper, NoneType)
    #  writes the data member LayoutHelper *
    #      qdesigner_internal::DeleteWidgetCommand::m_layoutHelper
    self.uglySide.call(
        'ritual_set_18qdesigner_internal19DeleteWidgetCommand14m_layoutHelp'
        'er',
        self._addressOf(value),
    )

  @m_flags.SET
  def _setM_flags(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    qdesigner_internal::DeleteWidgetCommand::m_flags'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_flags', value, int)
    #  writes the data member unsigned int
    #      qdesigner_internal::DeleteWidgetCommand::m_flags
    self.uglySide.call(
        'ritual_set_18qdesigner_internal19DeleteWidgetCommand7m_flags',
        value,
    )

  @m_layoutPosition.SET
  def _setM_layoutPosition(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    qdesigner_internal::DeleteWidgetCommand::m_layoutPosition'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_layoutPosition', value, QRect)
    #  writes the data member QRect
    #      qdesigner_internal::DeleteWidgetCommand::m_layoutPosition
    self.uglySide.call(
        'ritual_set_18qdesigner_internal19DeleteWidgetCommand16m_layoutPosi'
        'tion',
        self._valueOf(value),
    )

  @m_splitterIndex.SET
  def _setM_splitterIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    qdesigner_internal::DeleteWidgetCommand::m_splitterIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_splitterIndex', value, int)
    #  writes the data member int
    #      qdesigner_internal::DeleteWidgetCommand::m_splitterIndex
    self.uglySide.call(
        'ritual_set_18qdesigner_internal19DeleteWidgetCommand15m_splitterIn'
        'dex',
        value,
    )

  @m_layoutSimplified.SET
  def _setM_layoutSimplified(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::DeleteWidgetCommand::m_layoutSimplified'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_layoutSimplified', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::DeleteWidgetCommand::m_layoutSimplified
    self.uglySide.call(
        'ritual_set_18qdesigner_internal19DeleteWidgetCommand18m_layoutSimp'
        'lified',
        value,
    )

  @m_formItem.SET
  def _setM_formItem(
      self,
      value: QDesignerMetaDataBaseItemInterface,
  ) -> None:
    """
    Writes Qt's data member 'QDesignerMetaDataBaseItemInterface *
    qdesigner_internal::DeleteWidgetCommand::m_formItem'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QDesignerMetaDataBaseItemInterface
    if not isinstance(value, (QDesignerMetaDataBaseItemInterface, NoneType)):
      raise TypeException(
          'm_formItem', value, QDesignerMetaDataBaseItemInterface, NoneType)
    #  writes the data member QDesignerMetaDataBaseItemInterface *
    #      qdesigner_internal::DeleteWidgetCommand::m_formItem
    self.uglySide.call(
        'ritual_set_18qdesigner_internal19DeleteWidgetCommand10m_formItem',
        self._addressOf(value),
    )

  @m_tabOrderIndex.SET
  def _setM_tabOrderIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    qdesigner_internal::DeleteWidgetCommand::m_tabOrderIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_tabOrderIndex', value, int)
    #  writes the data member int
    #      qdesigner_internal::DeleteWidgetCommand::m_tabOrderIndex
    self.uglySide.call(
        'ritual_set_18qdesigner_internal19DeleteWidgetCommand15m_tabOrderIn'
        'dex',
        value,
    )

  @m_widgetOrderIndex.SET
  def _setM_widgetOrderIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    qdesigner_internal::DeleteWidgetCommand::m_widgetOrderIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_widgetOrderIndex', value, int)
    #  writes the data member int
    #      qdesigner_internal::DeleteWidgetCommand::m_widgetOrderIndex
    self.uglySide.call(
        'ritual_set_18qdesigner_internal19DeleteWidgetCommand18m_widgetOrde'
        'rIndex',
        value,
    )

  @m_zOrderIndex.SET
  def _setM_zOrderIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    qdesigner_internal::DeleteWidgetCommand::m_zOrderIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_zOrderIndex', value, int)
    #  writes the data member int
    #      qdesigner_internal::DeleteWidgetCommand::m_zOrderIndex
    self.uglySide.call(
        'ritual_set_18qdesigner_internal19DeleteWidgetCommand13m_zOrderInde'
        'x',
        value,
    )

  @m_manageHelper.SET
  def _setM_manageHelper(
      self,
      value: qdesigner_internal.ManageWidgetCommandHelper,
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::ManageWidgetCommandHelper
    qdesigner_internal::DeleteWidgetCommand::m_manageHelper'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, qdesigner_internal.ManageWidgetCommandHelper):
      raise TypeException(
          'm_manageHelper', value, qdesigner_internal.ManageWidgetCommandHelper)
    #  writes the data member ManageWidgetCommandHelper
    #      qdesigner_internal::DeleteWidgetCommand::m_manageHelper
    self.uglySide.call(
        'ritual_set_18qdesigner_internal19DeleteWidgetCommand14m_manageHelp'
        'er',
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
    'qdesigner_internal::DeleteWidgetCommand::DeleteWidgetCommand(
    QDesignerFormWindowInterface *formWindow)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-deletewidgetcommand.html

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::DeleteWidgetCommand::DeleteWidgetCommand(
    #      QDesignerFormWindowInterface *formWindow)
    self._noteCreation(DeleteWidgetCommand, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal19DeleteWidgetCommandC1EP28QDesignerF'
        'ormWindowInterface',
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
  @overload(QWidget, int)
  @overload(NoneType, int)
  def init(self, widget: Optional[QWidget], flags: int = 0) -> None:
    """
    Calls Qt's 'void qdesigner_internal::DeleteWidgetCommand::init(QWidget
    *widget, unsigned int flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-deletewidgetcommand.html#init

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void qdesigner_internal::DeleteWidgetCommand::init(QWidget *widget,
    #      unsigned int flags)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal19DeleteWidgetCommand4initEP7QWidgetj',
        self._addressOf(widget), flags,
    )

  def redo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::DeleteWidgetCommand::redo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-deletewidgetcommand.html#redo
    """
    #  void qdesigner_internal::DeleteWidgetCommand::redo()
    ritual = 'ritual_ZN18qdesigner_internal19DeleteWidgetCommand4redoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal19DeleteWidgetCommand4redoEv')
    self.uglySide.call(ritual)

  def undo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::DeleteWidgetCommand::undo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-deletewidgetcommand.html#undo
    """
    #  void qdesigner_internal::DeleteWidgetCommand::undo()
    ritual = 'ritual_ZN18qdesigner_internal19DeleteWidgetCommand4undoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal19DeleteWidgetCommand4undoEv')
    self.uglySide.call(ritual)
