"""
QDesignerFormWindowToolInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/abstractformwindowtool.h, Qt 6.12.0. Changes made here are
#  lost, save '__doc__', written by hand on 2026-12-12, and
#  '__virtual_functions__', 'saveToDom', 'loadFromDom', written by hand on
#  2026-12-21, and kept by hand; see bin/dev_tooling/by_hand.txt. Taken out
#  by hand on 2026-12-21: '__virtual_left_out__', whose functions, each
#  taking a DomUI, are now among the virtual functions.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, WAIT
from ..occult import Rituals
from ._dom_children import domCheckWhole
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QMetaObject
  from ..QtGui import QAction
  from ..QtWidgets import QWidget
  from . import DomUI, QDesignerFormEditorInterface
  from . import QDesignerFormWindowInterface
else:
  DomUI = WAIT['DomUI']
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesignerFormWindowToolInterface(QObject):
  """
  The cute side of Qt's QDesignerFormWindowToolInterface: a plain Python
  object standing in front of one C++ QDesignerFormWindowToolInterface.

  It is built on the cute 'QObject', as Qt's QDesignerFormWindowToolInterface
  is built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDesignerFormWindowToolInterface that has a ritual
  and that Python can call so far, 9 names in all: 'metaObject', 'tr',
  'core', 'formWindow', 'editor', 'action', 'activated', 'deactivated',
  'handleEvent'; and, written by hand on 2026-12-21, the 2 taking a DomUI
  of Qt Designer, the XML of a .ui file: 'saveToDom', 'loadFromDom'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDesignerFormWindowToolInterface::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QDesignerFormWindowToolInterface::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'QDesignerFormWindowToolInterface::~QDesignerFormWindowToolInterface()':
    the destructor: Python never removes a C++
    QDesignerFormWindowToolInterface.

  What has no ritual
  ------------------

  4 of the 17 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QDesignerFormWindowToolInterface is created at the first use, not
    by 'QDesignerFormWindowToolInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerFormWindowToolInterface.
  - Qt tells when it has removed the C++ QDesignerFormWindowToolInterface.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - A class of a program built on QDesignerFormWindowToolInterface can
    write 'saveToDom' and 'loadFromDom' anew: Qt calls each with a DomUI,
    lent for that call alone. What the program keeps of it, and what it
    read of it, raises 'RuntimeError' from then on.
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
    Calls Qt's 'QString QDesignerFormWindowToolInterface::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowtoolinterface.html#tr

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
    #  QString QDesignerFormWindowToolInterface::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN32QDesignerFormWindowToolInterface2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerFormWindowToolInterface'

  #  A C++ QDesignerFormWindowToolInterface Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerFormWindowToolInterface'

  #  The functions Qt calls itself that QDesignerFormWindowToolInterface is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'core': (
          ('_ZNK32QDesignerFormWindowToolInterface4coreEv',
           ('address', 'address', 'QtDesigner:QDesignerFormEditorInterface'),
           ()),
      ),
      'formWindow': (
          ('_ZNK32QDesignerFormWindowToolInterface10formWindowEv',
           ('address', 'address', 'QtDesigner:QDesignerFormWindowInterface'),
           ()),
      ),
      'editor': (
          ('_ZNK32QDesignerFormWindowToolInterface6editorEv',
           ('address', 'address', 'QtWidgets:QWidget'),
           ()),
      ),
      'action': (
          ('_ZNK32QDesignerFormWindowToolInterface6actionEv',
           ('address', 'address', 'QtGui:QAction'),
           ()),
      ),
      'activated': (
          ('_ZN32QDesignerFormWindowToolInterface9activatedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'deactivated': (
          ('_ZN32QDesignerFormWindowToolInterface11deactivatedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'handleEvent': (
          ('_ZN32QDesignerFormWindowToolInterface11handleEventEP7QWidgetS1_'
           'P6QEvent',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
               ('address', 'address', 'QtWidgets:QWidget'),
               ('address', 'address', 'QtCore:QEvent'),
           )),
      ),
      'saveToDom': (
          ('_ZN32QDesignerFormWindowToolInterface9saveToDomEP5DomUIP7QWidg'
           'et',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtDesigner:DomUI'),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'loadFromDom': (
          ('_ZN32QDesignerFormWindowToolInterface11loadFromDomEP5DomUIP7QW'
           'idget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtDesigner:DomUI'),
               ('address', 'address', 'QtWidgets:QWidget'),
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
    Calls Qt's 'const QMetaObject
    *QDesignerFormWindowToolInterface::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowtoolinterface.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDesignerFormWindowToolInterface::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK32QDesignerFormWindowToolInterface10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @AbstractCute
  def core(self) -> Optional[QDesignerFormEditorInterface]:
    """
    Qt's 'QDesignerFormEditorInterface
    *QDesignerFormWindowToolInterface::core() const', an abstract method: a
    class built on QDesignerFormWindowToolInterface writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowtoolinterface.html#core

    Returns
    -------

    Optional[QDesignerFormEditorInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowToolInterface, as 'super().core()': Qt has no 'core'
      of its own to run.
    """
    #  QDesignerFormEditorInterface *QDesignerFormWindowToolInterface::core()
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowToolInterface has no 'core' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK32QDesignerFormWindowToolInterface4coreEv',
    )
    from . import QDesignerFormEditorInterface
    return QDesignerFormEditorInterface._cuteAt(address)

  @AbstractCute
  def formWindow(self) -> Optional[QDesignerFormWindowInterface]:
    """
    Qt's 'QDesignerFormWindowInterface
    *QDesignerFormWindowToolInterface::formWindow() const', an abstract
    method: a class built on QDesignerFormWindowToolInterface writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowtoolinterface.html#formWindow

    Returns
    -------

    Optional[QDesignerFormWindowInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowToolInterface, as 'super().formWindow()': Qt has no
      'formWindow' of its own to run.
    """
    #  QDesignerFormWindowInterface
    #      *QDesignerFormWindowToolInterface::formWindow() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowToolInterface has no
      'formWindow' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK32QDesignerFormWindowToolInterface10formWindowEv',
    )
    from . import QDesignerFormWindowInterface
    return QDesignerFormWindowInterface._cuteAt(address)

  @AbstractCute
  def editor(self) -> Optional[QWidget]:
    """
    Qt's 'QWidget *QDesignerFormWindowToolInterface::editor() const', an
    abstract method: a class built on QDesignerFormWindowToolInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowtoolinterface.html#editor

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowToolInterface, as 'super().editor()': Qt has no
      'editor' of its own to run.
    """
    #  QWidget *QDesignerFormWindowToolInterface::editor() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowToolInterface has no 'editor'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK32QDesignerFormWindowToolInterface6editorEv',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @AbstractCute
  def action(self) -> Optional[QAction]:
    """
    Qt's 'QAction *QDesignerFormWindowToolInterface::action() const', an
    abstract method: a class built on QDesignerFormWindowToolInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowtoolinterface.html#action

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowToolInterface, as 'super().action()': Qt has no
      'action' of its own to run.
    """
    #  QAction *QDesignerFormWindowToolInterface::action() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowToolInterface has no 'action'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK32QDesignerFormWindowToolInterface6actionEv',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Calls Qt's
    'QDesignerFormWindowToolInterface::QDesignerFormWindowToolInterface(
    QObject *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowtoolinterface.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QDesignerFormWindowToolInterface::
    #      QDesignerFormWindowToolInterface(QObject *parent)
    self._noteCreation(
        QDesignerFormWindowToolInterface, lambda: Rituals.callFrom(
            'QtDesigner',
            'ritual_ZN32QDesignerFormWindowToolInterfaceC1EP7QObject',
            self._addressOf(parent),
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

  @AbstractCute
  def activated(self) -> None:
    """
    Qt's 'void QDesignerFormWindowToolInterface::activated()', an abstract
    method: a class built on QDesignerFormWindowToolInterface writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowtoolinterface.html#activated

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowToolInterface, as 'super().activated()': Qt has no
      'activated' of its own to run.
    """
    #  void QDesignerFormWindowToolInterface::activated()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowToolInterface has no
      'activated' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN32QDesignerFormWindowToolInterface9activatedEv',
    )

  @AbstractCute
  def deactivated(self) -> None:
    """
    Qt's 'void QDesignerFormWindowToolInterface::deactivated()', an abstract
    method: a class built on QDesignerFormWindowToolInterface writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowtoolinterface.html#deactivated

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowToolInterface, as 'super().deactivated()': Qt has no
      'deactivated' of its own to run.
    """
    #  void QDesignerFormWindowToolInterface::deactivated()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowToolInterface has no
      'deactivated' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN32QDesignerFormWindowToolInterface11deactivatedEv',
    )

  @overload(QWidget, QWidget, QEvent)
  @overload(QWidget, QWidget, NoneType)
  @overload(QWidget, NoneType, QEvent)
  @overload(QWidget, NoneType, NoneType)
  @overload(NoneType, QWidget, QEvent)
  @overload(NoneType, QWidget, NoneType)
  @overload(NoneType, NoneType, QEvent)
  @overload(NoneType, NoneType, NoneType)
  @AbstractCute
  def handleEvent(
      self,
      widget: Optional[QWidget],
      managedWidget: Optional[QWidget],
      event: Optional[QEvent],
  ) -> bool:
    """
    Qt's 'bool QDesignerFormWindowToolInterface::handleEvent(QWidget *widget,
    QWidget *managedWidget, QEvent *event)', an abstract method: a class
    built on QDesignerFormWindowToolInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerformwindowtoolinterface.html#handleEvent

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    managedWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerFormWindowToolInterface, as 'super().handleEvent(widget,
      managedWidget, event)': Qt has no 'handleEvent' of its own to run.
    """
    #  bool QDesignerFormWindowToolInterface::handleEvent(QWidget *widget,
    #      QWidget *managedWidget, QEvent *event)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerFormWindowToolInterface has no
      'handleEvent' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN32QDesignerFormWindowToolInterface11handleEventEP7QWidget'
        'S1_P6QEvent',
        self._addressOf(widget), self._addressOf(managedWidget),
        self._addressOf(event),
    )

  #  The functions below take a Dom class of Qt Designer's 'ui4_p.h',
  #  written by hand on 2026-12-21; see '__doc__'.

  @overload(DomUI, QWidget)
  def saveToDom(self, a0: DomUI, a1: QWidget) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowToolInterface::saveToDom(DomUI
    *a0, QWidget *a1)': the tool writes into the form 'a0' what it keeps
    of the window 'a1', as the editor of signals and slots its
    connections. Qt's own does nothing. A class of a program writing it
    anew is handed the form lent for that call alone: what it keeps of it
    raises 'RuntimeError' after.

    Parameters
    ----------

    a0 : DomUI
      The form, which Qt reads or writes for the call alone.

    a1 : QWidget
      The window, which stays the program's own.
    """
    domCheckWhole(a0, 'saveToDom')
    #  void QDesignerFormWindowToolInterface::saveToDom(DomUI *a0, QWidget
    #      *a1)
    ritual = (
        'ritual_ZN32QDesignerFormWindowToolInterface9saveToDomEP5DomUIP7QW'
        'idget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QDesignerFormWindowToolInterface9saveToDomEP5Dom'
          'UIP7QWidget')
    self.uglySide.call(
        ritual, self._lentAddressOf(a0), self._lentAddressOf(a1),
    )

  @overload(DomUI, QWidget)
  def loadFromDom(self, a0: DomUI, a1: QWidget) -> None:
    """
    Calls Qt's 'void QDesignerFormWindowToolInterface::loadFromDom(DomUI
    *a0, QWidget *a1)': the tool reads from the form 'a0' what it keeps
    of the window 'a1', as the editor of signals and slots its
    connections. Qt's own does nothing. A class of a program writing it
    anew is handed the form lent for that call alone: what it keeps of it
    raises 'RuntimeError' after.

    Parameters
    ----------

    a0 : DomUI
      The form, which Qt reads or writes for the call alone.

    a1 : QWidget
      The window, which stays the program's own.
    """
    domCheckWhole(a0, 'loadFromDom')
    #  void QDesignerFormWindowToolInterface::loadFromDom(DomUI *a0, QWidget
    #      *a1)
    ritual = (
        'ritual_ZN32QDesignerFormWindowToolInterface11loadFromDomEP5DomUIP'
        '7QWidget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QDesignerFormWindowToolInterface11loadFromDomEP5'
          'DomUIP7QWidget')
    self.uglySide.call(
        ritual, self._lentAddressOf(a0), self._lentAddressOf(a1),
    )
