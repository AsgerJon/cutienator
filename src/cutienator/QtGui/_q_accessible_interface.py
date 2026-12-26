"""
QAccessibleInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost, save
#  'relations', written by hand on 2026-12-06 and again on 2026-12-12,
#  '_handRelationsToQt', '__virtual_functions__', '__doc__', written by hand
#  on 2026-12-12, and '__virtual_turns__', written by hand on 2026-12-14, and
#  '__ugly_class__', written by hand on 2026-12-24, and '_cuteAt', written by
#  hand on 2026-12-24, and 'textInterface', written by hand on 2026-12-24,
#  and 'editableTextInterface', written by hand on 2026-12-24, and
#  'valueInterface', written by hand on 2026-12-24, and 'actionInterface',
#  written by hand on 2026-12-24, and 'imageInterface', written by hand on
#  2026-12-24, and 'tableInterface', written by hand on 2026-12-24, and
#  'tableCellInterface', written by hand on 2026-12-24, and
#  'hyperlinkInterface', written by hand on 2026-12-24, and
#  'selectionInterface', written by hand on 2026-12-24, and
#  'attributesInterface', written by hand on 2026-12-24, and
#  'viewportInterface', written by hand on 2026-12-24, and
#  '__said_by_address__', written by hand on 2026-12-26 (the ledger's P343),
#  and 'childAt', '_needChildren', written by hand on 2026-12-26 (the
#  ledger's P361), and kept by hand; see bin/dev_tooling/by_hand.txt. Taken
#  out by hand on 2026-12-12: '__virtual_left_out__', which held the function
#  relations alone, now among the virtual functions.
from __future__ import annotations

import builtins
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.waitaminute import TypeException
from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute
from ..occult import AccessibleUgly, Rituals
from ..QtCore import QHash, QList
from . import QAccessible

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Optional, Tuple

  from ..QtCore import QObject, QRect
  from . import QAccessibleActionInterface, QAccessibleAttributesInterface
  from . import QAccessibleEditableTextInterface
  from . import QAccessibleHyperlinkInterface, QAccessibleImageInterface
  from . import QAccessibleSelectionInterface, QAccessibleTableCellInterface
  from . import QAccessibleTableInterface, QAccessibleTextInterface
  from . import QAccessibleValueInterface, QAccessibleViewportInterface
  from . import QColor, QWindow

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAccessibleInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAccessibleInterface: a plain Python object standing
  in front of one C++ QAccessibleInterface.

  What exists
  -----------

  Every function of Qt's QAccessibleInterface that has a ritual and that
  Python can call so far, 30 names in all: 'isValid', 'object', 'window',
  'focusChild', 'childAt', 'parent', 'child', 'childCount', 'indexOfChild',
  'text', 'setText', 'rect', 'role', 'state', 'foregroundColor',
  'backgroundColor', 'textInterface', 'editableTextInterface',
  'valueInterface', 'actionInterface', 'imageInterface', 'tableInterface',
  'tableCellInterface', 'hyperlinkInterface', 'selectionInterface',
  'attributesInterface', 'viewportInterface', 'virtual_hook',
  'interface_cast', 'relations'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessibleInterface::~QAccessibleInterface()': the destructor:
    Python never removes a C++ QAccessibleInterface.

  What has no ritual
  ------------------

  4 of the 36 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QAccessibleInterface is created at the first use, not by
    'QAccessibleInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleInterface.
  - Qt's 'relations', which gives a QList of std::pair, is written by
    hand: it gives a list of Python of tuples, each the cute interface and
    the relation, as 'for other, relation in interface.relations(): ...'.
    A class of a program writes it anew in the same shape, giving such a
    list, or any iterable of such pairs, and Qt calls what it wrote; see
    '_handRelationsToQt' and '__virtual_turns__'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteAt(cls, address: Optional[int]) -> Optional[Any]:
    """Gives the cute object standing for the one at an address, as
    'CuteMixin._cuteAt', and notes the number Qt has it under; see
    'AccessibleUgly'. Written by hand on 2026-12-24 (the ledger's P269)."""
    found = super()._cuteAt(address)
    if found is not None:
      found.uglySide.noteNumber()
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleInterface'

  #  C++ writes one into a QDebug by its address: the package that knows the
  #  type of that, and the class; see 'QDebug._byAddress'. By hand on
  #  2026-12-26 (the ledger's P343).
  __said_by_address__ = ('QtGui', 'QAccessibleInterface')

  #  Qt has each under a number and removes it with nobody told; see
  #  'AccessibleUgly' (2026-12-24, the ledger's P269).
  __ugly_class__ = AccessibleUgly

  #  A C++ QAccessibleInterface Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleInterface'

  #  Written by hand on 2026-12-14 (the ledger's P55): where Qt calls
  #  'relations' of a class of a program, C++ calls '_handRelationsToQt',
  #  which calls what the program wrote and gives the address of the list
  #  of C++ made of what it gave: Qt takes back a QList of std::pair, which
  #  no cute class holds, and 'CuteMixin' has no kind for one; see
  #  'CuteMixin._createTakenCall'. Until then the class wrote
  #  '_createTakenCall' anew for it, and what was said of a call named
  #  '_handRelationsToQt' and not the function of the program.
  __virtual_turns__ = {'relations': '_handRelationsToQt'}

  #  The functions Qt calls itself that QAccessibleInterface is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'isValid': (
          ('_ZNK20QAccessibleInterface7isValidEv',
           ('bool', 'number', ''),
           ()),
      ),
      'object': (
          ('_ZNK20QAccessibleInterface6objectEv',
           ('address', 'address', 'QtCore:QObject'),
           ()),
      ),
      'window': (
          ('_ZNK20QAccessibleInterface6windowEv',
           ('address', 'address', 'QtGui:QWindow'),
           ()),
      ),
      'focusChild': (
          ('_ZNK20QAccessibleInterface10focusChildEv',
           ('address', 'address', 'QtGui:QAccessibleInterface'),
           ()),
      ),
      'childAt': (
          ('_ZNK20QAccessibleInterface7childAtEii',
           ('address', 'address', 'QtGui:QAccessibleInterface'),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'parent': (
          ('_ZNK20QAccessibleInterface6parentEv',
           ('address', 'address', 'QtGui:QAccessibleInterface'),
           ()),
      ),
      'child': (
          ('_ZNK20QAccessibleInterface5childEi',
           ('address', 'address', 'QtGui:QAccessibleInterface'),
           (
               ('int', 'number', ''),
           )),
      ),
      'childCount': (
          ('_ZNK20QAccessibleInterface10childCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'indexOfChild': (
          ('_ZNK20QAccessibleInterface12indexOfChildEPKS_',
           ('int', 'number', ''),
           (
               ('address', 'address', 'QtGui:QAccessibleInterface'),
           )),
      ),
      'text': (
          ('_ZNK20QAccessibleInterface4textEN11QAccessible4TextE',
           ('address', 'text', ''),
           (
               ('int', 'enum', 'QtGui:QAccessible.Text'),
           )),
      ),
      'setText': (
          ('_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QStrin'
           'g',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtGui:QAccessible.Text'),
               ('address', 'text', ''),
           )),
      ),
      'rect': (
          ('_ZNK20QAccessibleInterface4rectEv',
           ('address', 'value', 'QtCore:QRect'),
           ()),
      ),
      'role': (
          ('_ZNK20QAccessibleInterface4roleEv',
           ('int', 'enum', 'QtGui:QAccessible.Role'),
           ()),
      ),
      'state': (
          ('_ZNK20QAccessibleInterface5stateEv',
           ('address', 'value', 'QtGui:QAccessible.State'),
           ()),
      ),
      'foregroundColor': (
          ('_ZNK20QAccessibleInterface15foregroundColorEv',
           ('address', 'value', 'QtGui:QColor'),
           ()),
      ),
      'backgroundColor': (
          ('_ZNK20QAccessibleInterface15backgroundColorEv',
           ('address', 'value', 'QtGui:QColor'),
           ()),
      ),
      'virtual_hook': (
          ('_ZN20QAccessibleInterface12virtual_hookEiPv',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'memory', ''),
           )),
      ),
      'interface_cast': (
          ('_ZN20QAccessibleInterface14interface_castEN11QAccessible13Inter'
           'faceTypeE',
           ('address', 'memory', ''),
           (
               ('int', 'enum', 'QtGui:QAccessible.InterfaceType'),
           )),
      ),
      #  Written by hand on 2026-12-12: the program writes 'relations' in
      #  the shape of its cute function, giving a list of tuples; C++
      #  calls '_handRelationsToQt' in its place, which gives the address
      #  of the list of C++ made of them; see '__virtual_turns__'.
      'relations': (
          ('_ZNK20QAccessibleInterface9relationsE6QFlagsIN11QAccessible12Re'
           'lationFlagEE',
           ('address', 'memory', ''),
           (
               ('unsigned int', 'flags', 'QtGui:QAccessible.RelationFlag'),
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
  def isValid(self) -> bool:
    """
    Qt's 'bool QAccessibleInterface::isValid() const', an abstract method: a
    class built on QAccessibleInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#isValid

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleInterface, as 'super().isValid()': Qt has no 'isValid' of
      its own to run.
    """
    #  bool QAccessibleInterface::isValid() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleInterface has no 'isValid' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK20QAccessibleInterface7isValidEv')

  @AbstractCute
  def object(self) -> Optional[QObject]:
    """
    Qt's 'QObject *QAccessibleInterface::object() const', an abstract method:
    a class built on QAccessibleInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#object

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleInterface, as 'super().object()': Qt has no 'object' of its
      own to run.
    """
    #  QObject *QAccessibleInterface::object() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleInterface has no 'object' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK20QAccessibleInterface6objectEv')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def window(self) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QAccessibleInterface::window() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#window

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QAccessibleInterface::window() const
    ritual = 'ritual_ZNK20QAccessibleInterface6windowEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QAccessibleInterface6windowEv'
    address = self.uglySide.call(ritual)
    from . import QWindow
    return QWindow._cuteAt(address)

  def focusChild(self) -> Optional[QAccessibleInterface]:
    """
    Calls Qt's 'QAccessibleInterface *QAccessibleInterface::focusChild()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#focusChild

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleInterface *QAccessibleInterface::focusChild() const
    ritual = 'ritual_ZNK20QAccessibleInterface10focusChildEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QAccessibleInterface10focusChildEv'
    address = self.uglySide.call(ritual)
    return QAccessibleInterface._cuteAt(address)

  @overload(int, int)
  @AbstractCute
  def childAt(self, x: int, y: int) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleInterface::childAt(int x, int y)
    const', an abstract method: a class built on QAccessibleInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#childAt

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleInterface, as 'super().childAt(x, y)': Qt has no 'childAt'
      of its own to run.

    RuntimeError
      See '_needChildren'.
    """
    #  QAccessibleInterface *QAccessibleInterface::childAt(int x, int y)
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleInterface has no 'childAt' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    from ..QtCore import QCoreApplication
    if self.object() is QCoreApplication.instance() is not None:
      self._needChildren()
    address = self.uglySide.call(
        'ritual_ZNK20QAccessibleInterface7childAtEii', x, y,
    )
    return QAccessibleInterface._cuteAt(address)

  @AbstractCute
  def parent(self) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleInterface::parent() const', an
    abstract method: a class built on QAccessibleInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#parent

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleInterface, as 'super().parent()': Qt has no 'parent' of its
      own to run.
    """
    #  QAccessibleInterface *QAccessibleInterface::parent() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleInterface has no 'parent' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK20QAccessibleInterface6parentEv')
    return QAccessibleInterface._cuteAt(address)

  @overload(int)
  @AbstractCute
  def child(self, index: int) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleInterface::child(int index)
    const', an abstract method: a class built on QAccessibleInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#child

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleInterface, as 'super().child(index)': Qt has no 'child' of
      its own to run.
    """
    #  QAccessibleInterface *QAccessibleInterface::child(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleInterface has no 'child' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK20QAccessibleInterface5childEi', index,
    )
    return QAccessibleInterface._cuteAt(address)

  @AbstractCute
  def childCount(self) -> int:
    """
    Qt's 'int QAccessibleInterface::childCount() const', an abstract method:
    a class built on QAccessibleInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#childCount

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleInterface, as 'super().childCount()': Qt has no 'childCount'
      of its own to run.
    """
    #  int QAccessibleInterface::childCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleInterface has no 'childCount' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK20QAccessibleInterface10childCountEv',
    )

  @overload(THIS)
  @overload(NoneType)
  @AbstractCute
  def indexOfChild(self, child: Optional[QAccessibleInterface]) -> int:
    """
    Qt's 'int QAccessibleInterface::indexOfChild(const QAccessibleInterface
    *a0) const', an abstract method: a class built on QAccessibleInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#indexOfChild

    Parameters
    ----------

    child : Optional[QAccessibleInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleInterface, as 'super().indexOfChild(child)': Qt has no
      'indexOfChild' of its own to run.
    """
    #  int QAccessibleInterface::indexOfChild(const QAccessibleInterface *a0)
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleInterface has no 'indexOfChild' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK20QAccessibleInterface12indexOfChildEPKS_',
        self._addressOf(child),
    )

  @overload(QAccessible.Text)
  @AbstractCute
  def text(self, t: QAccessible.Text) -> str:
    """
    Qt's 'QString QAccessibleInterface::text(QAccessible::Text t) const', an
    abstract method: a class built on QAccessibleInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#text

    Parameters
    ----------

    t : QAccessible.Text
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleInterface, as 'super().text(t)': Qt has no 'text' of its own
      to run.
    """
    #  QString QAccessibleInterface::text(QAccessible::Text t) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleInterface has no 'text' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK20QAccessibleInterface4textEN11QAccessible4TextE',
        t.value,
    )

  @AbstractCute
  def rect(self) -> QRect:
    """
    Qt's 'QRect QAccessibleInterface::rect() const', an abstract method: a
    class built on QAccessibleInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#rect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleInterface, as 'super().rect()': Qt has no 'rect' of its own
      to run.
    """
    #  QRect QAccessibleInterface::rect() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleInterface has no 'rect' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK20QAccessibleInterface4rectEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @AbstractCute
  def role(self) -> QAccessible.Role:
    """
    Qt's 'QAccessible::Role QAccessibleInterface::role() const', an abstract
    method: a class built on QAccessibleInterface writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#role

    Returns
    -------

    QAccessible.Role
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QAccessible.Role(number)'
      gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleInterface, as 'super().role()': Qt has no 'role' of its own
      to run.
    """
    #  QAccessible::Role QAccessibleInterface::role() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleInterface has no 'role' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QAccessible.Role(self.uglySide.call(
        'ritual_ZNK20QAccessibleInterface4roleEv',
    ))

  @AbstractCute
  def state(self) -> QAccessible.State:
    """
    Qt's 'QAccessible::State QAccessibleInterface::state() const', an
    abstract method: a class built on QAccessibleInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#state

    Returns
    -------

    QAccessible.State
      A new cute QAccessible::State around the copy Qt gave back. Python owns
      it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleInterface, as 'super().state()': Qt has no 'state' of its
      own to run.
    """
    #  QAccessible::State QAccessibleInterface::state() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleInterface has no 'state' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK20QAccessibleInterface5stateEv')
    return QAccessible.State._cuteOwning(address)

  def foregroundColor(self) -> QColor:
    """
    Calls Qt's 'QColor QAccessibleInterface::foregroundColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#foregroundColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QAccessibleInterface::foregroundColor() const
    ritual = 'ritual_ZNK20QAccessibleInterface15foregroundColorEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QAccessibleInterface15foregroundColorEv'
    address = self.uglySide.call(ritual)
    from . import QColor
    return QColor._cuteOwning(address)

  def backgroundColor(self) -> QColor:
    """
    Calls Qt's 'QColor QAccessibleInterface::backgroundColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#backgroundColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QAccessibleInterface::backgroundColor() const
    ritual = 'ritual_ZNK20QAccessibleInterface15backgroundColorEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QAccessibleInterface15backgroundColorEv'
    address = self.uglySide.call(ritual)
    from . import QColor
    return QColor._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAccessible.Text, str)
  @AbstractCute
  def setText(self, t: QAccessible.Text, text: str) -> None:
    """
    Qt's 'void QAccessibleInterface::setText(QAccessible::Text t, const
    QString &text)', an abstract method: a class built on
    QAccessibleInterface writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#setText

    Parameters
    ----------

    t : QAccessible.Text
      Passed on as its number.

    text : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleInterface, as 'super().setText(t, text)': Qt has no
      'setText' of its own to run.
    """
    #  void QAccessibleInterface::setText(QAccessible::Text t, const QString
    #      &text)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleInterface has no 'setText' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QSt'
        'ring',
        t.value, text,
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
    'QAccessibleInterface::QAccessibleInterface()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#QAccessibleInterface
    """
    #  QAccessibleInterface::QAccessibleInterface()
    self._noteCreation(QAccessibleInterface, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QAccessibleInterfaceC1Ev',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _needChildren(self) -> None:
    """
    Looks whether each child there is said to be is there, before Qt's
    'QAccessibleObject::childAt' asks each where it is: C++ reads through
    nothing where one is missing, as for a window whose 'accessibleRoot' gave
    an interface Qt has not been told of. Written by hand on 2026-12-26 (the
    ledger's P361).

    Raises
    ------

    RuntimeError
      One is missing.
    """
    for index in range(self.childCount()):
      if self.child(index) is None:
        infoSpec = """Child %d of this '%s' has no interface Qt knows of:
        hand the one a window gives with 'accessibleRoot' to
        'QAccessible.registerAccessibleInterface' first."""
        info = infoSpec % (index, type(self).__name__)
        raise RuntimeError(' '.join(info.split()))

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

  def textInterface(self) -> Optional[QAccessibleTextInterface]:
    """
    Calls Qt's 'QAccessibleTextInterface
    *QAccessibleInterface::textInterface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#textInterface

    Returns
    -------

    Optional[QAccessibleTextInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleTextInterface *QAccessibleInterface::textInterface()
    from . import QAccessibleTextInterface
    return self._cuteOfOwn(
        QAccessibleTextInterface,
        'ritual_ZN20QAccessibleInterface13textInterfaceEv')

  def editableTextInterface(
      self,
  ) -> Optional[QAccessibleEditableTextInterface]:
    """
    Calls Qt's 'QAccessibleEditableTextInterface
    *QAccessibleInterface::editableTextInterface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#editableTextInterface

    Returns
    -------

    Optional[QAccessibleEditableTextInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleEditableTextInterface
    #      *QAccessibleInterface::editableTextInterface()
    from . import QAccessibleEditableTextInterface
    return self._cuteOfOwn(
        QAccessibleEditableTextInterface,
        'ritual_ZN20QAccessibleInterface21editableTextInterfaceEv')

  def valueInterface(self) -> Optional[QAccessibleValueInterface]:
    """
    Calls Qt's 'QAccessibleValueInterface
    *QAccessibleInterface::valueInterface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#valueInterface

    Returns
    -------

    Optional[QAccessibleValueInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleValueInterface *QAccessibleInterface::valueInterface()
    from . import QAccessibleValueInterface
    return self._cuteOfOwn(
        QAccessibleValueInterface,
        'ritual_ZN20QAccessibleInterface14valueInterfaceEv')

  def actionInterface(self) -> Optional[QAccessibleActionInterface]:
    """
    Calls Qt's 'QAccessibleActionInterface
    *QAccessibleInterface::actionInterface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#actionInterface

    Returns
    -------

    Optional[QAccessibleActionInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleActionInterface *QAccessibleInterface::actionInterface()
    from . import QAccessibleActionInterface
    return self._cuteOfOwn(
        QAccessibleActionInterface,
        'ritual_ZN20QAccessibleInterface15actionInterfaceEv')

  def imageInterface(self) -> Optional[QAccessibleImageInterface]:
    """
    Calls Qt's 'QAccessibleImageInterface
    *QAccessibleInterface::imageInterface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#imageInterface

    Returns
    -------

    Optional[QAccessibleImageInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleImageInterface *QAccessibleInterface::imageInterface()
    from . import QAccessibleImageInterface
    return self._cuteOfOwn(
        QAccessibleImageInterface,
        'ritual_ZN20QAccessibleInterface14imageInterfaceEv')

  def tableInterface(self) -> Optional[QAccessibleTableInterface]:
    """
    Calls Qt's 'QAccessibleTableInterface
    *QAccessibleInterface::tableInterface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#tableInterface

    Returns
    -------

    Optional[QAccessibleTableInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleTableInterface *QAccessibleInterface::tableInterface()
    from . import QAccessibleTableInterface
    return self._cuteOfOwn(
        QAccessibleTableInterface,
        'ritual_ZN20QAccessibleInterface14tableInterfaceEv')

  def tableCellInterface(self) -> Optional[QAccessibleTableCellInterface]:
    """
    Calls Qt's 'QAccessibleTableCellInterface
    *QAccessibleInterface::tableCellInterface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#tableCellInterface

    Returns
    -------

    Optional[QAccessibleTableCellInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleTableCellInterface
    #      *QAccessibleInterface::tableCellInterface()
    from . import QAccessibleTableCellInterface
    return self._cuteOfOwn(
        QAccessibleTableCellInterface,
        'ritual_ZN20QAccessibleInterface18tableCellInterfaceEv')

  def hyperlinkInterface(self) -> Optional[QAccessibleHyperlinkInterface]:
    """
    Calls Qt's 'QAccessibleHyperlinkInterface
    *QAccessibleInterface::hyperlinkInterface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#hyperlinkInterface

    Returns
    -------

    Optional[QAccessibleHyperlinkInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleHyperlinkInterface
    #      *QAccessibleInterface::hyperlinkInterface()
    from . import QAccessibleHyperlinkInterface
    return self._cuteOfOwn(
        QAccessibleHyperlinkInterface,
        'ritual_ZN20QAccessibleInterface18hyperlinkInterfaceEv')

  def selectionInterface(self) -> Optional[QAccessibleSelectionInterface]:
    """
    Calls Qt's 'QAccessibleSelectionInterface
    *QAccessibleInterface::selectionInterface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#selectionInterface

    Returns
    -------

    Optional[QAccessibleSelectionInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleSelectionInterface
    #      *QAccessibleInterface::selectionInterface()
    from . import QAccessibleSelectionInterface
    return self._cuteOfOwn(
        QAccessibleSelectionInterface,
        'ritual_ZN20QAccessibleInterface18selectionInterfaceEv')

  def attributesInterface(self) -> Optional[QAccessibleAttributesInterface]:
    """
    Calls Qt's 'QAccessibleAttributesInterface
    *QAccessibleInterface::attributesInterface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#attributesInterface

    Returns
    -------

    Optional[QAccessibleAttributesInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleAttributesInterface
    #      *QAccessibleInterface::attributesInterface()
    from . import QAccessibleAttributesInterface
    return self._cuteOfOwn(
        QAccessibleAttributesInterface,
        'ritual_ZN20QAccessibleInterface19attributesInterfaceEv')

  def viewportInterface(self) -> Optional[QAccessibleViewportInterface]:
    """
    Calls Qt's 'QAccessibleViewportInterface
    *QAccessibleInterface::viewportInterface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#viewportInterface

    Returns
    -------

    Optional[QAccessibleViewportInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleViewportInterface
    #      *QAccessibleInterface::viewportInterface()
    from . import QAccessibleViewportInterface
    return self._cuteOfOwn(
        QAccessibleViewportInterface,
        'ritual_ZN20QAccessibleInterface17viewportInterfaceEv')

  @overload(int, builtins.object)
  def virtual_hook(self, id: int, data: object) -> None:
    """
    Calls Qt's 'void QAccessibleInterface::virtual_hook(int id, void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#virtual_hook

    Parameters
    ----------

    id : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QAccessibleInterface::virtual_hook(int id, void *data)
    data = self._memoryOf(data, None, True)
    ritual = 'ritual_ZN20QAccessibleInterface12virtual_hookEiPv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QAccessibleInterface12virtual_hookEiPv'
    self.uglySide.call(ritual, id, data[0])

  @overload(QAccessible.InterfaceType)
  def interface_cast(self, a0: QAccessible.InterfaceType) -> Optional[int]:
    """
    Calls Qt's 'void
    *QAccessibleInterface::interface_cast(QAccessible::InterfaceType a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#interface_cast

    Parameters
    ----------

    a0 : QAccessible.InterfaceType
      Passed on as its number.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QAccessibleInterface::interface_cast(QAccessible::InterfaceType
    #      a0)
    ritual = (
        'ritual_ZN20QAccessibleInterface14interface_castEN11QAccessible13In'
        'terfaceTypeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QAccessibleInterface14interface_castEN11QAccessib'
          'le13InterfaceTypeE')
    return self.uglySide.call(ritual, a0.value)

  @overload()
  @overload(QAccessible.Relation)
  def relations(
      self,
      match: QAccessible.Relation = QAccessible.AllRelations,
  ) -> list:
    """
    Calls Qt's 'QList<std::pair<QAccessibleInterface *,
    QAccessible::Relation>> QAccessibleInterface::relations(
    QAccessible::Relation match) const': the interfaces this one stands in
    a relation to, each with the relation, as a list of tuples: 'for
    other, relation in interface.relations(QAccessible.Labelled): ...'.
    Written by hand: Python reads the list Qt gave back pair by pair, by
    two rituals written by hand, and removes it. A list of Python, as no
    cute QList holds a pair. On an interface Python made of a class of a
    program built on QAccessibleInterface itself that writes 'relations'
    anew, this runs Qt's own function, as 'super()' reaches it, on the
    hand ritual 'ritual_cute_accessible_relations_own'; on every other
    interface, as one whose class writes none, or a QAccessibleWidget
    Python made, Qt's virtual call, which reaches the function of its
    class of Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#relations

    Parameters
    ----------

    match : QAccessible.Relation
      The relations asked for, a member or a join of members of
      'QAccessible.RelationFlag', passed on as its number. May be left
      out, as in Qt: it is then 'QAccessible.AllRelations'.

    Returns
    -------

    list
      For each pair Qt gave, in its order, a tuple of the cute object
      standing for the interface and the relation, a
      'QAccessible.Relation'. An empty list where there is none.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    #  QList<std::pair<QAccessibleInterface *, QAccessible::Relation>>
    #      QAccessibleInterface::relations(QAccessible::Relation match)
    #      const
    ritual = (
        'ritual_ZNK20QAccessibleInterface9relationsE6QFlagsIN11QAccessible1'
        '2RelationFlagEE')
    #  Qt's own, past the Cute++ class, only where that class may hand the
    #  call to Python: an interface Python made of a class of a program
    #  built on QAccessibleInterface itself that writes 'relations', which
    #  may call this through 'super()'. Every other interface takes Qt's
    #  virtual call, which reaches the 'relations' of its class of Qt, as
    #  QAccessibleWidget's, whose cute class has no 'relations' of its own.
    written, generated = self._findWritten()
    if self.uglySide.isOurs() and generated is QAccessibleInterface and any(
        CuteMixin._wroteItself(one, 'relations') for one in written):
      ritual = 'ritual_cute_accessible_relations_own'
    #  The ritual takes the flags as C++'s 'int', and Qt's 'unsigned int'
    #  of them, as 'AllRelations', 0xffffffff, crosses as its bits.
    number = match.value & 0xFFFFFFFF
    if number >= 2 ** 31:
      number -= 2 ** 32
    address = self._callAs('QAccessibleInterface', ritual, number)
    found = []
    try:
      count = Rituals.callFrom(
          'QtGui', 'ritual_cute_accessible_relations_size', address)
      relation = ctypes.c_uint(0)
      for index in range(count):
        other = Rituals.callFrom(
            'QtGui', 'ritual_cute_accessible_relation_at', address, index,
            ctypes.addressof(relation))
        found.append((
            QAccessibleInterface._cuteAt(other),
            QAccessible.Relation(relation.value)))
    finally:
      Rituals.callFrom(
          'QtGui',
          'ritual_drop_QAccessibleInterface__QList_std_pair_QAccessibleInt'
          'erface_QAccessible_Relation',
          address)
    return found

  def _handRelationsToQt(self, match: QAccessible.Relation) -> int:
    """
    Calls the 'relations' a class of a program wrote anew, which Qt calls
    through the Cute++ class, and gives the address of a new list of C++
    made of what it gave, a 'QList<std::pair<QAccessibleInterface *,
    QAccessible::Relation>>', which the Cute++ class takes over and
    removes; see '__virtual_turns__'. Written by hand, on the hand rituals
    'ritual_cute_accessible_relations_make' and
    'ritual_cute_accessible_relations_add'.

    What the function wrote gives is read whole before C++ sees any of
    it: an iterable, as a list, a tuple or a generator, of pairs, each a
    sequence of two, the interface and the relation, as the cute
    'relations' gives them. The interface is a QAccessibleInterface, None
    refused, as Qt reads every interface of the list; the relation a
    member or a join of members of 'QAccessible.RelationFlag'.

    Parameters
    ----------

    match : QAccessible.Relation
      The relations Qt asks for, handed on to the function written.

    Returns
    -------

    int
      The address of the new list.

    Raises
    ------

    TypeException
      What the function wrote gave is no iterable of such pairs.
    """
    given = self._askVirtual('relations', match)
    try:
      items = list(given)
    except TypeError as reason:
      raise TypeException('relations', given, list) from reason
    pairs = []  # type: List[Tuple[QAccessibleInterface, Any]]
    for item in items:
      if isinstance(item, (str, bytes)) or not isinstance(
          item, (tuple, list)) or len(item) != 2:
        raise TypeException('relations', item, tuple)
      other, relation = item
      if not isinstance(other, QAccessibleInterface):
        raise TypeException('relations', other, QAccessibleInterface)
      if not isinstance(relation, QAccessible.RelationFlag):
        raise TypeException('relations', relation, QAccessible.RelationFlag)
      pairs.append((other, relation))
    made = Rituals.callFrom('QtGui', 'ritual_cute_accessible_relations_make')
    try:
      for other, relation in pairs:
        Rituals.callFrom(
            'QtGui', 'ritual_cute_accessible_relations_add', made,
            CuteMixin._addressOf(other, 'QAccessibleInterface'),
            relation.value & 0xFFFFFFFF)
    except BaseException:
      Rituals.callFrom(
          'QtGui',
          'ritual_drop_QAccessibleInterface__QList_std_pair_QAccessibleInt'
          'erface_QAccessible_Relation',
          made)
      raise
    return made


#  Qt's 'QList<QAccessibleInterface *>': the list of QAccessibleInterface,
#  which 'QList[QAccessibleInterface]' gives. It is made here, so that there
#  is one as soon as there can be a QAccessibleInterface.
QList.createSpecialization(
    QAccessibleInterface, 'address',
    make='ritual_list_make_QAccessibleInterface_ptr',
    add='ritual_list_add_QAccessibleInterface_ptr',
    size='ritual_list_size_QAccessibleInterface_ptr',
    at='ritual_list_at_QAccessibleInterface_ptr',
    drop='ritual_list_drop_QAccessibleInterface_ptr',
)
