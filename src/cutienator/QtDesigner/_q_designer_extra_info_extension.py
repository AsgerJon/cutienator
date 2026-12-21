"""
QDesignerExtraInfoExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/extrainfo.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', written by hand on 2026-12-12, and '__virtual_functions__',
#  'saveUiExtraInfo', 'loadUiExtraInfo', 'saveWidgetExtraInfo',
#  'loadWidgetExtraInfo', written by hand on 2026-12-21, and kept by hand;
#  see bin/dev_tooling/by_hand.txt. Taken out by hand on 2026-12-21:
#  '__virtual_left_out__', whose functions, each taking a Dom class, are now
#  among the virtual functions.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ._dom_children import domCheckWhole

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QWidget
  from . import DomUI, DomWidget, QDesignerFormEditorInterface
else:
  #  The cute classes this file names in a signature. Each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  DomUI = WAIT['DomUI']
  DomWidget = WAIT['DomWidget']


class QDesignerExtraInfoExtension(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerExtraInfoExtension: a plain Python object
  standing in front of one C++ QDesignerExtraInfoExtension.

  What exists
  -----------

  Every function of Qt's QDesignerExtraInfoExtension that has a ritual and
  that Python can call so far, 8 names in all: 'core', 'widget',
  'workingDirectory', 'setWorkingDirectory'; and, written by hand on
  2026-12-21, the 4 taking a Dom class of Qt Designer, a class of the XML
  of a .ui file: 'saveUiExtraInfo', 'loadUiExtraInfo',
  'saveWidgetExtraInfo', 'loadWidgetExtraInfo'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesignerExtraInfoExtension::~QDesignerExtraInfoExtension()': the
    destructor: Python never removes a C++ QDesignerExtraInfoExtension.

  What has no ritual
  ------------------

  4 of the 14 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QDesignerExtraInfoExtension is created at the first use, not by
    'QDesignerExtraInfoExtension(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerExtraInfoExtension.
  - 'saveUiExtraInfo', 'loadUiExtraInfo', 'saveWidgetExtraInfo' and
    'loadWidgetExtraInfo' are abstract methods, as in C++: a class of a
    program built on QDesignerExtraInfoExtension writes each, and Qt
    calls it with a DomUI or a DomWidget, lent for that call alone. What
    the program keeps of it, and what it read of it, raises
    'RuntimeError' from then on.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerExtraInfoExtension'

  #  A C++ QDesignerExtraInfoExtension Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerExtraInfoExtension'

  #  The functions Qt calls itself that QDesignerExtraInfoExtension is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'saveUiExtraInfo': (
          ('_ZN27QDesignerExtraInfoExtension15saveUiExtraInfoEP5DomUI',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtDesigner:DomUI'),
           )),
      ),
      'loadUiExtraInfo': (
          ('_ZN27QDesignerExtraInfoExtension15loadUiExtraInfoEP5DomUI',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtDesigner:DomUI'),
           )),
      ),
      'saveWidgetExtraInfo': (
          ('_ZN27QDesignerExtraInfoExtension19saveWidgetExtraInfoEP9DomWid'
           'get',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtDesigner:DomWidget'),
           )),
      ),
      'loadWidgetExtraInfo': (
          ('_ZN27QDesignerExtraInfoExtension19loadWidgetExtraInfoEP9DomWid'
           'get',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtDesigner:DomWidget'),
           )),
      ),
      'core': (
          ('_ZNK27QDesignerExtraInfoExtension4coreEv',
           ('address', 'address', 'QtDesigner:QDesignerFormEditorInterface'),
           ()),
      ),
      'widget': (
          ('_ZNK27QDesignerExtraInfoExtension6widgetEv',
           ('address', 'address', 'QtWidgets:QWidget'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def core(self) -> Optional[QDesignerFormEditorInterface]:
    """
    Qt's 'QDesignerFormEditorInterface *QDesignerExtraInfoExtension::core()
    const', an abstract method: a class built on QDesignerExtraInfoExtension
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerextrainfoextension.html#core

    Returns
    -------

    Optional[QDesignerFormEditorInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerExtraInfoExtension, as 'super().core()': Qt has no 'core' of
      its own to run.
    """
    #  QDesignerFormEditorInterface *QDesignerExtraInfoExtension::core()
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerExtraInfoExtension has no 'core' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK27QDesignerExtraInfoExtension4coreEv',
    )
    from . import QDesignerFormEditorInterface
    return QDesignerFormEditorInterface._cuteAt(address)

  @AbstractCute
  def widget(self) -> Optional[QWidget]:
    """
    Qt's 'QWidget *QDesignerExtraInfoExtension::widget() const', an abstract
    method: a class built on QDesignerExtraInfoExtension writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerextrainfoextension.html#widget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerExtraInfoExtension, as 'super().widget()': Qt has no 'widget'
      of its own to run.
    """
    #  QWidget *QDesignerExtraInfoExtension::widget() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerExtraInfoExtension has no 'widget' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK27QDesignerExtraInfoExtension6widgetEv',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  def workingDirectory(self) -> str:
    """
    Calls Qt's 'QString QDesignerExtraInfoExtension::workingDirectory()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerextrainfoextension.html#workingDirectory

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDesignerExtraInfoExtension::workingDirectory() const
    return self.uglySide.call(
        'ritual_ZNK27QDesignerExtraInfoExtension16workingDirectoryEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setWorkingDirectory(self, workingDirectory: str) -> None:
    """
    Calls Qt's 'void QDesignerExtraInfoExtension::setWorkingDirectory(const
    QString &workingDirectory)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerextrainfoextension.html

    Parameters
    ----------

    workingDirectory : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDesignerExtraInfoExtension::setWorkingDirectory(const QString
    #      &workingDirectory)
    self.uglySide.call(
        'ritual_ZN27QDesignerExtraInfoExtension19setWorkingDirectoryERK7QSt'
        'ring',
        workingDirectory,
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDesignerExtraInfoExtension::QDesignerExtraInfoExtension()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerextrainfoextension.html
    """
    #  QDesignerExtraInfoExtension::QDesignerExtraInfoExtension()
    self._noteCreation(QDesignerExtraInfoExtension, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN27QDesignerExtraInfoExtensionC1Ev',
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

  #  The functions below take a Dom class of Qt Designer's 'ui4_p.h',
  #  written by hand on 2026-12-21: each an abstract method a class of a
  #  program writes, and Qt calls with a Dom object lent for that call
  #  alone; see '__doc__'.

  @AbstractCute
  @overload(DomUI)
  def saveUiExtraInfo(self, ui: DomUI) -> bool:
    """
    Qt's 'bool QDesignerExtraInfoExtension::saveUiExtraInfo(DomUI *ui)', an
    abstract method: a class built on QDesignerExtraInfoExtension writes it,
    and Qt calls what it wrote, handing it the form Qt Designer writes, lent
    for that call alone: what the program keeps of it raises 'RuntimeError'
    after. The extension saves into it what it keeps beside the widget. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Parameters
    ----------

    ui : DomUI
      The element of the form, which Qt reads or writes for the call alone.

    Returns
    -------

    bool
      Whether the extension did it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerExtraInfoExtension, as 'super().saveUiExtraInfo(...)': Qt has
      no 'saveUiExtraInfo' of its own to run.
    """
    domCheckWhole(ui, 'saveUiExtraInfo')
    #  bool QDesignerExtraInfoExtension::saveUiExtraInfo(DomUI *ui)
    if self.uglySide.isOurs():
      infoSpec = """
      Qt's QDesignerExtraInfoExtension has no 'saveUiExtraInfo' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN27QDesignerExtraInfoExtension15saveUiExtraInfoEP5DomUI',
        self._lentAddressOf(ui),
    )

  @AbstractCute
  @overload(DomUI)
  def loadUiExtraInfo(self, ui: DomUI) -> bool:
    """
    Qt's 'bool QDesignerExtraInfoExtension::loadUiExtraInfo(DomUI *ui)', an
    abstract method: a class built on QDesignerExtraInfoExtension writes it,
    and Qt calls what it wrote, handing it the form Qt Designer read, lent
    for that call alone: what the program keeps of it raises 'RuntimeError'
    after. The extension reads from it what it keeps beside the widget. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Parameters
    ----------

    ui : DomUI
      The element of the form, which Qt reads or writes for the call alone.

    Returns
    -------

    bool
      Whether the extension did it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerExtraInfoExtension, as 'super().loadUiExtraInfo(...)': Qt has
      no 'loadUiExtraInfo' of its own to run.
    """
    domCheckWhole(ui, 'loadUiExtraInfo')
    #  bool QDesignerExtraInfoExtension::loadUiExtraInfo(DomUI *ui)
    if self.uglySide.isOurs():
      infoSpec = """
      Qt's QDesignerExtraInfoExtension has no 'loadUiExtraInfo' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN27QDesignerExtraInfoExtension15loadUiExtraInfoEP5DomUI',
        self._lentAddressOf(ui),
    )

  @AbstractCute
  @overload(DomWidget)
  def saveWidgetExtraInfo(self, ui_widget: DomWidget) -> bool:
    """
    Qt's 'bool QDesignerExtraInfoExtension::saveWidgetExtraInfo(DomWidget
    *ui_widget)', an abstract method: a class built on
    QDesignerExtraInfoExtension writes it, and Qt calls what it wrote,
    handing it the widget of the form Qt Designer writes, lent for that call
    alone: what the program keeps of it raises 'RuntimeError' after. The
    extension saves into it what it keeps beside the widget. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Parameters
    ----------

    ui_widget : DomWidget
      The element of the form, which Qt reads or writes for the call alone.

    Returns
    -------

    bool
      Whether the extension did it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerExtraInfoExtension, as 'super().saveWidgetExtraInfo(...)': Qt
      has no 'saveWidgetExtraInfo' of its own to run.
    """
    domCheckWhole(ui_widget, 'saveWidgetExtraInfo')
    #  bool QDesignerExtraInfoExtension::saveWidgetExtraInfo(DomWidget
    #      *ui_widget)
    if self.uglySide.isOurs():
      infoSpec = """
      Qt's QDesignerExtraInfoExtension has no 'saveWidgetExtraInfo' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN27QDesignerExtraInfoExtension19saveWidgetExtraInfoEP9Do'
        'mWidget',
        self._lentAddressOf(ui_widget),
    )

  @AbstractCute
  @overload(DomWidget)
  def loadWidgetExtraInfo(self, ui_widget: DomWidget) -> bool:
    """
    Qt's 'bool QDesignerExtraInfoExtension::loadWidgetExtraInfo(DomWidget
    *ui_widget)', an abstract method: a class built on
    QDesignerExtraInfoExtension writes it, and Qt calls what it wrote,
    handing it the widget of the form Qt Designer read, lent for that call
    alone: what the program keeps of it raises 'RuntimeError' after. The
    extension reads from it what it keeps beside the widget. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Parameters
    ----------

    ui_widget : DomWidget
      The element of the form, which Qt reads or writes for the call alone.

    Returns
    -------

    bool
      Whether the extension did it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerExtraInfoExtension, as 'super().loadWidgetExtraInfo(...)': Qt
      has no 'loadWidgetExtraInfo' of its own to run.
    """
    domCheckWhole(ui_widget, 'loadWidgetExtraInfo')
    #  bool QDesignerExtraInfoExtension::loadWidgetExtraInfo(DomWidget
    #      *ui_widget)
    if self.uglySide.isOurs():
      infoSpec = """
      Qt's QDesignerExtraInfoExtension has no 'loadWidgetExtraInfo' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN27QDesignerExtraInfoExtension19loadWidgetExtraInfoEP9Do'
        'mWidget',
        self._lentAddressOf(ui_widget),
    )
