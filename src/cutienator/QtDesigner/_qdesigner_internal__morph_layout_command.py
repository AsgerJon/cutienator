"""
qdesigner_internal::MorphLayoutCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command2_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::MorphLayoutCommand to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtWidgets import QWidget
  from . import QDesignerFormEditorInterface, QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormEditorInterface = WAIT['QDesignerFormEditorInterface']
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MorphLayoutCommand(qdesigner_internal.QDesignerFormWindowCommand):
  """
  The cute side of Qt's qdesigner_internal::MorphLayoutCommand: a plain
  Python object standing in front of one C++
  qdesigner_internal::MorphLayoutCommand.

  It is built on the cute 'qdesigner_internal::QDesignerFormWindowCommand',
  as Qt's qdesigner_internal::MorphLayoutCommand is built on Qt's
  qdesigner_internal::QDesignerFormWindowCommand, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::MorphLayoutCommand that has a
  ritual and that Python can call so far, 5 names in all: 'init', 'canMorph',
  'redo', 'undo', 'formatDescription'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's
  qdesigner_internal::MorphLayoutCommand that Python can read are attributes,
  5 in all: 'm_breakLayoutCommand', 'm_layoutCommand', 'm_newType',
  'm_widgets', 'm_layoutBase'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::MorphLayoutCommand::~MorphLayoutCommand()': the
    destructor: Python never removes a C++
    qdesigner_internal::MorphLayoutCommand.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ qdesigner_internal::MorphLayoutCommand is created at the first
    use, not by 'qdesigner_internal::MorphLayoutCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::MorphLayoutCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QDesignerFormWindowInterface, QWidget)
  @overload(QDesignerFormWindowInterface, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def canMorph(
      formWindow: Optional[QDesignerFormWindowInterface],
      w: Optional[QWidget],
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool qdesigner_internal::MorphLayoutCommand::canMorph(const
    QDesignerFormWindowInterface *formWindow, QWidget *w, int
    *ptrToCurrentType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-morphlayoutcommand.html

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'ptrToCurrentType'.
    """
    #  bool qdesigner_internal::MorphLayoutCommand::canMorph(const
    #      QDesignerFormWindowInterface *formWindow, QWidget *w, int
    #      *ptrToCurrentType)
    ptrToCurrentType = ctypes.c_int()
    given = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal18MorphLayoutCommand8canMorphEPK28QDe'
        'signerFormWindowInterfaceP7QWidgetPi',
        CuteMixin._addressOf(formWindow), CuteMixin._addressOf(w),
        ctypes.addressof(ptrToCurrentType),
    )
    return given, ptrToCurrentType.value

  @staticmethod
  @overload(QDesignerFormEditorInterface, QWidget, int, int)
  @overload(QDesignerFormEditorInterface, NoneType, int, int)
  @overload(NoneType, QWidget, int, int)
  @overload(NoneType, NoneType, int, int)
  def formatDescription(
      core: Optional[QDesignerFormEditorInterface],
      w: Optional[QWidget],
      oldType: int,
      newType: int,
  ) -> str:
    """
    Calls Qt's 'QString
    qdesigner_internal::MorphLayoutCommand::formatDescription(
    QDesignerFormEditorInterface *core, const QWidget *w, int oldType, int
    newType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-morphlayoutcommand.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    oldType : int
      Passed on as it is.

    newType : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString qdesigner_internal::MorphLayoutCommand::formatDescription(
    #      QDesignerFormEditorInterface *core, const QWidget *w, int oldType,
    #      int newType)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal18MorphLayoutCommand17formatDescripti'
        'onEP28QDesignerFormEditorInterfacePK7QWidgetii',
        CuteMixin._addressOf(core), CuteMixin._addressOf(w), oldType,
        newType,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::MorphLayoutCommand'

  #  A C++ qdesigner_internal::MorphLayoutCommand Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_MorphLayoutCommand'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::MorphLayoutCommand, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_breakLayoutCommand = Field()
  m_layoutCommand = Field()
  m_newType = Field()
  m_widgets = Field()
  m_layoutBase = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_breakLayoutCommand.GET
  def _getM_breakLayoutCommand(
      self,
  ) -> Optional[qdesigner_internal.BreakLayoutCommand]:
    """
    Reads Qt's data member 'qdesigner_internal::BreakLayoutCommand *
    qdesigner_internal::MorphLayoutCommand::m_breakLayoutCommand'.
    """
    #  reads the data member BreakLayoutCommand *
    #      qdesigner_internal::MorphLayoutCommand::m_breakLayoutCommand
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18MorphLayoutCommand20m_breakLayout'
        'Command',
    )
    return qdesigner_internal.BreakLayoutCommand._cuteAt(address)

  @m_layoutCommand.GET
  def _getM_layoutCommand(
      self,
  ) -> Optional[qdesigner_internal.LayoutCommand]:
    """
    Reads Qt's data member 'qdesigner_internal::LayoutCommand *
    qdesigner_internal::MorphLayoutCommand::m_layoutCommand'.
    """
    #  reads the data member LayoutCommand *
    #      qdesigner_internal::MorphLayoutCommand::m_layoutCommand
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18MorphLayoutCommand15m_layoutComma'
        'nd',
    )
    return qdesigner_internal.LayoutCommand._cuteAt(address)

  @m_newType.GET
  def _getM_newType(self) -> int:
    """
    Reads Qt's data member 'int
    qdesigner_internal::MorphLayoutCommand::m_newType'.
    """
    #  reads the data member int
    #      qdesigner_internal::MorphLayoutCommand::m_newType
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal18MorphLayoutCommand9m_newType',
    )

  @m_widgets.GET
  def _getM_widgets(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QWidgetList
    qdesigner_internal::MorphLayoutCommand::m_widgets' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::MorphLayoutCommand. It keeps this object alive
    while it is held.
    """
    #  reads the data member QWidgetList
    #      qdesigner_internal::MorphLayoutCommand::m_widgets
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18MorphLayoutCommand9m_widgets',
    )
    from ..QtWidgets import QWidget
    return QList[QWidget]._cuteInside(address, self)

  @m_layoutBase.GET
  def _getM_layoutBase(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget *
    qdesigner_internal::MorphLayoutCommand::m_layoutBase'.
    """
    #  reads the data member QWidget *
    #      qdesigner_internal::MorphLayoutCommand::m_layoutBase
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal18MorphLayoutCommand12m_layoutBase',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_breakLayoutCommand.SET
  def _setM_breakLayoutCommand(
      self,
      value: qdesigner_internal.BreakLayoutCommand,
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::BreakLayoutCommand *
    qdesigner_internal::MorphLayoutCommand::m_breakLayoutCommand'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (qdesigner_internal.BreakLayoutCommand, NoneType)):
      raise TypeException(
          'm_breakLayoutCommand', value, qdesigner_internal.BreakLayoutCommand, NoneType)
    #  writes the data member BreakLayoutCommand *
    #      qdesigner_internal::MorphLayoutCommand::m_breakLayoutCommand
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18MorphLayoutCommand20m_breakLayout'
        'Command',
        self._addressOf(value),
    )

  @m_layoutCommand.SET
  def _setM_layoutCommand(
      self,
      value: qdesigner_internal.LayoutCommand,
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::LayoutCommand *
    qdesigner_internal::MorphLayoutCommand::m_layoutCommand'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (qdesigner_internal.LayoutCommand, NoneType)):
      raise TypeException(
          'm_layoutCommand', value, qdesigner_internal.LayoutCommand, NoneType)
    #  writes the data member LayoutCommand *
    #      qdesigner_internal::MorphLayoutCommand::m_layoutCommand
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18MorphLayoutCommand15m_layoutComma'
        'nd',
        self._addressOf(value),
    )

  @m_newType.SET
  def _setM_newType(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    qdesigner_internal::MorphLayoutCommand::m_newType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_newType', value, int)
    #  writes the data member int
    #      qdesigner_internal::MorphLayoutCommand::m_newType
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18MorphLayoutCommand9m_newType',
        value,
    )

  @m_widgets.SET
  def _setM_widgets(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QWidgetList
    qdesigner_internal::MorphLayoutCommand::m_widgets'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('m_widgets', value, QList[QWidget])
    #  writes the data member QWidgetList
    #      qdesigner_internal::MorphLayoutCommand::m_widgets
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18MorphLayoutCommand9m_widgets',
        self._valueOf(value),
    )

  @m_layoutBase.SET
  def _setM_layoutBase(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget *
    qdesigner_internal::MorphLayoutCommand::m_layoutBase'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('m_layoutBase', value, QWidget, NoneType)
    #  writes the data member QWidget *
    #      qdesigner_internal::MorphLayoutCommand::m_layoutBase
    self.uglySide.call(
        'ritual_set_18qdesigner_internal18MorphLayoutCommand12m_layoutBase',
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

  @overload(QDesignerFormWindowInterface)
  @overload(NoneType)
  def __init__(
      self,
      formWindow: Optional[QDesignerFormWindowInterface],
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::MorphLayoutCommand::MorphLayoutCommand(
    QDesignerFormWindowInterface *formWindow)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-morphlayoutcommand.html

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::MorphLayoutCommand::MorphLayoutCommand(
    #      QDesignerFormWindowInterface *formWindow)
    self._noteCreation(MorphLayoutCommand, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal18MorphLayoutCommandC1EP28QDesignerFo'
        'rmWindowInterface',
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

  @overload(QWidget, int)
  @overload(NoneType, int)
  def init(self, w: Optional[QWidget], newType: int) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::MorphLayoutCommand::init(QWidget *w,
    int newType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-morphlayoutcommand.html#init

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newType : int
      Passed on as it is.
    """
    #  bool qdesigner_internal::MorphLayoutCommand::init(QWidget *w, int
    #      newType)
    return self.uglySide.call(
        'ritual_ZN18qdesigner_internal18MorphLayoutCommand4initEP7QWidgeti',
        self._addressOf(w), newType,
    )

  def redo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::MorphLayoutCommand::redo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-morphlayoutcommand.html#redo
    """
    #  void qdesigner_internal::MorphLayoutCommand::redo()
    ritual = 'ritual_ZN18qdesigner_internal18MorphLayoutCommand4redoEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18qdesigner_internal18MorphLayoutCommand4redoEv'
    self.uglySide.call(ritual)

  def undo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::MorphLayoutCommand::undo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-morphlayoutcommand.html#undo
    """
    #  void qdesigner_internal::MorphLayoutCommand::undo()
    ritual = 'ritual_ZN18qdesigner_internal18MorphLayoutCommand4undoEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18qdesigner_internal18MorphLayoutCommand4undoEv'
    self.uglySide.call(ritual)
