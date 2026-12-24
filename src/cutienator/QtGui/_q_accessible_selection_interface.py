"""
QAccessibleSelectionInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost, save
#  '__ugly_class__', written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals, SoughtUgly
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAccessibleInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAccessibleInterface = WAIT['QAccessibleInterface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAccessibleSelectionInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAccessibleSelectionInterface: a plain Python object
  standing in front of one C++ QAccessibleSelectionInterface.

  What exists
  -----------

  Every function of Qt's QAccessibleSelectionInterface that has a ritual and
  that Python can call so far, 8 names in all: 'selectedItemCount',
  'selectedItems', 'selectedItem', 'isSelected', 'select', 'unselect',
  'selectAll', 'clear'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessibleSelectionInterface::~QAccessibleSelectionInterface()':
    the destructor: Python never removes a C++ QAccessibleSelectionInterface.

  What has no ritual
  ------------------

  4 of the 14 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QAccessibleSelectionInterface is created at the first use, not by
    'QAccessibleSelectionInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleSelectionInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleSelectionInterface'
  #  It goes with the QAccessibleInterface that gave it (2026-12-24, the
  #  ledger's P269).
  __ugly_class__ = SoughtUgly

  #  A C++ QAccessibleSelectionInterface Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleSelectionInterface'

  #  The functions Qt calls itself that QAccessibleSelectionInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'selectedItemCount': (
          ('_ZNK29QAccessibleSelectionInterface17selectedItemCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'selectedItems': (
          ('_ZNK29QAccessibleSelectionInterface13selectedItemsEv',
           ('address', 'list', 'QList|QtGui:QAccessibleInterface'),
           ()),
      ),
      'selectedItem': (
          ('_ZNK29QAccessibleSelectionInterface12selectedItemEi',
           ('address', 'address', 'QtGui:QAccessibleInterface'),
           (
               ('int', 'number', ''),
           )),
      ),
      'isSelected': (
          ('_ZNK29QAccessibleSelectionInterface10isSelectedEP20QAccessibleI'
           'nterface',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QAccessibleInterface'),
           )),
      ),
      'select': (
          ('_ZN29QAccessibleSelectionInterface6selectEP20QAccessibleInterfa'
           'ce',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QAccessibleInterface'),
           )),
      ),
      'unselect': (
          ('_ZN29QAccessibleSelectionInterface8unselectEP20QAccessibleInter'
           'face',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QAccessibleInterface'),
           )),
      ),
      'selectAll': (
          ('_ZN29QAccessibleSelectionInterface9selectAllEv',
           ('bool', 'number', ''),
           ()),
      ),
      'clear': (
          ('_ZN29QAccessibleSelectionInterface5clearEv',
           ('bool', 'number', ''),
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
  def selectedItemCount(self) -> int:
    """
    Qt's 'int QAccessibleSelectionInterface::selectedItemCount() const', an
    abstract method: a class built on QAccessibleSelectionInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleselectioninterface.html

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleSelectionInterface, as 'super().selectedItemCount()': Qt has
      no 'selectedItemCount' of its own to run.
    """
    #  int QAccessibleSelectionInterface::selectedItemCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleSelectionInterface has no
      'selectedItemCount' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK29QAccessibleSelectionInterface17selectedItemCountEv',
    )

  @AbstractCute
  def selectedItems(self) -> QList[QAccessibleInterface]:
    """
    Qt's 'QList<QAccessibleInterface *>
    QAccessibleSelectionInterface::selectedItems() const', an abstract
    method: a class built on QAccessibleSelectionInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleselectioninterface.html#selectedItems

    Returns
    -------

    QList[QAccessibleInterface]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleSelectionInterface, as 'super().selectedItems()': Qt has no
      'selectedItems' of its own to run.
    """
    #  QList<QAccessibleInterface *>
    #      QAccessibleSelectionInterface::selectedItems() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleSelectionInterface has no
      'selectedItems' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK29QAccessibleSelectionInterface13selectedItemsEv',
    )
    from . import QAccessibleInterface
    return QList[QAccessibleInterface]._cuteOwning(address)

  @overload(int)
  def selectedItem(
      self,
      selectionIndex: int,
  ) -> Optional[QAccessibleInterface]:
    """
    Calls Qt's 'QAccessibleInterface
    *QAccessibleSelectionInterface::selectedItem(int selectionIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleselectioninterface.html#selectedItem

    Parameters
    ----------

    selectionIndex : int
      Passed on as it is.

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleInterface *QAccessibleSelectionInterface::selectedItem(int
    #      selectionIndex) const
    ritual = 'ritual_ZNK29QAccessibleSelectionInterface12selectedItemEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK29QAccessibleSelectionInterface12selectedItemEi')
    address = self.uglySide.call(ritual, selectionIndex)
    from . import QAccessibleInterface
    return QAccessibleInterface._cuteAt(address)

  @overload(QAccessibleInterface)
  @overload(NoneType)
  def isSelected(self, childItem: Optional[QAccessibleInterface]) -> bool:
    """
    Calls Qt's 'bool
    QAccessibleSelectionInterface::isSelected(QAccessibleInterface
    *childItem) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleselectioninterface.html#isSelected

    Parameters
    ----------

    childItem : Optional[QAccessibleInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAccessibleSelectionInterface::isSelected(QAccessibleInterface
    #      *childItem) const
    ritual = (
        'ritual_ZNK29QAccessibleSelectionInterface10isSelectedEP20QAccessib'
        'leInterface')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK29QAccessibleSelectionInterface10isSelectedEP20QAc'
          'cessibleInterface')
    return self.uglySide.call(ritual, self._addressOf(childItem))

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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAccessibleSelectionInterface::QAccessibleSelectionInterface()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleselectioninterface.html
    """
    #  QAccessibleSelectionInterface::QAccessibleSelectionInterface()
    self._noteCreation(
        QAccessibleSelectionInterface, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN29QAccessibleSelectionInterfaceC1Ev',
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

  @overload(QAccessibleInterface)
  @overload(NoneType)
  @AbstractCute
  def select(self, childItem: Optional[QAccessibleInterface]) -> bool:
    """
    Qt's 'bool QAccessibleSelectionInterface::select(QAccessibleInterface
    *childItem)', an abstract method: a class built on
    QAccessibleSelectionInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleselectioninterface.html#select

    Parameters
    ----------

    childItem : Optional[QAccessibleInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleSelectionInterface, as 'super().select(childItem)': Qt has
      no 'select' of its own to run.
    """
    #  bool QAccessibleSelectionInterface::select(QAccessibleInterface
    #      *childItem)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleSelectionInterface has no 'select' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN29QAccessibleSelectionInterface6selectEP20QAccessibleInte'
        'rface',
        self._addressOf(childItem),
    )

  @overload(QAccessibleInterface)
  @overload(NoneType)
  @AbstractCute
  def unselect(self, childItem: Optional[QAccessibleInterface]) -> bool:
    """
    Qt's 'bool QAccessibleSelectionInterface::unselect(QAccessibleInterface
    *childItem)', an abstract method: a class built on
    QAccessibleSelectionInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleselectioninterface.html#unselect

    Parameters
    ----------

    childItem : Optional[QAccessibleInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleSelectionInterface, as 'super().unselect(childItem)': Qt has
      no 'unselect' of its own to run.
    """
    #  bool QAccessibleSelectionInterface::unselect(QAccessibleInterface
    #      *childItem)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleSelectionInterface has no 'unselect'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN29QAccessibleSelectionInterface8unselectEP20QAccessibleIn'
        'terface',
        self._addressOf(childItem),
    )

  @AbstractCute
  def selectAll(self) -> bool:
    """
    Qt's 'bool QAccessibleSelectionInterface::selectAll()', an abstract
    method: a class built on QAccessibleSelectionInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleselectioninterface.html#selectAll

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleSelectionInterface, as 'super().selectAll()': Qt has no
      'selectAll' of its own to run.
    """
    #  bool QAccessibleSelectionInterface::selectAll()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleSelectionInterface has no 'selectAll'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN29QAccessibleSelectionInterface9selectAllEv',
    )

  @AbstractCute
  def clear(self) -> bool:
    """
    Qt's 'bool QAccessibleSelectionInterface::clear()', an abstract method: a
    class built on QAccessibleSelectionInterface writes it, and Qt calls what
    it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleselectioninterface.html#clear

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleSelectionInterface, as 'super().clear()': Qt has no 'clear'
      of its own to run.
    """
    #  bool QAccessibleSelectionInterface::clear()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleSelectionInterface has no 'clear' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN29QAccessibleSelectionInterface5clearEv',
    )
