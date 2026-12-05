"""
qdesigner_internal::FormBuilderClipboard binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qsimpleresource_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::FormBuilderClipboard to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FormBuilderClipboard(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's qdesigner_internal::FormBuilderClipboard: a plain
  Python object standing in front of one C++
  qdesigner_internal::FormBuilderClipboard.

  C++ hands a qdesigner_internal::FormBuilderClipboard around as a copy, so
  every C++ qdesigner_internal::FormBuilderClipboard behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::FormBuilderClipboard that has a
  ritual and that Python can call so far, 1 name in all: 'empty'. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  qdesigner_internal::FormBuilderClipboard that Python can read are
  attributes, 2 in all: 'm_widgets', 'm_actions'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::FormBuilderClipboard::~FormBuilderClipboard()':
    the destructor: Python removes its C++
    qdesigner_internal::FormBuilderClipboard by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ qdesigner_internal::FormBuilderClipboard is created at the first
    use, not by 'qdesigner_internal::FormBuilderClipboard(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qdesigner_internal::FormBuilderClipboard back gives a
    copy the ritual made for Python, in a new cute
    qdesigner_internal::FormBuilderClipboard.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::FormBuilderClipboard'

  #  What C++ makes a qdesigner_internal::FormBuilderClipboard of, unasked,
  #  where a qdesigner_internal::FormBuilderClipboard is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a qdesigner_internal::FormBuilderClipboard is
  #  taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QWidget',)

  #  Qt's '~qdesigner_internal::FormBuilderClipboard()'. Naming it makes this
  #  a value class: Python owns every C++
  #  qdesigner_internal::FormBuilderClipboard behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN18qdesigner_internal20FormBuilderClipboardD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::FormBuilderClipboard, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_widgets = Field()
  m_actions = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_widgets.GET
  def _getM_widgets(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QWidgetList
    qdesigner_internal::FormBuilderClipboard::m_widgets' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::FormBuilderClipboard. It keeps this object alive
    while it is held.
    """
    #  reads the data member QWidgetList
    #      qdesigner_internal::FormBuilderClipboard::m_widgets
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal20FormBuilderClipboard9m_widgets',
    )
    from ..QtWidgets import QWidget
    return QList[QWidget]._cuteInside(address, self)

  @m_actions.GET
  def _getM_actions(self) -> QList[QAction]:
    """
    Reads Qt's data member
    'qdesigner_internal::FormBuilderClipboard::ActionList
    qdesigner_internal::FormBuilderClipboard::m_actions' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::FormBuilderClipboard. It keeps this object alive
    while it is held.
    """
    #  reads the data member ActionList
    #      qdesigner_internal::FormBuilderClipboard::m_actions
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal20FormBuilderClipboard9m_actions',
    )
    from ..QtGui import QAction
    return QList[QAction]._cuteInside(address, self)

  def empty(self) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::FormBuilderClipboard::empty()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-formbuilderclipboard.html#empty
    """
    #  bool qdesigner_internal::FormBuilderClipboard::empty() const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal20FormBuilderClipboard5emptyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_widgets.SET
  def _setM_widgets(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QWidgetList
    qdesigner_internal::FormBuilderClipboard::m_widgets'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('m_widgets', value, QList[QWidget])
    #  writes the data member QWidgetList
    #      qdesigner_internal::FormBuilderClipboard::m_widgets
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20FormBuilderClipboard9m_widgets',
        self._valueOf(value),
    )

  @m_actions.SET
  def _setM_actions(self, value: QList[QAction]) -> None:
    """
    Writes Qt's data member
    'qdesigner_internal::FormBuilderClipboard::ActionList
    qdesigner_internal::FormBuilderClipboard::m_actions'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if isinstance(value, (list, tuple)):
      value = QList[QAction](value)
    if not isinstance(value, QList[QAction]):
      raise TypeException('m_actions', value, QList[QAction])
    #  writes the data member ActionList
    #      qdesigner_internal::FormBuilderClipboard::m_actions
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20FormBuilderClipboard9m_actions',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FormBuilderClipboard:
    """
    Gives a new qdesigner_internal::FormBuilderClipboard made by Qt's copy
    constructor: a C++ qdesigner_internal::FormBuilderClipboard of its own,
    which Python owns, holding what this one holds.
    """
    return FormBuilderClipboard(self)

  def __deepcopy__(self, memo: dict) -> FormBuilderClipboard:
    """As '__copy__': C++ copies a qdesigner_internal::FormBuilderClipboard whole."""
    return FormBuilderClipboard(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::FormBuilderClipboard::FormBuilderClipboard()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-formbuilderclipboard.html
    """
    #  qdesigner_internal::FormBuilderClipboard::FormBuilderClipboard()
    self._noteCreation(FormBuilderClipboard, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20FormBuilderClipboardC1Ev',
    ))

  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, w: Optional[QWidget]) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::FormBuilderClipboard::FormBuilderClipboard(QWidget
    *w)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-formbuilderclipboard.html

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::FormBuilderClipboard::FormBuilderClipboard(QWidget
    #      *w)
    self._noteCreation(FormBuilderClipboard, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20FormBuilderClipboardC1EP7QWidget',
        self._addressOf(w),
    ))

  @overload(THIS)
  def __init__(self, other: FormBuilderClipboard) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::FormBuilderClipboard::FormBuilderClipboard(const
    qdesigner_internal::FormBuilderClipboard &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-formbuilderclipboard.html

    Parameters
    ----------

    other : FormBuilderClipboard
      Passed on as a value: Qt reads the C++
      qdesigner_internal::FormBuilderClipboard, which stays Python's own.
    """
    #  qdesigner_internal::FormBuilderClipboard::FormBuilderClipboard(const
    #      qdesigner_internal::FormBuilderClipboard &other)
    self._noteCreation(FormBuilderClipboard, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20FormBuilderClipboardC1ERKS0_',
        self._valueOf(other),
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
