"""
QDesignerPropertySheetExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/propertysheet.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QDesignerPropertySheetExtension(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerPropertySheetExtension: a plain Python
  object standing in front of one C++ QDesignerPropertySheetExtension.

  What exists
  -----------

  Every function of Qt's QDesignerPropertySheetExtension that has a ritual
  and that Python can call so far, 16 names in all: 'count', 'indexOf',
  'propertyName', 'propertyGroup', 'setPropertyGroup', 'hasReset', 'reset',
  'isVisible', 'setVisible', 'isAttribute', 'setAttribute', 'property',
  'setProperty', 'isChanged', 'setChanged', 'isEnabled'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QDesignerPropertySheetExtension::~QDesignerPropertySheetExtension()':
    the destructor: Python never removes a C++
    QDesignerPropertySheetExtension.

  What has no ritual
  ------------------

  4 of the 22 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QDesignerPropertySheetExtension is created at the first use, not
    by 'QDesignerPropertySheetExtension(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerPropertySheetExtension.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerPropertySheetExtension'

  #  A C++ QDesignerPropertySheetExtension Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerPropertySheetExtension'

  #  The functions Qt calls itself that QDesignerPropertySheetExtension is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'count': (
          ('_ZNK31QDesignerPropertySheetExtension5countEv',
           ('int', 'number', ''),
           ()),
      ),
      'indexOf': (
          ('_ZNK31QDesignerPropertySheetExtension7indexOfERK7QString',
           ('int', 'number', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'propertyName': (
          ('_ZNK31QDesignerPropertySheetExtension12propertyNameEi',
           ('address', 'text', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'propertyGroup': (
          ('_ZNK31QDesignerPropertySheetExtension13propertyGroupEi',
           ('address', 'text', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'setPropertyGroup': (
          ('_ZN31QDesignerPropertySheetExtension16setPropertyGroupEiRK7QStr'
           'ing',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'text', ''),
           )),
      ),
      'hasReset': (
          ('_ZNK31QDesignerPropertySheetExtension8hasResetEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'reset': (
          ('_ZN31QDesignerPropertySheetExtension5resetEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'isVisible': (
          ('_ZNK31QDesignerPropertySheetExtension9isVisibleEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'setVisible': (
          ('_ZN31QDesignerPropertySheetExtension10setVisibleEib',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('bool', 'number', ''),
           )),
      ),
      'isAttribute': (
          ('_ZNK31QDesignerPropertySheetExtension11isAttributeEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'setAttribute': (
          ('_ZN31QDesignerPropertySheetExtension12setAttributeEib',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('bool', 'number', ''),
           )),
      ),
      'property': (
          ('_ZNK31QDesignerPropertySheetExtension8propertyEi',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('int', 'number', ''),
           )),
      ),
      'setProperty': (
          ('_ZN31QDesignerPropertySheetExtension11setPropertyEiRK8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'isChanged': (
          ('_ZNK31QDesignerPropertySheetExtension9isChangedEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'setChanged': (
          ('_ZN31QDesignerPropertySheetExtension10setChangedEib',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('bool', 'number', ''),
           )),
      ),
      'isEnabled': (
          ('_ZNK31QDesignerPropertySheetExtension9isEnabledEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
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

  @AbstractCute
  def count(self) -> int:
    """
    Qt's 'int QDesignerPropertySheetExtension::count() const', an abstract
    method: a class built on QDesignerPropertySheetExtension writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#count

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().count()': Qt has no
      'count' of its own to run.
    """
    #  int QDesignerPropertySheetExtension::count() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no 'count' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK31QDesignerPropertySheetExtension5countEv',
    )

  @overload(str)
  @AbstractCute
  def indexOf(self, name: str) -> int:
    """
    Qt's 'int QDesignerPropertySheetExtension::indexOf(const QString &name)
    const', an abstract method: a class built on
    QDesignerPropertySheetExtension writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#indexOf

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().indexOf(name)': Qt has no
      'indexOf' of its own to run.
    """
    #  int QDesignerPropertySheetExtension::indexOf(const QString &name)
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no 'indexOf'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK31QDesignerPropertySheetExtension7indexOfERK7QString',
        name,
    )

  @overload(int)
  @AbstractCute
  def propertyName(self, index: int) -> str:
    """
    Qt's 'QString QDesignerPropertySheetExtension::propertyName(int index)
    const', an abstract method: a class built on
    QDesignerPropertySheetExtension writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#propertyName

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().propertyName(index)': Qt
      has no 'propertyName' of its own to run.
    """
    #  QString QDesignerPropertySheetExtension::propertyName(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no
      'propertyName' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK31QDesignerPropertySheetExtension12propertyNameEi', index,
    )

  @overload(int)
  @AbstractCute
  def propertyGroup(self, index: int) -> str:
    """
    Qt's 'QString QDesignerPropertySheetExtension::propertyGroup(int index)
    const', an abstract method: a class built on
    QDesignerPropertySheetExtension writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#propertyGroup

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().propertyGroup(index)': Qt
      has no 'propertyGroup' of its own to run.
    """
    #  QString QDesignerPropertySheetExtension::propertyGroup(int index)
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no
      'propertyGroup' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK31QDesignerPropertySheetExtension13propertyGroupEi',
        index,
    )

  @overload(int)
  @AbstractCute
  def hasReset(self, index: int) -> bool:
    """
    Qt's 'bool QDesignerPropertySheetExtension::hasReset(int index) const',
    an abstract method: a class built on QDesignerPropertySheetExtension
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#hasReset

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().hasReset(index)': Qt has
      no 'hasReset' of its own to run.
    """
    #  bool QDesignerPropertySheetExtension::hasReset(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no 'hasReset'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK31QDesignerPropertySheetExtension8hasResetEi', index,
    )

  @overload(int)
  @AbstractCute
  def isVisible(self, index: int) -> bool:
    """
    Qt's 'bool QDesignerPropertySheetExtension::isVisible(int index) const',
    an abstract method: a class built on QDesignerPropertySheetExtension
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#isVisible

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().isVisible(index)': Qt has
      no 'isVisible' of its own to run.
    """
    #  bool QDesignerPropertySheetExtension::isVisible(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no
      'isVisible' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK31QDesignerPropertySheetExtension9isVisibleEi', index,
    )

  @overload(int)
  @AbstractCute
  def isAttribute(self, index: int) -> bool:
    """
    Qt's 'bool QDesignerPropertySheetExtension::isAttribute(int index)
    const', an abstract method: a class built on
    QDesignerPropertySheetExtension writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#isAttribute

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().isAttribute(index)': Qt
      has no 'isAttribute' of its own to run.
    """
    #  bool QDesignerPropertySheetExtension::isAttribute(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no
      'isAttribute' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK31QDesignerPropertySheetExtension11isAttributeEi', index,
    )

  @overload(int)
  @AbstractCute
  def property(self, index: int) -> QVariant:
    """
    Qt's 'QVariant QDesignerPropertySheetExtension::property(int index)
    const', an abstract method: a class built on
    QDesignerPropertySheetExtension writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#property

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().property(index)': Qt has
      no 'property' of its own to run.
    """
    #  QVariant QDesignerPropertySheetExtension::property(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no 'property'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK31QDesignerPropertySheetExtension8propertyEi', index,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(int)
  @AbstractCute
  def isChanged(self, index: int) -> bool:
    """
    Qt's 'bool QDesignerPropertySheetExtension::isChanged(int index) const',
    an abstract method: a class built on QDesignerPropertySheetExtension
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#isChanged

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().isChanged(index)': Qt has
      no 'isChanged' of its own to run.
    """
    #  bool QDesignerPropertySheetExtension::isChanged(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no
      'isChanged' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK31QDesignerPropertySheetExtension9isChangedEi', index,
    )

  @overload(int)
  @AbstractCute
  def isEnabled(self, index: int) -> bool:
    """
    Qt's 'bool QDesignerPropertySheetExtension::isEnabled(int index) const',
    an abstract method: a class built on QDesignerPropertySheetExtension
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#isEnabled

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().isEnabled(index)': Qt has
      no 'isEnabled' of its own to run.
    """
    #  bool QDesignerPropertySheetExtension::isEnabled(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no
      'isEnabled' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK31QDesignerPropertySheetExtension9isEnabledEi', index,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, str)
  @AbstractCute
  def setPropertyGroup(self, index: int, group: str) -> None:
    """
    Qt's 'void QDesignerPropertySheetExtension::setPropertyGroup(int index,
    const QString &group)', an abstract method: a class built on
    QDesignerPropertySheetExtension writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    group : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().setPropertyGroup(index,
      group)': Qt has no 'setPropertyGroup' of its own to run.
    """
    #  void QDesignerPropertySheetExtension::setPropertyGroup(int index,
    #      const QString &group)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no
      'setPropertyGroup' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN31QDesignerPropertySheetExtension16setPropertyGroupEiRK7Q'
        'String',
        index, group,
    )

  @overload(int, bool)
  @AbstractCute
  def setVisible(self, index: int, b: bool) -> None:
    """
    Qt's 'void QDesignerPropertySheetExtension::setVisible(int index, bool
    b)', an abstract method: a class built on QDesignerPropertySheetExtension
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#setVisible

    Parameters
    ----------

    index : int
      Passed on as it is.

    b : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().setVisible(index, b)': Qt
      has no 'setVisible' of its own to run.
    """
    #  void QDesignerPropertySheetExtension::setVisible(int index, bool b)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no
      'setVisible' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN31QDesignerPropertySheetExtension10setVisibleEib',
        index, b,
    )

  @overload(int, bool)
  @AbstractCute
  def setAttribute(self, index: int, b: bool) -> None:
    """
    Qt's 'void QDesignerPropertySheetExtension::setAttribute(int index, bool
    b)', an abstract method: a class built on QDesignerPropertySheetExtension
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#setAttribute

    Parameters
    ----------

    index : int
      Passed on as it is.

    b : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().setAttribute(index, b)':
      Qt has no 'setAttribute' of its own to run.
    """
    #  void QDesignerPropertySheetExtension::setAttribute(int index, bool b)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no
      'setAttribute' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN31QDesignerPropertySheetExtension12setAttributeEib',
        index, b,
    )

  @overload(int, QVariant)
  @AbstractCute
  def setProperty(self, index: int, value: QVariant) -> None:
    """
    Qt's 'void QDesignerPropertySheetExtension::setProperty(int index, const
    QVariant &value)', an abstract method: a class built on
    QDesignerPropertySheetExtension writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#setProperty

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().setProperty(index,
      value)': Qt has no 'setProperty' of its own to run.
    """
    #  void QDesignerPropertySheetExtension::setProperty(int index, const
    #      QVariant &value)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no
      'setProperty' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN31QDesignerPropertySheetExtension11setPropertyEiRK8QVaria'
        'nt',
        index, self._valueOf(value),
    )

  @overload(int, bool)
  @AbstractCute
  def setChanged(self, index: int, changed: bool) -> None:
    """
    Qt's 'void QDesignerPropertySheetExtension::setChanged(int index, bool
    changed)', an abstract method: a class built on
    QDesignerPropertySheetExtension writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#setChanged

    Parameters
    ----------

    index : int
      Passed on as it is.

    changed : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().setChanged(index,
      changed)': Qt has no 'setChanged' of its own to run.
    """
    #  void QDesignerPropertySheetExtension::setChanged(int index, bool
    #      changed)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no
      'setChanged' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN31QDesignerPropertySheetExtension10setChangedEib',
        index, changed,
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
    'QDesignerPropertySheetExtension::QDesignerPropertySheetExtension()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html
    """
    #  QDesignerPropertySheetExtension::QDesignerPropertySheetExtension()
    self._noteCreation(
        QDesignerPropertySheetExtension, lambda: Rituals.callFrom(
            'QtDesigner', 'ritual_ZN31QDesignerPropertySheetExtensionC1Ev',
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

  @overload(int)
  @AbstractCute
  def reset(self, index: int) -> bool:
    """
    Qt's 'bool QDesignerPropertySheetExtension::reset(int index)', an
    abstract method: a class built on QDesignerPropertySheetExtension writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerpropertysheetextension.html#reset

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerPropertySheetExtension, as 'super().reset(index)': Qt has no
      'reset' of its own to run.
    """
    #  bool QDesignerPropertySheetExtension::reset(int index)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerPropertySheetExtension has no 'reset' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN31QDesignerPropertySheetExtension5resetEi', index,
    )
