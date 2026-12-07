"""
QAccessibleInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost, save
#  'relations', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import builtins
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash, QList
from . import QAccessible

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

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
    A class of a program cannot write it anew yet; see
    '__virtual_left_out__'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleInterface'

  #  A C++ QAccessibleInterface Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleInterface'

  #  The functions Qt calls itself that QAccessibleInterface is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'relations': (
          'QList<std::pair<QAccessibleInterface *, QAccessible::Relation>> '
          'QAccessibleInterface::relations(QAccessible::Relation) const',
      ),
  }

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
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @abstract
  def isValid(self) -> bool:
    """
    Qt's 'bool QAccessibleInterface::isValid() const', an abstract method: a
    class built on QAccessibleInterface writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#isValid
    """

  @abstract
  def object(self) -> Optional[QObject]:
    """
    Qt's 'QObject *QAccessibleInterface::object() const', an abstract method:
    a class built on QAccessibleInterface writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#object

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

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
    address = self._callAs('QAccessibleInterface', ritual)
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
    address = self._callAs('QAccessibleInterface', ritual)
    return QAccessibleInterface._cuteAt(address)

  @overload(int, int)
  @abstract
  def childAt(self, x: int, y: int) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleInterface::childAt(int x, int y)
    const', an abstract method: a class built on QAccessibleInterface writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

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
    """

  @abstract
  def parent(self) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleInterface::parent() const', an
    abstract method: a class built on QAccessibleInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#parent

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(int)
  @abstract
  def child(self, index: int) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleInterface::child(int index)
    const', an abstract method: a class built on QAccessibleInterface writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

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
    """

  @abstract
  def childCount(self) -> int:
    """
    Qt's 'int QAccessibleInterface::childCount() const', an abstract method:
    a class built on QAccessibleInterface writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#childCount
    """

  @overload(THIS)
  @overload(NoneType)
  @abstract
  def indexOfChild(self, child: Optional[QAccessibleInterface]) -> int:
    """
    Qt's 'int QAccessibleInterface::indexOfChild(const QAccessibleInterface
    *a0) const', an abstract method: a class built on QAccessibleInterface
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleinterface.html#indexOfChild

    Parameters
    ----------

    child : Optional[QAccessibleInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QAccessible.Text)
  @abstract
  def text(self, t: QAccessible.Text) -> str:
    """
    Qt's 'QString QAccessibleInterface::text(QAccessible::Text t) const', an
    abstract method: a class built on QAccessibleInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#text

    Parameters
    ----------

    t : QAccessible.Text
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def rect(self) -> QRect:
    """
    Qt's 'QRect QAccessibleInterface::rect() const', an abstract method: a
    class built on QAccessibleInterface writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#rect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """

  @abstract
  def role(self) -> QAccessible.Role:
    """
    Qt's 'QAccessible::Role QAccessibleInterface::role() const', an abstract
    method: a class built on QAccessibleInterface writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#role

    Returns
    -------

    QAccessible.Role
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QAccessible.Role(number)'
      gives.
    """

  @abstract
  def state(self) -> QAccessible.State:
    """
    Qt's 'QAccessible::State QAccessibleInterface::state() const', an
    abstract method: a class built on QAccessibleInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#state

    Returns
    -------

    QAccessible.State
      A new cute QAccessible::State around the copy Qt gave back. Python owns
      it.
    """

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
    address = self._callAs('QAccessibleInterface', ritual)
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
    address = self._callAs('QAccessibleInterface', ritual)
    from . import QColor
    return QColor._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAccessible.Text, str)
  @abstract
  def setText(self, t: QAccessible.Text, text: str) -> None:
    """
    Qt's 'void QAccessibleInterface::setText(QAccessible::Text t, const
    QString &text)', an abstract method: a class built on
    QAccessibleInterface writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qaccessibleinterface.html#setText

    Parameters
    ----------

    t : QAccessible.Text
      Passed on as its number.

    text : str
      Passed on as it is: a QString is made of it for the call.
    """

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
    address = self._callAs(
        'QAccessibleInterface',
        'ritual_ZN20QAccessibleInterface13textInterfaceEv',
    )
    from . import QAccessibleTextInterface
    return QAccessibleTextInterface._cuteAt(address)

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
    address = self._callAs(
        'QAccessibleInterface',
        'ritual_ZN20QAccessibleInterface21editableTextInterfaceEv',
    )
    from . import QAccessibleEditableTextInterface
    return QAccessibleEditableTextInterface._cuteAt(address)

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
    address = self._callAs(
        'QAccessibleInterface',
        'ritual_ZN20QAccessibleInterface14valueInterfaceEv',
    )
    from . import QAccessibleValueInterface
    return QAccessibleValueInterface._cuteAt(address)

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
    address = self._callAs(
        'QAccessibleInterface',
        'ritual_ZN20QAccessibleInterface15actionInterfaceEv',
    )
    from . import QAccessibleActionInterface
    return QAccessibleActionInterface._cuteAt(address)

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
    address = self._callAs(
        'QAccessibleInterface',
        'ritual_ZN20QAccessibleInterface14imageInterfaceEv',
    )
    from . import QAccessibleImageInterface
    return QAccessibleImageInterface._cuteAt(address)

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
    address = self._callAs(
        'QAccessibleInterface',
        'ritual_ZN20QAccessibleInterface14tableInterfaceEv',
    )
    from . import QAccessibleTableInterface
    return QAccessibleTableInterface._cuteAt(address)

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
    address = self._callAs(
        'QAccessibleInterface',
        'ritual_ZN20QAccessibleInterface18tableCellInterfaceEv',
    )
    from . import QAccessibleTableCellInterface
    return QAccessibleTableCellInterface._cuteAt(address)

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
    address = self._callAs(
        'QAccessibleInterface',
        'ritual_ZN20QAccessibleInterface18hyperlinkInterfaceEv',
    )
    from . import QAccessibleHyperlinkInterface
    return QAccessibleHyperlinkInterface._cuteAt(address)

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
    address = self._callAs(
        'QAccessibleInterface',
        'ritual_ZN20QAccessibleInterface18selectionInterfaceEv',
    )
    from . import QAccessibleSelectionInterface
    return QAccessibleSelectionInterface._cuteAt(address)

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
    address = self._callAs(
        'QAccessibleInterface',
        'ritual_ZN20QAccessibleInterface19attributesInterfaceEv',
    )
    from . import QAccessibleAttributesInterface
    return QAccessibleAttributesInterface._cuteAt(address)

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
    address = self._callAs(
        'QAccessibleInterface',
        'ritual_ZN20QAccessibleInterface17viewportInterfaceEv',
    )
    from . import QAccessibleViewportInterface
    return QAccessibleViewportInterface._cuteAt(address)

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
    self._callAs('QAccessibleInterface', ritual, id, data[0])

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
    return self._callAs('QAccessibleInterface', ritual, a0.value)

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
    cute QList holds a pair.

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


