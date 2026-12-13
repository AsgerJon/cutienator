"""
QDesignerWidgetDataBaseItemInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/abstractwidgetdatabase.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QVariant
  from ..QtGui import QIcon
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIcon = WAIT['QIcon']
  QVariant = WAIT['QVariant']


class QDesignerWidgetDataBaseItemInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerWidgetDataBaseItemInterface: a plain Python
  object standing in front of one C++ QDesignerWidgetDataBaseItemInterface.

  What exists
  -----------

  Every function of Qt's QDesignerWidgetDataBaseItemInterface that has a
  ritual and that Python can call so far, 26 names in all: 'name', 'setName',
  'group', 'setGroup', 'toolTip', 'setToolTip', 'whatsThis', 'setWhatsThis',
  'includeFile', 'setIncludeFile', 'icon', 'setIcon', 'isCompat',
  'setCompat', 'isContainer', 'setContainer', 'isCustom', 'setCustom',
  'pluginPath', 'setPluginPath', 'isPromoted', 'setPromoted', 'extends',
  'setExtends', 'setDefaultPropertyValues', 'defaultPropertyValues'. It can
  be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesignerWidgetDataBaseItemInterface::
    ~QDesignerWidgetDataBaseItemInterface()': the destructor: Python never
    removes a C++ QDesignerWidgetDataBaseItemInterface.

  What has no ritual
  ------------------

  4 of the 32 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QDesignerWidgetDataBaseItemInterface is created at the first use,
    not by 'QDesignerWidgetDataBaseItemInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerWidgetDataBaseItemInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerWidgetDataBaseItemInterface'

  #  A C++ QDesignerWidgetDataBaseItemInterface Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerWidgetDataBaseItemInterface'

  #  The functions Qt calls itself that QDesignerWidgetDataBaseItemInterface
  #  is the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'name': (
          ('_ZNK36QDesignerWidgetDataBaseItemInterface4nameEv',
           ('address', 'text', ''),
           ()),
      ),
      'setName': (
          ('_ZN36QDesignerWidgetDataBaseItemInterface7setNameERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'group': (
          ('_ZNK36QDesignerWidgetDataBaseItemInterface5groupEv',
           ('address', 'text', ''),
           ()),
      ),
      'setGroup': (
          ('_ZN36QDesignerWidgetDataBaseItemInterface8setGroupERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'toolTip': (
          ('_ZNK36QDesignerWidgetDataBaseItemInterface7toolTipEv',
           ('address', 'text', ''),
           ()),
      ),
      'setToolTip': (
          ('_ZN36QDesignerWidgetDataBaseItemInterface10setToolTipERK7QStrin'
           'g',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'whatsThis': (
          ('_ZNK36QDesignerWidgetDataBaseItemInterface9whatsThisEv',
           ('address', 'text', ''),
           ()),
      ),
      'setWhatsThis': (
          ('_ZN36QDesignerWidgetDataBaseItemInterface12setWhatsThisERK7QStr'
           'ing',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'includeFile': (
          ('_ZNK36QDesignerWidgetDataBaseItemInterface11includeFileEv',
           ('address', 'text', ''),
           ()),
      ),
      'setIncludeFile': (
          ('_ZN36QDesignerWidgetDataBaseItemInterface14setIncludeFileERK7QS'
           'tring',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'icon': (
          ('_ZNK36QDesignerWidgetDataBaseItemInterface4iconEv',
           ('address', 'value', 'QtGui:QIcon'),
           ()),
      ),
      'setIcon': (
          ('_ZN36QDesignerWidgetDataBaseItemInterface7setIconERK5QIcon',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QIcon'),
           )),
      ),
      'isCompat': (
          ('_ZNK36QDesignerWidgetDataBaseItemInterface8isCompatEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setCompat': (
          ('_ZN36QDesignerWidgetDataBaseItemInterface9setCompatEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'isContainer': (
          ('_ZNK36QDesignerWidgetDataBaseItemInterface11isContainerEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setContainer': (
          ('_ZN36QDesignerWidgetDataBaseItemInterface12setContainerEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'isCustom': (
          ('_ZNK36QDesignerWidgetDataBaseItemInterface8isCustomEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setCustom': (
          ('_ZN36QDesignerWidgetDataBaseItemInterface9setCustomEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'pluginPath': (
          ('_ZNK36QDesignerWidgetDataBaseItemInterface10pluginPathEv',
           ('address', 'text', ''),
           ()),
      ),
      'setPluginPath': (
          ('_ZN36QDesignerWidgetDataBaseItemInterface13setPluginPathERK7QSt'
           'ring',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'isPromoted': (
          ('_ZNK36QDesignerWidgetDataBaseItemInterface10isPromotedEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setPromoted': (
          ('_ZN36QDesignerWidgetDataBaseItemInterface11setPromotedEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'extends': (
          ('_ZNK36QDesignerWidgetDataBaseItemInterface7extendsEv',
           ('address', 'text', ''),
           ()),
      ),
      'setExtends': (
          ('_ZN36QDesignerWidgetDataBaseItemInterface10setExtendsERK7QStrin'
           'g',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'setDefaultPropertyValues': (
          ('_ZN36QDesignerWidgetDataBaseItemInterface24setDefaultPropertyVa'
           'luesERK5QListI8QVariantE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list', 'QList|QtCore:QVariant'),
           )),
      ),
      'defaultPropertyValues': (
          ('_ZNK36QDesignerWidgetDataBaseItemInterface21defaultPropertyValu'
           'esEv',
           ('address', 'list', 'QList|QtCore:QVariant'),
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
  def name(self) -> str:
    """
    Qt's 'QString QDesignerWidgetDataBaseItemInterface::name() const', an
    abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html#name

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().name()': Qt has no
      'name' of its own to run.
    """
    #  QString QDesignerWidgetDataBaseItemInterface::name() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'name' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK36QDesignerWidgetDataBaseItemInterface4nameEv',
    )

  @AbstractCute
  def group(self) -> str:
    """
    Qt's 'QString QDesignerWidgetDataBaseItemInterface::group() const', an
    abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html#group

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().group()': Qt has no
      'group' of its own to run.
    """
    #  QString QDesignerWidgetDataBaseItemInterface::group() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'group' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK36QDesignerWidgetDataBaseItemInterface5groupEv',
    )

  @AbstractCute
  def toolTip(self) -> str:
    """
    Qt's 'QString QDesignerWidgetDataBaseItemInterface::toolTip() const', an
    abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html#toolTip

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().toolTip()': Qt has no
      'toolTip' of its own to run.
    """
    #  QString QDesignerWidgetDataBaseItemInterface::toolTip() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'toolTip' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK36QDesignerWidgetDataBaseItemInterface7toolTipEv',
    )

  @AbstractCute
  def whatsThis(self) -> str:
    """
    Qt's 'QString QDesignerWidgetDataBaseItemInterface::whatsThis() const',
    an abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().whatsThis()': Qt has
      no 'whatsThis' of its own to run.
    """
    #  QString QDesignerWidgetDataBaseItemInterface::whatsThis() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'whatsThis' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK36QDesignerWidgetDataBaseItemInterface9whatsThisEv',
    )

  @AbstractCute
  def includeFile(self) -> str:
    """
    Qt's 'QString QDesignerWidgetDataBaseItemInterface::includeFile() const',
    an abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().includeFile()': Qt
      has no 'includeFile' of its own to run.
    """
    #  QString QDesignerWidgetDataBaseItemInterface::includeFile() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'includeFile' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK36QDesignerWidgetDataBaseItemInterface11includeFileEv',
    )

  @AbstractCute
  def icon(self) -> QIcon:
    """
    Qt's 'QIcon QDesignerWidgetDataBaseItemInterface::icon() const', an
    abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html#icon

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().icon()': Qt has no
      'icon' of its own to run.
    """
    #  QIcon QDesignerWidgetDataBaseItemInterface::icon() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'icon' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK36QDesignerWidgetDataBaseItemInterface4iconEv',
    )
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  @AbstractCute
  def isCompat(self) -> bool:
    """
    Qt's 'bool QDesignerWidgetDataBaseItemInterface::isCompat() const', an
    abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html#isCompat

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().isCompat()': Qt has
      no 'isCompat' of its own to run.
    """
    #  bool QDesignerWidgetDataBaseItemInterface::isCompat() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'isCompat' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK36QDesignerWidgetDataBaseItemInterface8isCompatEv',
    )

  @AbstractCute
  def isContainer(self) -> bool:
    """
    Qt's 'bool QDesignerWidgetDataBaseItemInterface::isContainer() const', an
    abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().isContainer()': Qt
      has no 'isContainer' of its own to run.
    """
    #  bool QDesignerWidgetDataBaseItemInterface::isContainer() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'isContainer' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK36QDesignerWidgetDataBaseItemInterface11isContainerEv',
    )

  @AbstractCute
  def isCustom(self) -> bool:
    """
    Qt's 'bool QDesignerWidgetDataBaseItemInterface::isCustom() const', an
    abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html#isCustom

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().isCustom()': Qt has
      no 'isCustom' of its own to run.
    """
    #  bool QDesignerWidgetDataBaseItemInterface::isCustom() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'isCustom' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK36QDesignerWidgetDataBaseItemInterface8isCustomEv',
    )

  @AbstractCute
  def pluginPath(self) -> str:
    """
    Qt's 'QString QDesignerWidgetDataBaseItemInterface::pluginPath() const',
    an abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().pluginPath()': Qt has
      no 'pluginPath' of its own to run.
    """
    #  QString QDesignerWidgetDataBaseItemInterface::pluginPath() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'pluginPath' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK36QDesignerWidgetDataBaseItemInterface10pluginPathEv',
    )

  @AbstractCute
  def isPromoted(self) -> bool:
    """
    Qt's 'bool QDesignerWidgetDataBaseItemInterface::isPromoted() const', an
    abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().isPromoted()': Qt has
      no 'isPromoted' of its own to run.
    """
    #  bool QDesignerWidgetDataBaseItemInterface::isPromoted() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'isPromoted' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK36QDesignerWidgetDataBaseItemInterface10isPromotedEv',
    )

  @AbstractCute
  def extends(self) -> str:
    """
    Qt's 'QString QDesignerWidgetDataBaseItemInterface::extends() const', an
    abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html#extends

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().extends()': Qt has no
      'extends' of its own to run.
    """
    #  QString QDesignerWidgetDataBaseItemInterface::extends() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'extends' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK36QDesignerWidgetDataBaseItemInterface7extendsEv',
    )

  @AbstractCute
  def defaultPropertyValues(self) -> QList[QVariant]:
    """
    Qt's 'QList<QVariant>
    QDesignerWidgetDataBaseItemInterface::defaultPropertyValues() const', an
    abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Returns
    -------

    QList[QVariant]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as
      'super().defaultPropertyValues()': Qt has no 'defaultPropertyValues' of
      its own to run.
    """
    #  QList<QVariant>
    #      QDesignerWidgetDataBaseItemInterface::defaultPropertyValues()
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'defaultPropertyValues' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK36QDesignerWidgetDataBaseItemInterface21defaultPropertyV'
        'aluesEv',
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @AbstractCute
  def setName(self, name: str) -> None:
    """
    Qt's 'void QDesignerWidgetDataBaseItemInterface::setName(const QString
    &name)', an abstract method: a class built on
    QDesignerWidgetDataBaseItemInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().setName(name)': Qt
      has no 'setName' of its own to run.
    """
    #  void QDesignerWidgetDataBaseItemInterface::setName(const QString
    #      &name)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'setName' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN36QDesignerWidgetDataBaseItemInterface7setNameERK7QString',
        name,
    )

  @overload(str)
  @AbstractCute
  def setGroup(self, group: str) -> None:
    """
    Qt's 'void QDesignerWidgetDataBaseItemInterface::setGroup(const QString
    &group)', an abstract method: a class built on
    QDesignerWidgetDataBaseItemInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html#setGroup

    Parameters
    ----------

    group : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().setGroup(group)': Qt
      has no 'setGroup' of its own to run.
    """
    #  void QDesignerWidgetDataBaseItemInterface::setGroup(const QString
    #      &group)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'setGroup' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN36QDesignerWidgetDataBaseItemInterface8setGroupERK7QStrin'
        'g',
        group,
    )

  @overload(str)
  @AbstractCute
  def setToolTip(self, toolTip: str) -> None:
    """
    Qt's 'void QDesignerWidgetDataBaseItemInterface::setToolTip(const QString
    &toolTip)', an abstract method: a class built on
    QDesignerWidgetDataBaseItemInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Parameters
    ----------

    toolTip : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().setToolTip(toolTip)':
      Qt has no 'setToolTip' of its own to run.
    """
    #  void QDesignerWidgetDataBaseItemInterface::setToolTip(const QString
    #      &toolTip)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'setToolTip' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN36QDesignerWidgetDataBaseItemInterface10setToolTipERK7QSt'
        'ring',
        toolTip,
    )

  @overload(str)
  @AbstractCute
  def setWhatsThis(self, whatsThis: str) -> None:
    """
    Qt's 'void QDesignerWidgetDataBaseItemInterface::setWhatsThis(const
    QString &whatsThis)', an abstract method: a class built on
    QDesignerWidgetDataBaseItemInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Parameters
    ----------

    whatsThis : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as
      'super().setWhatsThis(whatsThis)': Qt has no 'setWhatsThis' of its own
      to run.
    """
    #  void QDesignerWidgetDataBaseItemInterface::setWhatsThis(const QString
    #      &whatsThis)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'setWhatsThis' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN36QDesignerWidgetDataBaseItemInterface12setWhatsThisERK7Q'
        'String',
        whatsThis,
    )

  @overload(str)
  @AbstractCute
  def setIncludeFile(self, includeFile: str) -> None:
    """
    Qt's 'void QDesignerWidgetDataBaseItemInterface::setIncludeFile(const
    QString &includeFile)', an abstract method: a class built on
    QDesignerWidgetDataBaseItemInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Parameters
    ----------

    includeFile : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as
      'super().setIncludeFile(includeFile)': Qt has no 'setIncludeFile' of
      its own to run.
    """
    #  void QDesignerWidgetDataBaseItemInterface::setIncludeFile(const
    #      QString &includeFile)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'setIncludeFile' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN36QDesignerWidgetDataBaseItemInterface14setIncludeFileERK'
        '7QString',
        includeFile,
    )

  @overload(QIcon)
  @AbstractCute
  def setIcon(self, icon: QIcon) -> None:
    """
    Qt's 'void QDesignerWidgetDataBaseItemInterface::setIcon(const QIcon
    &icon)', an abstract method: a class built on
    QDesignerWidgetDataBaseItemInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html#setIcon

    Parameters
    ----------

    icon : QIcon
      Passed on as a value: Qt reads the C++ QIcon, which stays Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().setIcon(icon)': Qt
      has no 'setIcon' of its own to run.
    """
    #  void QDesignerWidgetDataBaseItemInterface::setIcon(const QIcon &icon)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'setIcon' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN36QDesignerWidgetDataBaseItemInterface7setIconERK5QIcon',
        self._valueOf(icon),
    )

  @overload(bool)
  @AbstractCute
  def setCompat(self, compat: bool) -> None:
    """
    Qt's 'void QDesignerWidgetDataBaseItemInterface::setCompat(bool compat)',
    an abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Parameters
    ----------

    compat : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().setCompat(compat)':
      Qt has no 'setCompat' of its own to run.
    """
    #  void QDesignerWidgetDataBaseItemInterface::setCompat(bool compat)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'setCompat' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN36QDesignerWidgetDataBaseItemInterface9setCompatEb',
        compat,
    )

  @overload(bool)
  @AbstractCute
  def setContainer(self, container: bool) -> None:
    """
    Qt's 'void QDesignerWidgetDataBaseItemInterface::setContainer(bool
    container)', an abstract method: a class built on
    QDesignerWidgetDataBaseItemInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Parameters
    ----------

    container : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as
      'super().setContainer(container)': Qt has no 'setContainer' of its own
      to run.
    """
    #  void QDesignerWidgetDataBaseItemInterface::setContainer(bool
    #      container)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'setContainer' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN36QDesignerWidgetDataBaseItemInterface12setContainerEb',
        container,
    )

  @overload(bool)
  @AbstractCute
  def setCustom(self, custom: bool) -> None:
    """
    Qt's 'void QDesignerWidgetDataBaseItemInterface::setCustom(bool custom)',
    an abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Parameters
    ----------

    custom : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().setCustom(custom)':
      Qt has no 'setCustom' of its own to run.
    """
    #  void QDesignerWidgetDataBaseItemInterface::setCustom(bool custom)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'setCustom' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN36QDesignerWidgetDataBaseItemInterface9setCustomEb',
        custom,
    )

  @overload(str)
  @AbstractCute
  def setPluginPath(self, path: str) -> None:
    """
    Qt's 'void QDesignerWidgetDataBaseItemInterface::setPluginPath(const
    QString &path)', an abstract method: a class built on
    QDesignerWidgetDataBaseItemInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().setPluginPath(path)':
      Qt has no 'setPluginPath' of its own to run.
    """
    #  void QDesignerWidgetDataBaseItemInterface::setPluginPath(const QString
    #      &path)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'setPluginPath' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN36QDesignerWidgetDataBaseItemInterface13setPluginPathERK7'
        'QString',
        path,
    )

  @overload(bool)
  @AbstractCute
  def setPromoted(self, b: bool) -> None:
    """
    Qt's 'void QDesignerWidgetDataBaseItemInterface::setPromoted(bool b)', an
    abstract method: a class built on QDesignerWidgetDataBaseItemInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Parameters
    ----------

    b : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().setPromoted(b)': Qt
      has no 'setPromoted' of its own to run.
    """
    #  void QDesignerWidgetDataBaseItemInterface::setPromoted(bool b)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'setPromoted' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN36QDesignerWidgetDataBaseItemInterface11setPromotedEb', b,
    )

  @overload(str)
  @AbstractCute
  def setExtends(self, s: str) -> None:
    """
    Qt's 'void QDesignerWidgetDataBaseItemInterface::setExtends(const QString
    &s)', an abstract method: a class built on
    QDesignerWidgetDataBaseItemInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as 'super().setExtends(s)': Qt
      has no 'setExtends' of its own to run.
    """
    #  void QDesignerWidgetDataBaseItemInterface::setExtends(const QString
    #      &s)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'setExtends' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN36QDesignerWidgetDataBaseItemInterface10setExtendsERK7QSt'
        'ring',
        s,
    )

  @overload(QList[QVariant])
  @AbstractCute
  def setDefaultPropertyValues(self, list: QList[QVariant]) -> None:
    """
    Qt's 'void
    QDesignerWidgetDataBaseItemInterface::setDefaultPropertyValues(const
    QList<QVariant> &list)', an abstract method: a class built on
    QDesignerWidgetDataBaseItemInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html

    Parameters
    ----------

    list : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetDataBaseItemInterface, as
      'super().setDefaultPropertyValues(list)': Qt has no
      'setDefaultPropertyValues' of its own to run.
    """
    #  void QDesignerWidgetDataBaseItemInterface::setDefaultPropertyValues(
    #      const QList<QVariant> &list)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetDataBaseItemInterface has no
      'setDefaultPropertyValues' of its own: it is an abstract method,
      which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN36QDesignerWidgetDataBaseItemInterface24setDefaultPropert'
        'yValuesERK5QListI8QVariantE',
        self._valueOf(list),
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
    Notes what was given, for Qt's 'QDesignerWidgetDataBaseItemInterface::
    QDesignerWidgetDataBaseItemInterface()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetdatabaseiteminterface.html
    """
    #  QDesignerWidgetDataBaseItemInterface::
    #      QDesignerWidgetDataBaseItemInterface()
    self._noteCreation(
        QDesignerWidgetDataBaseItemInterface, lambda: Rituals.callFrom(
            'QtDesigner',
            'ritual_ZN36QDesignerWidgetDataBaseItemInterfaceC1Ev',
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


#  Qt's 'QList<QDesignerWidgetDataBaseItemInterface *>': the list of
#  QDesignerWidgetDataBaseItemInterface, which
#  'QList[QDesignerWidgetDataBaseItemInterface]' gives. It is made here, so
#  that there is one as soon as there can be a
#  QDesignerWidgetDataBaseItemInterface.
QList.createSpecialization(
    QDesignerWidgetDataBaseItemInterface, 'address',
    make='ritual_list_make_QDesignerWidgetDataBaseItemInterface_ptr',
    add='ritual_list_add_QDesignerWidgetDataBaseItemInterface_ptr',
    size='ritual_list_size_QDesignerWidgetDataBaseItemInterface_ptr',
    at='ritual_list_at_QDesignerWidgetDataBaseItemInterface_ptr',
    drop='ritual_list_drop_QDesignerWidgetDataBaseItemInterface_ptr',
)
