"""
qdesigner_internal::SimplifyLayoutCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::SimplifyLayoutCommand to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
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


class SimplifyLayoutCommand(qdesigner_internal.QDesignerFormWindowCommand):
  """
  The cute side of Qt's qdesigner_internal::SimplifyLayoutCommand: a plain
  Python object standing in front of one C++
  qdesigner_internal::SimplifyLayoutCommand.

  It is built on the cute 'qdesigner_internal::QDesignerFormWindowCommand',
  as Qt's qdesigner_internal::SimplifyLayoutCommand is built on Qt's
  qdesigner_internal::QDesignerFormWindowCommand, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::SimplifyLayoutCommand that has a
  ritual and that Python can call so far, 4 names in all: 'init',
  'canSimplify', 'redo', 'undo'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's
  qdesigner_internal::SimplifyLayoutCommand that Python can read are
  attributes, 4 in all: 'm_area', 'm_layoutBase', 'm_layoutHelper',
  'm_layoutSimplified'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'qdesigner_internal::SimplifyLayoutCommand::~SimplifyLayoutCommand()':
    the destructor: Python never removes a C++
    qdesigner_internal::SimplifyLayoutCommand.

  What to expect
  --------------

  - The C++ qdesigner_internal::SimplifyLayoutCommand is created at the first
    use, not by 'qdesigner_internal::SimplifyLayoutCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::SimplifyLayoutCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QDesignerFormEditorInterface, QWidget)
  @overload(QDesignerFormEditorInterface, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def canSimplify(
      core: Optional[QDesignerFormEditorInterface],
      w: Optional[QWidget],
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool qdesigner_internal::SimplifyLayoutCommand::canSimplify(
    QDesignerFormEditorInterface *core, const QWidget *w, int *layoutType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-simplifylayoutcommand.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'layoutType'.
    """
    #  bool qdesigner_internal::SimplifyLayoutCommand::canSimplify(
    #      QDesignerFormEditorInterface *core, const QWidget *w, int
    #      *layoutType)
    layoutType = ctypes.c_int()
    given = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal21SimplifyLayoutCommand11canSimplifyE'
        'P28QDesignerFormEditorInterfacePK7QWidgetPi',
        CuteMixin._addressOf(core), CuteMixin._addressOf(w),
        ctypes.addressof(layoutType),
    )
    return given, layoutType.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::SimplifyLayoutCommand'

  #  A C++ qdesigner_internal::SimplifyLayoutCommand Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_SimplifyLayoutCommand'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::SimplifyLayoutCommand, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_area = Field()
  m_layoutBase = Field()
  m_layoutHelper = Field()
  m_layoutSimplified = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_area.GET
  def _getM_area(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    qdesigner_internal::SimplifyLayoutCommand::m_area'.
    """
    #  reads the data member const QRect
    #      qdesigner_internal::SimplifyLayoutCommand::m_area
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21SimplifyLayoutCommand6m_area',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @m_layoutBase.GET
  def _getM_layoutBase(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget *
    qdesigner_internal::SimplifyLayoutCommand::m_layoutBase'.
    """
    #  reads the data member QWidget *
    #      qdesigner_internal::SimplifyLayoutCommand::m_layoutBase
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21SimplifyLayoutCommand12m_layoutBa'
        'se',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_layoutHelper.GET
  def _getM_layoutHelper(self) -> Optional[qdesigner_internal.LayoutHelper]:
    """
    Reads Qt's data member 'qdesigner_internal::LayoutHelper *
    qdesigner_internal::SimplifyLayoutCommand::m_layoutHelper'.
    """
    #  reads the data member LayoutHelper *
    #      qdesigner_internal::SimplifyLayoutCommand::m_layoutHelper
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21SimplifyLayoutCommand14m_layoutHe'
        'lper',
    )
    return qdesigner_internal.LayoutHelper._cuteAt(address)

  @m_layoutSimplified.GET
  def _getM_layoutSimplified(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::SimplifyLayoutCommand::m_layoutSimplified'.
    """
    #  reads the data member bool
    #      qdesigner_internal::SimplifyLayoutCommand::m_layoutSimplified
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal21SimplifyLayoutCommand18m_layoutSi'
        'mplified',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layoutBase.SET
  def _setM_layoutBase(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget *
    qdesigner_internal::SimplifyLayoutCommand::m_layoutBase'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('m_layoutBase', value, QWidget, NoneType)
    #  writes the data member QWidget *
    #      qdesigner_internal::SimplifyLayoutCommand::m_layoutBase
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21SimplifyLayoutCommand12m_layoutBa'
        'se',
        self._addressOf(value),
    )

  @m_layoutHelper.SET
  def _setM_layoutHelper(
      self,
      value: qdesigner_internal.LayoutHelper,
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::LayoutHelper *
    qdesigner_internal::SimplifyLayoutCommand::m_layoutHelper'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (qdesigner_internal.LayoutHelper, NoneType)):
      raise TypeException(
          'm_layoutHelper', value, qdesigner_internal.LayoutHelper, NoneType)
    #  writes the data member LayoutHelper *
    #      qdesigner_internal::SimplifyLayoutCommand::m_layoutHelper
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21SimplifyLayoutCommand14m_layoutHe'
        'lper',
        self._addressOf(value),
    )

  @m_layoutSimplified.SET
  def _setM_layoutSimplified(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::SimplifyLayoutCommand::m_layoutSimplified'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_layoutSimplified', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::SimplifyLayoutCommand::m_layoutSimplified
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21SimplifyLayoutCommand18m_layoutSi'
        'mplified',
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
    'qdesigner_internal::SimplifyLayoutCommand::SimplifyLayoutCommand(
    QDesignerFormWindowInterface *formWindow)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-simplifylayoutcommand.html

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::SimplifyLayoutCommand::SimplifyLayoutCommand(
    #      QDesignerFormWindowInterface *formWindow)
    self._noteCreation(SimplifyLayoutCommand, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal21SimplifyLayoutCommandC1EP28QDesigne'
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

  @overload(QWidget)
  @overload(NoneType)
  def init(self, layoutBase: Optional[QWidget]) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::SimplifyLayoutCommand::init(QWidget
    *layoutBase)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-simplifylayoutcommand.html#init

    Parameters
    ----------

    layoutBase : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool qdesigner_internal::SimplifyLayoutCommand::init(QWidget
    #      *layoutBase)
    return self.uglySide.call(
        'ritual_ZN18qdesigner_internal21SimplifyLayoutCommand4initEP7QWidge'
        't',
        self._addressOf(layoutBase),
    )

  def redo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::SimplifyLayoutCommand::redo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-simplifylayoutcommand.html#redo
    """
    #  void qdesigner_internal::SimplifyLayoutCommand::redo()
    ritual = 'ritual_ZN18qdesigner_internal21SimplifyLayoutCommand4redoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal21SimplifyLayoutCommand4redoEv')
    self.uglySide.call(ritual)

  def undo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::SimplifyLayoutCommand::undo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-simplifylayoutcommand.html#undo
    """
    #  void qdesigner_internal::SimplifyLayoutCommand::undo()
    ritual = 'ritual_ZN18qdesigner_internal21SimplifyLayoutCommand4undoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal21SimplifyLayoutCommand4undoEv')
    self.uglySide.call(ritual)