#  Qt's 'QHash<QAccessible::Id, QAccessibleInterface *>', which
#  'QHash['quint32', QAccessibleInterface]' gives. It is completed here, in
#  the file of the class whose rituals it has.
QHash.createSpecialization(
    'quint32', QAccessibleInterface, 'address',
    make='ritual_map_make_QHash_quint32_QAccessibleInterface_ptr',
    put='ritual_map_put_QHash_quint32_QAccessibleInterface_ptr',
    size='ritual_map_size_QHash_quint32_QAccessibleInterface_ptr',
    key='ritual_map_key_QHash_quint32_QAccessibleInterface_ptr',
    value='ritual_map_value_QHash_quint32_QAccessibleInterface_ptr',
    has='ritual_map_has_QHash_quint32_QAccessibleInterface_ptr',
    get='ritual_map_get_QHash_quint32_QAccessibleInterface_ptr',
    drop='ritual_map_drop_QHash_quint32_QAccessibleInterface_ptr',
)


#  Qt's 'QHash<QAccessibleInterface *, QAccessible::Id>', which
#  'QHash[QAccessibleInterface, 'quint32']' gives. It is completed here, in
#  the file of the class whose rituals it has.
QHash.createSpecialization(
    QAccessibleInterface, 'quint32', 'number',
    keyCrossing='address',
    make='ritual_map_make_QHash_QAccessibleInterface_ptr_quint32',
    put='ritual_map_put_QHash_QAccessibleInterface_ptr_quint32',
    size='ritual_map_size_QHash_QAccessibleInterface_ptr_quint32',
    key='ritual_map_key_QHash_QAccessibleInterface_ptr_quint32',
    value='ritual_map_value_QHash_QAccessibleInterface_ptr_quint32',
    has='ritual_map_has_QHash_QAccessibleInterface_ptr_quint32',
    get='ritual_map_get_QHash_QAccessibleInterface_ptr_quint32',
    drop='ritual_map_drop_QHash_QAccessibleInterface_ptr_quint32',
)
