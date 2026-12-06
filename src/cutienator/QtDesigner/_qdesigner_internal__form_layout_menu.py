"""
qdesigner_internal::FormLayoutMenu binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/formlayoutmenu_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::FormLayoutMenu to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QAction
  from ..QtWidgets import QWidget
  from . import QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAction = WAIT['QAction']
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FormLayoutMenu(QObject):
  """
  The cute side of Qt's qdesigner_internal::FormLayoutMenu: a plain Python
  object standing in front of one C++ qdesigner_internal::FormLayoutMenu.

  It is built on the cute 'QObject', as Qt's
  qdesigner_internal::FormLayoutMenu is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::FormLayoutMenu that has a ritual
  and that Python can call so far, 5 names in all: 'metaObject', 'tr',
  'populate', 'preferredEditAction', 'slotAddRow'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  qdesigner_internal::FormLayoutMenu that Python can read are attributes, 4
  in all: 'm_separator1', 'm_populateFormAction', 'm_separator2', 'm_widget';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *qdesigner_internal::FormLayoutMenu::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    qdesigner_internal::FormLayoutMenu::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'writes the data member QPointer<QWidget>
    qdesigner_internal::FormLayoutMenu::m_widget': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  6 of the 14 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ qdesigner_internal::FormLayoutMenu is created at the first use,
    not by 'qdesigner_internal::FormLayoutMenu(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::FormLayoutMenu.
  - Qt tells when it has removed the C++ qdesigner_internal::FormLayoutMenu.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString qdesigner_internal::FormLayoutMenu::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-formlayoutmenu.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString qdesigner_internal::FormLayoutMenu::tr(const char *s, const
    #      char *c, int n)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal14FormLayoutMenu2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::FormLayoutMenu'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::FormLayoutMenu, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_separator1 = Field()
  m_populateFormAction = Field()
  m_separator2 = Field()
  m_widget = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_separator1.GET
  def _getM_separator1(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::FormLayoutMenu::m_separator1'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::FormLayoutMenu::m_separator1
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal14FormLayoutMenu12m_separator1',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_populateFormAction.GET
  def _getM_populateFormAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::FormLayoutMenu::m_populateFormAction'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::FormLayoutMenu::m_populateFormAction
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal14FormLayoutMenu20m_populateFormAct'
        'ion',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_separator2.GET
  def _getM_separator2(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::FormLayoutMenu::m_separator2'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::FormLayoutMenu::m_separator2
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal14FormLayoutMenu12m_separator2',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_widget.GET
  def _getM_widget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    qdesigner_internal::FormLayoutMenu::m_widget'.
    """
    #  reads the data member QPointer<QWidget>
    #      qdesigner_internal::FormLayoutMenu::m_widget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal14FormLayoutMenu8m_widget',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *qdesigner_internal::FormLayoutMenu::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-formlayoutmenu.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *qdesigner_internal::FormLayoutMenu::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal14FormLayoutMenu10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_separator1.SET
  def _setM_separator1(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::FormLayoutMenu::m_separator1'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_separator1', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::FormLayoutMenu::m_separator1
    self.uglySide.call(
        'ritual_set_18qdesigner_internal14FormLayoutMenu12m_separator1',
        self._addressOf(value),
    )

  @m_populateFormAction.SET
  def _setM_populateFormAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::FormLayoutMenu::m_populateFormAction'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_populateFormAction', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::FormLayoutMenu::m_populateFormAction
    self.uglySide.call(
        'ritual_set_18qdesigner_internal14FormLayoutMenu20m_populateFormAct'
        'ion',
        self._addressOf(value),
    )

  @m_separator2.SET
  def _setM_separator2(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::FormLayoutMenu::m_separator2'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_separator2', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::FormLayoutMenu::m_separator2
    self.uglySide.call(
        'ritual_set_18qdesigner_internal14FormLayoutMenu12m_separator2',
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

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::FormLayoutMenu::FormLayoutMenu(QObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-formlayoutmenu.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::FormLayoutMenu::FormLayoutMenu(QObject *parent)
    self._noteCreation(FormLayoutMenu, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal14FormLayoutMenuC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(QWidget, QDesignerFormWindowInterface, QList[QAction])
  @overload(QWidget, NoneType, QList[QAction])
  @overload(NoneType, QDesignerFormWindowInterface, QList[QAction])
  @overload(NoneType, NoneType, QList[QAction])
  def populate(
      self,
      w: Optional[QWidget],
      fw: Optional[QDesignerFormWindowInterface],
      actions: QList[QAction],
  ) -> QList[QAction]:
    """
    Calls Qt's 'void qdesigner_internal::FormLayoutMenu::populate(QWidget *w,
    QDesignerFormWindowInterface *fw, ActionList &actions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-formlayoutmenu.html#populate

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    actions : QList[QAction]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QList[QAction]
      What Qt left in 'actions', in that order.
    """
    #  void qdesigner_internal::FormLayoutMenu::populate(QWidget *w,
    #      QDesignerFormWindowInterface *fw, ActionList &actions)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal14FormLayoutMenu8populateEP7QWidgetP2'
        '8QDesignerFormWindowInterfaceR5QListIP7QActionE',
        self._addressOf(w), self._addressOf(fw), self._valueOf(actions),
    )
    return actions

  @overload(QWidget, QDesignerFormWindowInterface)
  @overload(QWidget, NoneType)
  @overload(NoneType, QDesignerFormWindowInterface)
  @overload(NoneType, NoneType)
  def preferredEditAction(
      self,
      w: Optional[QWidget],
      fw: Optional[QDesignerFormWindowInterface],
  ) -> Optional[QAction]:
    """
    Calls Qt's 'QAction
    *qdesigner_internal::FormLayoutMenu::preferredEditAction(QWidget *w,
    QDesignerFormWindowInterface *fw)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-formlayoutmenu.html

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction
    #      *qdesigner_internal::FormLayoutMenu::preferredEditAction(QWidget
    #      *w, QDesignerFormWindowInterface *fw)
    address = self.uglySide.call(
        'ritual_ZN18qdesigner_internal14FormLayoutMenu19preferredEditAction'
        'EP7QWidgetP28QDesignerFormWindowInterface',
        self._addressOf(w), self._addressOf(fw),
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  def slotAddRow(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::FormLayoutMenu::slotAddRow()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-formlayoutmenu.html#slotAddRow
    """
    #  void qdesigner_internal::FormLayoutMenu::slotAddRow()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal14FormLayoutMenu10slotAddRowEv',
    )
