"""
QDesignerNewFormWidgetInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/abstractnewformwidget.h, Qt 6.12.0. Changes made here are lost,
#  save 'currentTemplate', written by hand on 2026-12-17 and kept by hand;
#  see bin/dev_tooling/by_hand.txt. So is, for the ledger's P247:
#  'createNewFormWidget', written by hand on 2026-12-23.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, WAIT
from ..occult import Rituals
from ..QtWidgets import QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QString
  from . import QDesignerFormEditorInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormEditorInterface = WAIT['QDesignerFormEditorInterface']
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesignerNewFormWidgetInterface(QWidget):
  """
  The cute side of Qt's QDesignerNewFormWidgetInterface: a plain Python
  object standing in front of one C++ QDesignerNewFormWidgetInterface.

  It is built on the cute 'QWidget', as Qt's QDesignerNewFormWidgetInterface
  is built on Qt's QWidget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDesignerNewFormWidgetInterface that has a ritual
  and that Python can call so far, 7 names in all: 'metaObject', 'tr',
  'hasCurrentTemplate', 'currentTemplate', 'createNewFormWidget',
  'templateActivated', 'currentTemplateChanged'. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDesignerNewFormWidgetInterface::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QDesignerNewFormWidgetInterface::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'QDesignerNewFormWidgetInterface::~QDesignerNewFormWidgetInterface()':
    the destructor: Python never removes a C++
    QDesignerNewFormWidgetInterface.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QDesignerNewFormWidgetInterface is created by
    'QDesignerNewFormWidgetInterface(...)' at once, as Qt watches it from
    then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QDesignerNewFormWidgetInterface.
  - Qt tells when it has removed the C++ QDesignerNewFormWidgetInterface.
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
    Calls Qt's 'QString QDesignerNewFormWidgetInterface::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignernewformwidgetinterface.html#tr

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
    #  QString QDesignerNewFormWidgetInterface::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN31QDesignerNewFormWidgetInterface2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QDesignerFormEditorInterface)
  @overload(QDesignerFormEditorInterface, QWidget)
  @overload(QDesignerFormEditorInterface, NoneType)
  def createNewFormWidget(
      core: QDesignerFormEditorInterface,
      parent: Optional[QWidget] = None,
  ) -> Optional[QDesignerNewFormWidgetInterface]:
    """
    Calls Qt's 'QDesignerNewFormWidgetInterface
    *QDesignerNewFormWidgetInterface::createNewFormWidget(
    QDesignerFormEditorInterface *core, QWidget *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignernewformwidgetinterface.html

    Parameters
    ----------

    core : QDesignerFormEditorInterface
      Passed on as the address of its C++ object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QDesignerNewFormWidgetInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDesignerNewFormWidgetInterface
    #      *QDesignerNewFormWidgetInterface::createNewFormWidget(
    #      QDesignerFormEditorInterface *core, QWidget *parent)
    for held, name in ((core.settingsManager(), 'setSettingsManager'),
                       (core.extensionManager(), 'setExtensionManager'),
                       (core.widgetDataBase(), 'setWidgetDataBase')):
      if held is None:
        #  Qt reads through each: by hand on 2026-12-23 (the ledger's P247).
        infoSpec = """%r is not ready to list its forms: '%s' was not called
        on it."""
        raise RuntimeError(' '.join((infoSpec % (core, name)).split()))
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN31QDesignerNewFormWidgetInterface19createNewFormWidgetEP2'
        '8QDesignerFormEditorInterfaceP7QWidget',
        CuteMixin._addressOf(core), CuteMixin._addressOf(parent),
    )
    return QDesignerNewFormWidgetInterface._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerNewFormWidgetInterface'
  #  The signals Qt declares in QDesignerNewFormWidgetInterface, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('templateActivated', 'currentTemplateChanged')

  #  A C++ QDesignerNewFormWidgetInterface Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerNewFormWidgetInterface'

  #  The functions Qt calls itself that QDesignerNewFormWidgetInterface is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'hasCurrentTemplate': (
          ('_ZNK31QDesignerNewFormWidgetInterface18hasCurrentTemplateEv',
           ('bool', 'number', ''),
           ()),
      ),
      'currentTemplate': (
          ('_ZN31QDesignerNewFormWidgetInterface15currentTemplateEP7QString',
           ('address', 'text', ''),
           (
               ('address', 'address', 'QtCore:QString'),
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
    *QDesignerNewFormWidgetInterface::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignernewformwidgetinterface.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDesignerNewFormWidgetInterface::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QDesignerNewFormWidgetInterface10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @AbstractCute
  def hasCurrentTemplate(self) -> bool:
    """
    Qt's 'bool QDesignerNewFormWidgetInterface::hasCurrentTemplate() const',
    an abstract method: a class built on QDesignerNewFormWidgetInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignernewformwidgetinterface.html

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerNewFormWidgetInterface, as 'super().hasCurrentTemplate()': Qt
      has no 'hasCurrentTemplate' of its own to run.
    """
    #  bool QDesignerNewFormWidgetInterface::hasCurrentTemplate() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerNewFormWidgetInterface has no
      'hasCurrentTemplate' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK31QDesignerNewFormWidgetInterface18hasCurrentTemplateEv',
    )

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
  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """
    Calls Qt's
    'QDesignerNewFormWidgetInterface::QDesignerNewFormWidgetInterface(QWidget
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignernewformwidgetinterface.html

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QDesignerNewFormWidgetInterface::QDesignerNewFormWidgetInterface(
    #      QWidget *parent)
    self._noteCreation(
        QDesignerNewFormWidgetInterface, lambda: Rituals.callFrom(
            'QtDesigner',
            'ritual_ZN31QDesignerNewFormWidgetInterfaceC1EP7QWidget',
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

  @overload(QString)
  @overload(NoneType)
  @AbstractCute
  def currentTemplate(self, errorMessage: Optional[QString]) -> str:
    """
    Qt's 'QString QDesignerNewFormWidgetInterface::currentTemplate(QString
    *errorMessage)', an abstract method: a class built on
    QDesignerNewFormWidgetInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignernewformwidgetinterface.html

    Parameters
    ----------

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerNewFormWidgetInterface, as
      'super().currentTemplate(errorMessage)': Qt has no 'currentTemplate' of
      its own to run.
    """
    #  QString QDesignerNewFormWidgetInterface::currentTemplate(QString
    #      *errorMessage)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerNewFormWidgetInterface has no
      'currentTemplate' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN31QDesignerNewFormWidgetInterface15currentTemplateEP7QStr'
        'ing',
        self._addressOf(errorMessage),
    )

  @overload()
  def currentTemplate(self, errorMessage: Optional[QString] = None) -> str:
    """
    Calls 'currentTemplate' with 'errorMessage' left out, as Qt's header lets
    a program do. In a class of a program it calls what the class wrote: a
    class writes the longest form alone.

    Parameters
    ----------

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes
      'currentTemplate': Qt's QDesignerNewFormWidgetInterface has none of its
      own to run.
    """
    return self._callFilled(
        QDesignerNewFormWidgetInterface, 'currentTemplate', errorMessage)

  def templateActivated(self) -> None:
    """
    Calls Qt's 'void QDesignerNewFormWidgetInterface::templateActivated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignernewformwidgetinterface.html
    """
    #  void QDesignerNewFormWidgetInterface::templateActivated()
    self.uglySide.call(
        'ritual_ZN31QDesignerNewFormWidgetInterface17templateActivatedEv',
    )

  @overload(bool)
  def currentTemplateChanged(self, templateSelected: bool) -> None:
    """
    Calls Qt's 'void
    QDesignerNewFormWidgetInterface::currentTemplateChanged(bool
    templateSelected)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignernewformwidgetinterface.html

    Parameters
    ----------

    templateSelected : bool
      Passed on as it is.
    """
    #  void QDesignerNewFormWidgetInterface::currentTemplateChanged(bool
    #      templateSelected)
    self.uglySide.call(
        'ritual_ZN31QDesignerNewFormWidgetInterface22currentTemplateChanged'
        'Eb',
        templateSelected,
    )
