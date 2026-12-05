"""
qdesigner_internal::ManageWidgetCommandHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::ManageWidgetCommandHelper to be private: it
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


class ManageWidgetCommandHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's qdesigner_internal::ManageWidgetCommandHelper: a
  plain Python object standing in front of one C++
  qdesigner_internal::ManageWidgetCommandHelper.

  C++ hands a qdesigner_internal::ManageWidgetCommandHelper around as a copy,
  so every C++ qdesigner_internal::ManageWidgetCommandHelper behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::ManageWidgetCommandHelper that
  has a ritual and that Python can call so far, 4 names in all: 'init',
  'manage', 'unmanage', 'managedChildren'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's
  qdesigner_internal::ManageWidgetCommandHelper that Python can read are
  attributes, 2 in all: 'm_widget', 'm_managedChildren'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::ManageWidgetCommandHelper::
    ~ManageWidgetCommandHelper()': the destructor: Python removes its C++
    qdesigner_internal::ManageWidgetCommandHelper by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ qdesigner_internal::ManageWidgetCommandHelper is created at the
    first use, not by 'qdesigner_internal::ManageWidgetCommandHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qdesigner_internal::ManageWidgetCommandHelper back
    gives a copy the ritual made for Python, in a new cute
    qdesigner_internal::ManageWidgetCommandHelper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::ManageWidgetCommandHelper'

  #  Qt's '~qdesigner_internal::ManageWidgetCommandHelper()'. Naming it makes
  #  this a value class: Python owns every C++
  #  qdesigner_internal::ManageWidgetCommandHelper behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN18qdesigner_internal25ManageWidgetCommandHelperD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::ManageWidgetCommandHelper,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_widget = Field()
  m_managedChildren = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_widget.GET
  def _getM_widget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget *
    qdesigner_internal::ManageWidgetCommandHelper::m_widget'.
    """
    #  reads the data member QWidget *
    #      qdesigner_internal::ManageWidgetCommandHelper::m_widget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal25ManageWidgetCommandHelper8m_widge'
        't',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_managedChildren.GET
  def _getM_managedChildren(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QWidgetList
    qdesigner_internal::ManageWidgetCommandHelper::m_managedChildren' in
    place: what it gives stands for the member itself, and a change made
    through it changes this qdesigner_internal::ManageWidgetCommandHelper. It
    keeps this object alive while it is held.
    """
    #  reads the data member QWidgetList
    #      qdesigner_internal::ManageWidgetCommandHelper::m_managedChildren
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal25ManageWidgetCommandHelper17m_mana'
        'gedChildren',
    )
    from ..QtWidgets import QWidget
    return QList[QWidget]._cuteInside(address, self)

  def managedChildren(self) -> QList[QWidget]:
    """
    Calls Qt's 'const QWidgetList
    &qdesigner_internal::ManageWidgetCommandHelper::managedChildren() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-managewidgetcommandhelper.html

    Returns
    -------

    QList[QWidget]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QWidgetList
    #      &qdesigner_internal::ManageWidgetCommandHelper::managedChildren()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal25ManageWidgetCommandHelper15managed'
        'ChildrenEv',
    )
    from ..QtWidgets import QWidget
    return QList[QWidget]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_widget.SET
  def _setM_widget(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget *
    qdesigner_internal::ManageWidgetCommandHelper::m_widget'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('m_widget', value, QWidget, NoneType)
    #  writes the data member QWidget *
    #      qdesigner_internal::ManageWidgetCommandHelper::m_widget
    self.uglySide.call(
        'ritual_set_18qdesigner_internal25ManageWidgetCommandHelper8m_widge'
        't',
        self._addressOf(value),
    )

  @m_managedChildren.SET
  def _setM_managedChildren(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QWidgetList
    qdesigner_internal::ManageWidgetCommandHelper::m_managedChildren'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('m_managedChildren', value, QList[QWidget])
    #  writes the data member QWidgetList
    #      qdesigner_internal::ManageWidgetCommandHelper::m_managedChildren
    self.uglySide.call(
        'ritual_set_18qdesigner_internal25ManageWidgetCommandHelper17m_mana'
        'gedChildren',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ManageWidgetCommandHelper:
    """
    Gives a new qdesigner_internal::ManageWidgetCommandHelper made by Qt's
    copy constructor: a C++ qdesigner_internal::ManageWidgetCommandHelper of
    its own, which Python owns, holding what this one holds.
    """
    return ManageWidgetCommandHelper(self)

  def __deepcopy__(self, memo: dict) -> ManageWidgetCommandHelper:
    """As '__copy__': C++ copies a qdesigner_internal::ManageWidgetCommandHelper whole."""
    return ManageWidgetCommandHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::ManageWidgetCommandHelper::
    ManageWidgetCommandHelper()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-managewidgetcommandhelper.html
    """
    #  qdesigner_internal::ManageWidgetCommandHelper::
    #      ManageWidgetCommandHelper()
    self._noteCreation(ManageWidgetCommandHelper, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal25ManageWidgetCommandHelperC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ManageWidgetCommandHelper) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::ManageWidgetCommandHelper::
    ManageWidgetCommandHelper(const
    qdesigner_internal::ManageWidgetCommandHelper &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-managewidgetcommandhelper.html

    Parameters
    ----------

    other : ManageWidgetCommandHelper
      Passed on as a value: Qt reads the C++
      qdesigner_internal::ManageWidgetCommandHelper, which stays Python's
      own.
    """
    #  qdesigner_internal::ManageWidgetCommandHelper::
    #      ManageWidgetCommandHelper(const
    #      qdesigner_internal::ManageWidgetCommandHelper &other)
    self._noteCreation(ManageWidgetCommandHelper, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal25ManageWidgetCommandHelperC1ERKS0_',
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

  @overload(QDesignerFormWindowInterface, QWidget)
  @overload(QDesignerFormWindowInterface, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def init(
      self,
      fw: Optional[QDesignerFormWindowInterface],
      widget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ManageWidgetCommandHelper::init(const
    QDesignerFormWindowInterface *fw, QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-managewidgetcommandhelper.html

    Parameters
    ----------

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ManageWidgetCommandHelper::init(const
    #      QDesignerFormWindowInterface *fw, QWidget *widget)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal25ManageWidgetCommandHelper4initEPK28'
        'QDesignerFormWindowInterfaceP7QWidget',
        self._addressOf(fw), self._addressOf(widget),
    )

  @overload(QWidget, QList[QWidget])
  @overload(NoneType, QList[QWidget])
  def init(
      self,
      widget: Optional[QWidget],
      managedChildren: QList[QWidget],
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ManageWidgetCommandHelper::init(QWidget *widget,
    const QWidgetList &managedChildren)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-managewidgetcommandhelper.html

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    managedChildren : QList[QWidget]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void qdesigner_internal::ManageWidgetCommandHelper::init(QWidget
    #      *widget, const QWidgetList &managedChildren)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal25ManageWidgetCommandHelper4initEP7QW'
        'idgetRK5QListIS2_E',
        self._addressOf(widget), self._valueOf(managedChildren),
    )

  @overload(QDesignerFormWindowInterface)
  @overload(NoneType)
  def manage(self, fw: Optional[QDesignerFormWindowInterface]) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ManageWidgetCommandHelper::manage(
    QDesignerFormWindowInterface *fw)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-managewidgetcommandhelper.html

    Parameters
    ----------

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ManageWidgetCommandHelper::manage(
    #      QDesignerFormWindowInterface *fw)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal25ManageWidgetCommandHelper6manageEP2'
        '8QDesignerFormWindowInterface',
        self._addressOf(fw),
    )

  @overload(QDesignerFormWindowInterface)
  @overload(NoneType)
  def unmanage(self, fw: Optional[QDesignerFormWindowInterface]) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ManageWidgetCommandHelper::unmanage(
    QDesignerFormWindowInterface *fw)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-managewidgetcommandhelper.html

    Parameters
    ----------

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ManageWidgetCommandHelper::unmanage(
    #      QDesignerFormWindowInterface *fw)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal25ManageWidgetCommandHelper8unmanageE'
        'P28QDesignerFormWindowInterface',
        self._addressOf(fw),
    )
