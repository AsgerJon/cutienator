"""
QDesignerExtraInfoExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/extrainfo.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', written by hand on 2026-12-12 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QWidget
  from . import QDesignerFormEditorInterface


class QDesignerExtraInfoExtension(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerExtraInfoExtension: a plain Python object
  standing in front of one C++ QDesignerExtraInfoExtension.

  What exists
  -----------

  Every function of Qt's QDesignerExtraInfoExtension that has a ritual and
  that Python can call so far, 4 names in all: 'core', 'widget',
  'workingDirectory', 'setWorkingDirectory'. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesignerExtraInfoExtension::~QDesignerExtraInfoExtension()': the
    destructor: Python never removes a C++ QDesignerExtraInfoExtension.

  What has no ritual
  ------------------

  8 of the 14 functions Qt declares: 4 forbidden; 4 not a gap.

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
  - A class of a program built on QDesignerExtraInfoExtension cannot write
    anew 'saveUiExtraInfo', 'loadUiExtraInfo', 'saveWidgetExtraInfo' or
    'loadWidgetExtraInfo', and is refused when it does, as
    '__virtual_left_out__' says: each takes a 'DomUI' or a 'DomWidget',
    the XML of a .ui file, classes of Qt's private header 'ui4_p.h', which
    Qt keeps out of its public API, and cutienator covers that alone,
    since 2026-12-08. On an object Python made, each gives Qt 'False': no
    extra information saved or loaded. The Cute++ class takes a Python
    function for each, handing the Dom object as its address. Two roads
    would cover them, neither taken: the Dom object as its address, a
    whole number, as a Vulkan handle is one, 'memory' in
    '__virtual_functions__', which a Python function could not read; or
    cute Dom classes on 'ui4_p.h', which Qt's public API alone rules out.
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
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'saveUiExtraInfo': (
          'bool QDesignerExtraInfoExtension::saveUiExtraInfo(DomUI *)',
      ),
      'loadUiExtraInfo': (
          'bool QDesignerExtraInfoExtension::loadUiExtraInfo(DomUI *)',
      ),
      'saveWidgetExtraInfo': (
          'bool QDesignerExtraInfoExtension::saveWidgetExtraInfo(DomWidget '
          '*)',
      ),
      'loadWidgetExtraInfo': (
          'bool QDesignerExtraInfoExtension::loadWidgetExtraInfo(DomWidget '
          '*)',
      ),
  }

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
