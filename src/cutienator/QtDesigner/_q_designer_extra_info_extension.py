"""
QDesignerExtraInfoExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/extrainfo.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QWidget
  from . import DomUI, DomWidget, QDesignerFormEditorInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomUI = WAIT['DomUI']
  DomWidget = WAIT['DomWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesignerExtraInfoExtension(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerExtraInfoExtension: a plain Python object
  standing in front of one C++ QDesignerExtraInfoExtension.

  What exists
  -----------

  Every function of Qt's QDesignerExtraInfoExtension that has a ritual and
  that Python can call so far, 8 names in all: 'core', 'widget',
  'saveUiExtraInfo', 'loadUiExtraInfo', 'saveWidgetExtraInfo',
  'loadWidgetExtraInfo', 'workingDirectory', 'setWorkingDirectory'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QDesignerExtraInfoExtension that Python can read are attributes, 1 in all:
  'm_workingDirectory'; see the section 'NAMESPACE'.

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
      'saveUiExtraInfo': (
          ('_ZN27QDesignerExtraInfoExtension15saveUiExtraInfoEP5DomUI',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtDesigner:DomUI'),
           )),
      ),
      'loadUiExtraInfo': (
          ('_ZN27QDesignerExtraInfoExtension15loadUiExtraInfoEP5DomUI',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtDesigner:DomUI'),
           )),
      ),
      'saveWidgetExtraInfo': (
          ('_ZN27QDesignerExtraInfoExtension19saveWidgetExtraInfoEP9DomWidg'
           'et',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtDesigner:DomWidget'),
           )),
      ),
      'loadWidgetExtraInfo': (
          ('_ZN27QDesignerExtraInfoExtension19loadWidgetExtraInfoEP9DomWidg'
           'et',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtDesigner:DomWidget'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDesignerExtraInfoExtension, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_workingDirectory = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_workingDirectory.GET
  def _getM_workingDirectory(self) -> str:
    """
    Reads Qt's data member 'QString
    QDesignerExtraInfoExtension::m_workingDirectory'.
    """
    #  reads the data member QString
    #      QDesignerExtraInfoExtension::m_workingDirectory
    return self.uglySide.call(
        'ritual_get_27QDesignerExtraInfoExtension18m_workingDirectory',
    )

  @abstract
  def core(self) -> Optional[QDesignerFormEditorInterface]:
    """
    Qt's 'QDesignerFormEditorInterface *QDesignerExtraInfoExtension::core()
    const', an abstract method: a class built on QDesignerExtraInfoExtension
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerextrainfoextension.html#core

    Returns
    -------

    Optional[QDesignerFormEditorInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def widget(self) -> Optional[QWidget]:
    """
    Qt's 'QWidget *QDesignerExtraInfoExtension::widget() const', an abstract
    method: a class built on QDesignerExtraInfoExtension writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerextrainfoextension.html#widget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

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

  @m_workingDirectory.SET
  def _setM_workingDirectory(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QDesignerExtraInfoExtension::m_workingDirectory'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_workingDirectory', value, str)
    #  writes the data member QString
    #      QDesignerExtraInfoExtension::m_workingDirectory
    self.uglySide.call(
        'ritual_set_27QDesignerExtraInfoExtension18m_workingDirectory',
        value,
    )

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

  @overload(DomUI)
  @overload(NoneType)
  @abstract
  def saveUiExtraInfo(self, ui: Optional[DomUI]) -> bool:
    """
    Qt's 'bool QDesignerExtraInfoExtension::saveUiExtraInfo(DomUI *ui)', an
    abstract method: a class built on QDesignerExtraInfoExtension writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerextrainfoextension.html#saveUiExtraInfo

    Parameters
    ----------

    ui : Optional[DomUI]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(DomUI)
  @overload(NoneType)
  @abstract
  def loadUiExtraInfo(self, ui: Optional[DomUI]) -> bool:
    """
    Qt's 'bool QDesignerExtraInfoExtension::loadUiExtraInfo(DomUI *ui)', an
    abstract method: a class built on QDesignerExtraInfoExtension writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerextrainfoextension.html#loadUiExtraInfo

    Parameters
    ----------

    ui : Optional[DomUI]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(DomWidget)
  @overload(NoneType)
  @abstract
  def saveWidgetExtraInfo(self, ui_widget: Optional[DomWidget]) -> bool:
    """
    Qt's 'bool QDesignerExtraInfoExtension::saveWidgetExtraInfo(DomWidget
    *ui_widget)', an abstract method: a class built on
    QDesignerExtraInfoExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerextrainfoextension.html

    Parameters
    ----------

    ui_widget : Optional[DomWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(DomWidget)
  @overload(NoneType)
  @abstract
  def loadWidgetExtraInfo(self, ui_widget: Optional[DomWidget]) -> bool:
    """
    Qt's 'bool QDesignerExtraInfoExtension::loadWidgetExtraInfo(DomWidget
    *ui_widget)', an abstract method: a class built on
    QDesignerExtraInfoExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerextrainfoextension.html

    Parameters
    ----------

    ui_widget : Optional[DomWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
