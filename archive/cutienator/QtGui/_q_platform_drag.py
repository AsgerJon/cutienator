"""
QPlatformDrag binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformdrag.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QDrag, QPixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDrag = WAIT['QDrag']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformDrag(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformDrag: a plain Python object standing in
  front of one C++ QPlatformDrag.

  What exists
  -----------

  Every function of Qt's QPlatformDrag that has a ritual and that Python can
  call so far, 8 names in all: 'd_func', 'currentDrag', 'drag', 'cancelDrag',
  'updateAction', 'defaultAction', 'defaultPixmap', 'ownsDragObject'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QPlatformDrag that Python can read are attributes, 1 in all: 'd_ptr'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPlatformDragPrivate *QPlatformDrag::d_func() const': takes
    in Python what 'QPlatformDragPrivate *QPlatformDrag::d_func()' takes.
  - Qt's 'QPlatformDrag::~QPlatformDrag()': the destructor: Python never
    removes a C++ QPlatformDrag.
  - Qt's 'writes the data member QPlatformDragPrivate *
    QPlatformDrag::d_ptr': a data member of a type Python has no way to hand
    over yet.

  What has no ritual
  ------------------

  4 of the 15 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QPlatformDrag is created at the first use, not by
    'QPlatformDrag(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPlatformDrag.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def defaultPixmap() -> QPixmap:
    """
    Calls Qt's 'QPixmap QPlatformDrag::defaultPixmap()'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformdrag.html#defaultPixmap

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QPlatformDrag::defaultPixmap()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN13QPlatformDrag13defaultPixmapEv',
    )
    from . import QPixmap
    return QPixmap._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformDrag'

  #  A C++ QPlatformDrag Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformDrag'

  #  The functions Qt calls itself that QPlatformDrag is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'drag': (
          ('_ZN13QPlatformDrag4dragEP5QDrag',
           ('int', 'enum', 'QtCore:Qt.DropAction'),
           (
               ('address', 'address', 'QtGui:QDrag'),
           )),
      ),
      'cancelDrag': (
          ('_ZN13QPlatformDrag10cancelDragEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'defaultAction': (
          ('_ZNK13QPlatformDrag13defaultActionE6QFlagsIN2Qt10DropActionEES0'
           '_INS1_16KeyboardModifierEE',
           ('int', 'enum', 'QtCore:Qt.DropAction'),
           (
               ('int', 'flags', 'QtCore:Qt.DropAction'),
               ('int', 'flags', 'QtCore:Qt.KeyboardModifier'),
           )),
      ),
      'ownsDragObject': (
          ('_ZNK13QPlatformDrag14ownsDragObjectEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformDrag, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[int]:
    """
    Reads Qt's data member 'QPlatformDragPrivate * QPlatformDrag::d_ptr'.
    """
    #  reads the data member QPlatformDragPrivate * QPlatformDrag::d_ptr
    return self.uglySide.call('ritual_get_13QPlatformDrag5d_ptr')

  def currentDrag(self) -> Optional[QDrag]:
    """
    Calls Qt's 'QDrag *QPlatformDrag::currentDrag() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformdrag.html#currentDrag

    Returns
    -------

    Optional[QDrag]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDrag *QPlatformDrag::currentDrag() const
    address = self.uglySide.call('ritual_ZNK13QPlatformDrag11currentDragEv')
    from . import QDrag
    return QDrag._cuteAt(address)

  @overload(Qt.DropActions, Qt.KeyboardModifiers)
  def defaultAction(
      self,
      possibleActions: Qt.DropActions,
      modifiers: Qt.KeyboardModifiers,
  ) -> Qt.DropAction:
    """
    Calls Qt's 'Qt::DropAction QPlatformDrag::defaultAction(Qt::DropActions
    possibleActions, Qt::KeyboardModifiers modifiers) const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformdrag.html#defaultAction

    Parameters
    ----------

    possibleActions : Qt.DropActions
      Passed on as its number.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    Returns
    -------

    Qt.DropAction
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.DropAction(number)'
      gives.
    """
    #  Qt::DropAction QPlatformDrag::defaultAction(Qt::DropActions
    #      possibleActions, Qt::KeyboardModifiers modifiers) const
    ritual = (
        'ritual_ZNK13QPlatformDrag13defaultActionE6QFlagsIN2Qt10DropActionE'
        'ES0_INS1_16KeyboardModifierEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK13QPlatformDrag13defaultActionE6QFlagsIN2Qt10DropA'
          'ctionEES0_INS1_16KeyboardModifierEE')
    return Qt.DropAction(self.uglySide.call(
        ritual, possibleActions.value, modifiers.value,
    ))

  def ownsDragObject(self) -> bool:
    """
    Calls Qt's 'bool QPlatformDrag::ownsDragObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformdrag.html#ownsDragObject
    """
    #  bool QPlatformDrag::ownsDragObject() const
    ritual = 'ritual_ZNK13QPlatformDrag14ownsDragObjectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QPlatformDrag14ownsDragObjectEv'
    return self.uglySide.call(ritual)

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
    Notes what was given, for Qt's 'QPlatformDrag::QPlatformDrag()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qplatformdrag.html#QPlatformDrag
    """
    #  QPlatformDrag::QPlatformDrag()
    self._noteCreation(QPlatformDrag, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QPlatformDragC1Ev',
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QPlatformDragPrivate *QPlatformDrag::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformdrag.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QPlatformDragPrivate *', as a number; None
      when Qt gave back no address.
    """
    #  QPlatformDragPrivate *QPlatformDrag::d_func()
    return self.uglySide.call('ritual_ZN13QPlatformDrag6d_funcEv')

  @overload(QDrag)
  @overload(NoneType)
  @abstract
  def drag(self, m_drag: Optional[QDrag]) -> Qt.DropAction:
    """
    Qt's 'Qt::DropAction QPlatformDrag::drag(QDrag *m_drag)', an abstract
    method: a class built on QPlatformDrag writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformdrag.html#drag

    Parameters
    ----------

    m_drag : Optional[QDrag]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Qt.DropAction
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.DropAction(number)'
      gives.
    """

  def cancelDrag(self) -> None:
    """
    Calls Qt's 'void QPlatformDrag::cancelDrag()'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformdrag.html#cancelDrag
    """
    #  void QPlatformDrag::cancelDrag()
    ritual = 'ritual_ZN13QPlatformDrag10cancelDragEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QPlatformDrag10cancelDragEv'
    self.uglySide.call(ritual)

  @overload(Qt.DropAction)
  def updateAction(self, action: Qt.DropAction) -> None:
    """
    Calls Qt's 'void QPlatformDrag::updateAction(Qt::DropAction action)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformdrag.html#updateAction

    Parameters
    ----------

    action : Qt.DropAction
      Passed on as its number.
    """
    #  void QPlatformDrag::updateAction(Qt::DropAction action)
    self.uglySide.call(
        'ritual_ZN13QPlatformDrag12updateActionEN2Qt10DropActionE',
        action.value,
    )
