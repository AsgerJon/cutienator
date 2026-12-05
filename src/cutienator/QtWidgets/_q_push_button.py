"""
QPushButton binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qpushbutton.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QAbstractButton, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QMetaObject, QPoint, QSize
  from ..QtGui import QFocusEvent, QIcon, QKeyEvent, QMouseEvent, QPaintEvent
  from . import QMenu, QPushButtonPrivate, QStyleOptionButton
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QFocusEvent = WAIT['QFocusEvent']
  QIcon = WAIT['QIcon']
  QKeyEvent = WAIT['QKeyEvent']
  QMenu = WAIT['QMenu']
  QMouseEvent = WAIT['QMouseEvent']
  QPaintEvent = WAIT['QPaintEvent']
  QPoint = WAIT['QPoint']
  QPushButtonPrivate = WAIT['QPushButtonPrivate']
  QStyleOptionButton = WAIT['QStyleOptionButton']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPushButton(QAbstractButton):
  """
  The cute side of Qt's QPushButton: a plain Python object standing in front
  of one C++ QPushButton.

  It is built on the cute 'QAbstractButton', as Qt's QPushButton is built on
  Qt's QAbstractButton, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPushButton that has a ritual and that Python can
  call so far, 22 names in all: 'metaObject', 'tr', 'sizeHint',
  'minimumSizeHint', 'autoDefault', 'setAutoDefault', 'isDefault',
  'setDefault', 'setMenu', 'menu', 'setFlat', 'isFlat', 'showMenu', 'event',
  'paintEvent', 'keyPressEvent', 'focusInEvent', 'focusOutEvent',
  'mouseMoveEvent', 'initStyleOption', 'hitButton', 'd_func'. It can be made
  from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPushButton::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QPushButton::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QPushButton::~QPushButton()': the destructor: Python never removes
    a C++ QPushButton.
  - Qt's 'const QPushButtonPrivate *QPushButton::d_func() const': takes in
    Python what 'QPushButtonPrivate *QPushButton::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 34 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QPushButton is created at the first use, not by
    'QPushButton(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPushButton.
  - Qt tells when it has removed the C++ QPushButton. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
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
    Calls Qt's 'QString QPushButton::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#tr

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
    #  QString QPushButton::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QPushButton2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPushButton'

  #  What C++ makes a QPushButton of, unasked, where a QPushButton is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QPushButton is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QPushButtonPrivate',)

  #  A C++ QPushButton Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPushButton'

  #  The functions Qt calls itself that QPushButton is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'initStyleOption': (
          ('_ZNK11QPushButton15initStyleOptionEP18QStyleOptionButton',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QStyleOptionButton'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPushButton::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPushButton::metaObject() const
    address = self.uglySide.call('ritual_ZNK11QPushButton10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QPushButton::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QPushButton::sizeHint() const
    ritual = 'ritual_ZNK11QPushButton8sizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QPushButton8sizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def minimumSizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QPushButton::minimumSizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#minimumSizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QPushButton::minimumSizeHint() const
    ritual = 'ritual_ZNK11QPushButton15minimumSizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QPushButton15minimumSizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def autoDefault(self) -> bool:
    """
    Calls Qt's 'bool QPushButton::autoDefault() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#autoDefault
    """
    #  bool QPushButton::autoDefault() const
    return self.uglySide.call('ritual_ZNK11QPushButton11autoDefaultEv')

  def isDefault(self) -> bool:
    """
    Calls Qt's 'bool QPushButton::isDefault() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#isDefault
    """
    #  bool QPushButton::isDefault() const
    return self.uglySide.call('ritual_ZNK11QPushButton9isDefaultEv')

  def menu(self) -> Optional[QMenu]:
    """
    Calls Qt's 'QMenu *QPushButton::menu() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#menu

    Returns
    -------

    Optional[QMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMenu *QPushButton::menu() const
    address = self.uglySide.call('ritual_ZNK11QPushButton4menuEv')
    from . import QMenu
    return QMenu._cuteAt(address)

  def isFlat(self) -> bool:
    """
    Calls Qt's 'bool QPushButton::isFlat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#isFlat
    """
    #  bool QPushButton::isFlat() const
    return self.uglySide.call('ritual_ZNK11QPushButton6isFlatEv')

  @overload(QPoint)
  def hitButton(self, pos: QPoint) -> bool:
    """
    Calls Qt's 'bool QPushButton::hitButton(const QPoint &pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#hitButton

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  bool QPushButton::hitButton(const QPoint &pos) const
    ritual = 'ritual_ZNK11QPushButton9hitButtonERK6QPoint'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QPushButton9hitButtonERK6QPoint'
    return self.uglySide.call(ritual, self._valueOf(pos))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setAutoDefault(self, enable: bool) -> None:
    """
    Calls Qt's 'void QPushButton::setAutoDefault(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#setAutoDefault

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QPushButton::setAutoDefault(bool a0)
    self.uglySide.call('ritual_ZN11QPushButton14setAutoDefaultEb', enable)

  @overload(bool)
  def setDefault(self, enable: bool) -> None:
    """
    Calls Qt's 'void QPushButton::setDefault(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#setDefault

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QPushButton::setDefault(bool a0)
    self.uglySide.call('ritual_ZN11QPushButton10setDefaultEb', enable)

  @overload(QMenu)
  @overload(NoneType)
  def setMenu(self, menu: Optional[QMenu]) -> None:
    """
    Calls Qt's 'void QPushButton::setMenu(QMenu *menu)'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#setMenu

    Parameters
    ----------

    menu : Optional[QMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPushButton::setMenu(QMenu *menu)
    self.uglySide.call(
        'ritual_ZN11QPushButton7setMenuEP5QMenu', self._addressOf(menu),
    )

  @overload(bool)
  def setFlat(self, flat: bool) -> None:
    """
    Calls Qt's 'void QPushButton::setFlat(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#setFlat

    Parameters
    ----------

    flat : bool
      Passed on as it is.
    """
    #  void QPushButton::setFlat(bool a0)
    self.uglySide.call('ritual_ZN11QPushButton7setFlatEb', flat)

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
  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """
    Notes what was given, for Qt's 'QPushButton::QPushButton(QWidget
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#QPushButton

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QPushButton::QPushButton(QWidget *parent)
    self._noteCreation(QPushButton, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QPushButtonC1EP7QWidget',
        self._addressOf(parent),
    ))

  @overload(str)
  @overload(str, QWidget)
  @overload(str, NoneType)
  def __init__(self, text: str, parent: Optional[QWidget] = None) -> None:
    """
    Notes what was given, for Qt's 'QPushButton::QPushButton(const QString
    &text, QWidget *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#QPushButton

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QPushButton::QPushButton(const QString &text, QWidget *parent)
    self._noteCreation(QPushButton, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QPushButtonC1ERK7QStringP7QWidget',
        text, self._addressOf(parent),
    ))

  @overload(QIcon, str)
  @overload(QIcon, str, QWidget)
  @overload(QIcon, str, NoneType)
  def __init__(
      self,
      icon: QIcon,
      text: str,
      parent: Optional[QWidget] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QPushButton::QPushButton(const QIcon
    &icon, const QString &text, QWidget *parent)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#QPushButton

    Parameters
    ----------

    icon : QIcon
      Passed on as a value: Qt reads the C++ QIcon, which stays Python's own.

    text : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QPushButton::QPushButton(const QIcon &icon, const QString &text,
    #      QWidget *parent)
    self._noteCreation(QPushButton, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QPushButtonC1ERK5QIconRK7QStringP7QWidget',
        self._valueOf(icon), text, self._addressOf(parent),
    ))

  @overload(QPushButtonPrivate)
  @overload(QPushButtonPrivate, QWidget)
  @overload(QPushButtonPrivate, NoneType)
  def __init__(
      self,
      dd: QPushButtonPrivate,
      parent: Optional[QWidget] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QPushButton::QPushButton(QPushButtonPrivate &dd, QWidget *parent)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#QPushButton

    Parameters
    ----------

    dd : QPushButtonPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QPushButton::QPushButton(QPushButtonPrivate &dd, QWidget *parent)
    self._noteCreation(QPushButton, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QPushButtonC1ER18QPushButtonPrivateP7QWidget',
        self._addressOf(dd), self._addressOf(parent),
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

  def showMenu(self) -> None:
    """
    Calls Qt's 'void QPushButton::showMenu()'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#showMenu
    """
    #  void QPushButton::showMenu()
    self.uglySide.call('ritual_ZN11QPushButton8showMenuEv')

  @overload(QEvent)
  @overload(NoneType)
  def event(self, e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QPushButton::event(QEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#event

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QPushButton::event(QEvent *e)
    ritual = 'ritual_ZN11QPushButton5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QPushButton5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(e))

  @overload(QPaintEvent)
  @overload(NoneType)
  def paintEvent(self, a0: Optional[QPaintEvent]) -> None:
    """
    Calls Qt's 'void QPushButton::paintEvent(QPaintEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#paintEvent

    Parameters
    ----------

    a0 : Optional[QPaintEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPushButton::paintEvent(QPaintEvent *a0)
    ritual = 'ritual_ZN11QPushButton10paintEventEP11QPaintEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QPushButton10paintEventEP11QPaintEvent'
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QKeyEvent)
  @overload(NoneType)
  def keyPressEvent(self, e: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QPushButton::keyPressEvent(QKeyEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#keyPressEvent

    Parameters
    ----------

    e : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPushButton::keyPressEvent(QKeyEvent *a0)
    ritual = 'ritual_ZN11QPushButton13keyPressEventEP9QKeyEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QPushButton13keyPressEventEP9QKeyEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QFocusEvent)
  @overload(NoneType)
  def focusInEvent(self, e: Optional[QFocusEvent]) -> None:
    """
    Calls Qt's 'void QPushButton::focusInEvent(QFocusEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#focusInEvent

    Parameters
    ----------

    e : Optional[QFocusEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPushButton::focusInEvent(QFocusEvent *a0)
    ritual = 'ritual_ZN11QPushButton12focusInEventEP11QFocusEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QPushButton12focusInEventEP11QFocusEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QFocusEvent)
  @overload(NoneType)
  def focusOutEvent(self, e: Optional[QFocusEvent]) -> None:
    """
    Calls Qt's 'void QPushButton::focusOutEvent(QFocusEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#focusOutEvent

    Parameters
    ----------

    e : Optional[QFocusEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPushButton::focusOutEvent(QFocusEvent *a0)
    ritual = 'ritual_ZN11QPushButton13focusOutEventEP11QFocusEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QPushButton13focusOutEventEP11QFocusEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseMoveEvent(self, e: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QPushButton::mouseMoveEvent(QMouseEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#mouseMoveEvent

    Parameters
    ----------

    e : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPushButton::mouseMoveEvent(QMouseEvent *a0)
    ritual = 'ritual_ZN11QPushButton14mouseMoveEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QPushButton14mouseMoveEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QStyleOptionButton)
  @overload(NoneType)
  def initStyleOption(self, option: Optional[QStyleOptionButton]) -> None:
    """
    Calls Qt's 'void QPushButton::initStyleOption(QStyleOptionButton *option)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#initStyleOption

    Parameters
    ----------

    option : Optional[QStyleOptionButton]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPushButton::initStyleOption(QStyleOptionButton *option) const
    ritual = 'ritual_ZNK11QPushButton15initStyleOptionEP18QStyleOptionButton'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QPushButton15initStyleOptionEP18QStyleOptionButt'
          'on')
    self.uglySide.call(ritual, self._addressOf(option))

  def d_func(self) -> Optional[QPushButtonPrivate]:
    """
    Calls Qt's 'QPushButtonPrivate *QPushButton::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qpushbutton.html#d_func

    Returns
    -------

    Optional[QPushButtonPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPushButtonPrivate *QPushButton::d_func()
    address = self.uglySide.call('ritual_ZN11QPushButton6d_funcEv')
    from . import QPushButtonPrivate
    return QPushButtonPrivate._cuteAt(address)
