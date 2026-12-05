"""
qdesigner_internal::MorphMenu binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/morphmenu_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means qdesigner_internal::MorphMenu to be private: it declares the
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
  from ..QtWidgets import QMenu, QWidget
  from . import QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAction = WAIT['QAction']
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QMenu = WAIT['QMenu']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MorphMenu(QObject):
  """
  The cute side of Qt's qdesigner_internal::MorphMenu: a plain Python object
  standing in front of one C++ qdesigner_internal::MorphMenu.

  It is built on the cute 'QObject', as Qt's qdesigner_internal::MorphMenu is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::MorphMenu that has a ritual and
  that Python can call so far, 5 names in all: 'metaObject', 'tr',
  'populate', 'slotMorph', 'populateMenu'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's qdesigner_internal::MorphMenu
  that Python can read are attributes, 4 in all: 'm_subMenuAction', 'm_menu',
  'm_widget', 'm_formWindow'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *qdesigner_internal::MorphMenu::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int qdesigner_internal::MorphMenu::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  6 of the 15 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ qdesigner_internal::MorphMenu is created at the first use, not by
    'qdesigner_internal::MorphMenu(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::MorphMenu.
  - Qt tells when it has removed the C++ qdesigner_internal::MorphMenu. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString qdesigner_internal::MorphMenu::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-morphmenu.html#tr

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
    #  QString qdesigner_internal::MorphMenu::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtDesigner', 'ritual_ZN18qdesigner_internal9MorphMenu2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::MorphMenu'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::MorphMenu, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_subMenuAction = Field()
  m_menu = Field()
  m_widget = Field()
  m_formWindow = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_subMenuAction.GET
  def _getM_subMenuAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::MorphMenu::m_subMenuAction'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::MorphMenu::m_subMenuAction
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal9MorphMenu15m_subMenuAction',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_menu.GET
  def _getM_menu(self) -> Optional[QMenu]:
    """
    Reads Qt's data member 'QMenu * qdesigner_internal::MorphMenu::m_menu'.
    """
    #  reads the data member QMenu * qdesigner_internal::MorphMenu::m_menu
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal9MorphMenu6m_menu',
    )
    from ..QtWidgets import QMenu
    return QMenu._cuteAt(address)

  @m_widget.GET
  def _getM_widget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget *
    qdesigner_internal::MorphMenu::m_widget'.
    """
    #  reads the data member QWidget *
    #      qdesigner_internal::MorphMenu::m_widget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal9MorphMenu8m_widget',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @m_formWindow.GET
  def _getM_formWindow(self) -> Optional[QDesignerFormWindowInterface]:
    """
    Reads Qt's data member 'QDesignerFormWindowInterface *
    qdesigner_internal::MorphMenu::m_formWindow'.
    """
    #  reads the data member QDesignerFormWindowInterface *
    #      qdesigner_internal::MorphMenu::m_formWindow
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal9MorphMenu12m_formWindow',
    )
    from . import QDesignerFormWindowInterface
    return QDesignerFormWindowInterface._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *qdesigner_internal::MorphMenu::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-morphmenu.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *qdesigner_internal::MorphMenu::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal9MorphMenu10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_subMenuAction.SET
  def _setM_subMenuAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::MorphMenu::m_subMenuAction'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_subMenuAction', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::MorphMenu::m_subMenuAction
    self.uglySide.call(
        'ritual_set_18qdesigner_internal9MorphMenu15m_subMenuAction',
        self._addressOf(value),
    )

  @m_menu.SET
  def _setM_menu(self, value: QMenu) -> None:
    """
    Writes Qt's data member 'QMenu * qdesigner_internal::MorphMenu::m_menu'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QMenu
    if not isinstance(value, (QMenu, NoneType)):
      raise TypeException('m_menu', value, QMenu, NoneType)
    #  writes the data member QMenu * qdesigner_internal::MorphMenu::m_menu
    self.uglySide.call(
        'ritual_set_18qdesigner_internal9MorphMenu6m_menu',
        self._addressOf(value),
    )

  @m_widget.SET
  def _setM_widget(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget *
    qdesigner_internal::MorphMenu::m_widget'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('m_widget', value, QWidget, NoneType)
    #  writes the data member QWidget *
    #      qdesigner_internal::MorphMenu::m_widget
    self.uglySide.call(
        'ritual_set_18qdesigner_internal9MorphMenu8m_widget',
        self._addressOf(value),
    )

  @m_formWindow.SET
  def _setM_formWindow(self, value: QDesignerFormWindowInterface) -> None:
    """
    Writes Qt's data member 'QDesignerFormWindowInterface *
    qdesigner_internal::MorphMenu::m_formWindow'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QDesignerFormWindowInterface
    if not isinstance(value, (QDesignerFormWindowInterface, NoneType)):
      raise TypeException(
          'm_formWindow', value, QDesignerFormWindowInterface, NoneType)
    #  writes the data member QDesignerFormWindowInterface *
    #      qdesigner_internal::MorphMenu::m_formWindow
    self.uglySide.call(
        'ritual_set_18qdesigner_internal9MorphMenu12m_formWindow',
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::MorphMenu::MorphMenu(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-morphmenu.html#MorphMenu

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  qdesigner_internal::MorphMenu::MorphMenu(QObject *parent)
    self._noteCreation(MorphMenu, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN18qdesigner_internal9MorphMenuC1EP7QObject',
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
      al: QList[QAction],
  ) -> QList[QAction]:
    """
    Calls Qt's 'void qdesigner_internal::MorphMenu::populate(QWidget *w,
    QDesignerFormWindowInterface *fw, ActionList &al)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-morphmenu.html#populate

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    al : QList[QAction]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QList[QAction]
      What Qt left in 'al', in that order.
    """
    #  void qdesigner_internal::MorphMenu::populate(QWidget *w,
    #      QDesignerFormWindowInterface *fw, ActionList &al)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal9MorphMenu8populateEP7QWidgetP28QDesi'
        'gnerFormWindowInterfaceR5QListIP7QActionE',
        self._addressOf(w), self._addressOf(fw), self._valueOf(al),
    )
    return al

  @overload(QWidget, QDesignerFormWindowInterface, QMenu)
  @overload(QWidget, NoneType, QMenu)
  @overload(NoneType, QDesignerFormWindowInterface, QMenu)
  @overload(NoneType, NoneType, QMenu)
  def populate(
      self,
      w: Optional[QWidget],
      fw: Optional[QDesignerFormWindowInterface],
      m: QMenu,
  ) -> None:
    """
    Calls Qt's 'void qdesigner_internal::MorphMenu::populate(QWidget *w,
    QDesignerFormWindowInterface *fw, QMenu &m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-morphmenu.html#populate

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    m : QMenu
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void qdesigner_internal::MorphMenu::populate(QWidget *w,
    #      QDesignerFormWindowInterface *fw, QMenu &m)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal9MorphMenu8populateEP7QWidgetP28QDesi'
        'gnerFormWindowInterfaceR5QMenu',
        self._addressOf(w), self._addressOf(fw), self._addressOf(m),
    )

  @overload(str)
  def slotMorph(self, newClassName: str) -> None:
    """
    Calls Qt's 'void qdesigner_internal::MorphMenu::slotMorph(const QString
    &newClassName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-morphmenu.html#slotMorph

    Parameters
    ----------

    newClassName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::MorphMenu::slotMorph(const QString
    #      &newClassName)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal9MorphMenu9slotMorphERK7QString',
        newClassName,
    )

  @overload(QWidget, QDesignerFormWindowInterface)
  @overload(QWidget, NoneType)
  @overload(NoneType, QDesignerFormWindowInterface)
  @overload(NoneType, NoneType)
  def populateMenu(
      self,
      w: Optional[QWidget],
      fw: Optional[QDesignerFormWindowInterface],
  ) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::MorphMenu::populateMenu(QWidget *w,
    QDesignerFormWindowInterface *fw)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-morphmenu.html#populateMenu

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool qdesigner_internal::MorphMenu::populateMenu(QWidget *w,
    #      QDesignerFormWindowInterface *fw)
    return self.uglySide.call(
        'ritual_ZN18qdesigner_internal9MorphMenu12populateMenuEP7QWidgetP28'
        'QDesignerFormWindowInterface',
        self._addressOf(w), self._addressOf(fw),
    )
