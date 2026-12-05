"""
QQuickDragGrabber binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickdrag_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickDragGrabber to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
  from ..QtQml import QQmlGuardImpl
  from . import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQuickItem = WAIT['QQuickItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickDragGrabber(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickDragGrabber: a plain Python object standing in
  front of one C++ QQuickDragGrabber.

  C++ hands a QQuickDragGrabber around as a copy, so every C++
  QQuickDragGrabber behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickDragGrabber that has a ritual and that Python
  can call so far, 5 names in all: 'target', 'setTarget', 'resetTarget',
  'isEmpty', 'grab'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QQuickDragGrabber that Python can read are
  attributes, 1 in all: 'm_target'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickDragGrabber::~QQuickDragGrabber()': the destructor: Python
    removes its C++ QQuickDragGrabber by it, and has no other use for it.
  - Qt's 'iterator QQuickDragGrabber::begin()': gives an iterator of C++,
    'QQuickDragGrabber::iterator', which has no cute class: '__iter__' goes
    through the elements where the class has 'at' and 'size'.
  - Qt's 'iterator QQuickDragGrabber::end()': gives an iterator of C++,
    'QQuickDragGrabber::iterator', which has no cute class: '__iter__' goes
    through the elements where the class has 'at' and 'size'.
  - Qt's 'iterator QQuickDragGrabber::release(iterator at)': takes an
    iterator of C++, 'QQuickDragGrabber::iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
  - Qt's 'QVarLengthArray<QQuickItem *, 4> &QQuickDragGrabber::ignoreList()':
    gives 'QVarLengthArray<QQuickItem *, 4>', which has no cute class yet.

  What to expect
  --------------

  - The C++ QQuickDragGrabber is created at the first use, not by
    'QQuickDragGrabber(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickDragGrabber back gives a copy the ritual made
    for Python, in a new cute QQuickDragGrabber.
  - Each name of Qt's QQuickDragGrabber that has no cute function yet,
    'begin', 'end', 'ignoreList', 'release', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QQuickDragGrabber, each a class in here as
  #  in C++.

  class Item(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickDragGrabber::Item: a plain Python object
    standing in front of one C++ QQuickDragGrabber::Item.

    C++ hands a QQuickDragGrabber::Item around as a copy, so every C++
    QQuickDragGrabber::Item behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQuickDragGrabber::Item that has a ritual and that
    Python can call so far, 1 name in all: 'objectDestroyedImpl'. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickDragGrabber::Item that Python can read are attributes, 1 in all:
    'node'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickDragGrabber::Item::~Item()': the destructor: Python removes
      its C++ QQuickDragGrabber::Item by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQuickDragGrabber::Item is created at the first use, not by
      'QQuickDragGrabber::Item(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickDragGrabber::Item back gives a copy the
      ritual made for Python, in a new cute QQuickDragGrabber::Item.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QQmlGuardImpl = WAIT['QQmlGuardImpl']
      QQuickItem = WAIT['QQuickItem']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(QQmlGuardImpl)
    @overload(NoneType)
    def objectDestroyedImpl(guard: Optional[QQmlGuardImpl]) -> None:
      """
      Calls Qt's 'void
      QQuickDragGrabber::Item::objectDestroyedImpl(QQmlGuardImpl *guard)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickdraggrabber-item.html#objectDestroyedImpl

      Parameters
      ----------

      guard : Optional[QQmlGuardImpl]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QQuickDragGrabber::Item::objectDestroyedImpl(QQmlGuardImpl
      #      *guard)
      Rituals.callFrom(
          'QtQuick',
          'ritual_ZN17QQuickDragGrabber4Item19objectDestroyedImplEP13QQmlGu'
          'ardImpl',
          CuteMixin._addressOf(guard),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickDragGrabber::Item'

    #  What C++ makes a QQuickDragGrabber::Item of, unasked, where a
    #  QQuickDragGrabber::Item is taken: the one argument of each constructor
    #  Qt does not declare 'explicit'. A call given one of these where a
    #  QQuickDragGrabber::Item is taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QQuickItem',)

    #  Qt's '~QQuickDragGrabber::Item()'. Naming it makes this a value class:
    #  Python owns every C++ QQuickDragGrabber::Item behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QQuickDragGrabber4ItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickDragGrabber::Item, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    node = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @node.GET
    def _getNode(self) -> QIntrusiveListNode:
      """
      Reads Qt's data member 'QIntrusiveListNode
      QQuickDragGrabber::Item::node' in place: what it gives stands for the
      member itself, and a change made through it changes this
      QQuickDragGrabber::Item. It keeps this object alive while it is held.
      """
      #  reads the data member QIntrusiveListNode
      #      QQuickDragGrabber::Item::node
      address = self.uglySide.call(
          'ritual_get_17QQuickDragGrabber4Item4node',
      )
      from ..QtQml import QIntrusiveListNode
      return QIntrusiveListNode._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @node.SET
    def _setNode(self, value: QIntrusiveListNode) -> None:
      """
      Writes Qt's data member 'QIntrusiveListNode
      QQuickDragGrabber::Item::node'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      from ..QtQml import QIntrusiveListNode
      if not isinstance(value, QIntrusiveListNode):
        raise TypeException('node', value, QIntrusiveListNode)
      #  writes the data member QIntrusiveListNode
      #      QQuickDragGrabber::Item::node
      self.uglySide.call(
          'ritual_set_17QQuickDragGrabber4Item4node', self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Item:
      """
      Gives a new QQuickDragGrabber::Item made by Qt's copy constructor: a
      C++ QQuickDragGrabber::Item of its own, which Python owns, holding what
      this one holds.
      """
      return QQuickDragGrabber.Item(self)

    def __deepcopy__(self, memo: dict) -> Item:
      """As '__copy__': C++ copies a QQuickDragGrabber::Item whole."""
      return QQuickDragGrabber.Item(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QQuickItem)
    @overload(NoneType)
    def __init__(self, item: Optional[QQuickItem]) -> None:
      """
      Notes what was given, for Qt's
      'QQuickDragGrabber::Item::Item(QQuickItem *item)', which is called at
      the first use.

      Qt's own words: https://doc.qt.io/qt-6/qquickdraggrabber-item.html#Item

      Parameters
      ----------

      item : Optional[QQuickItem]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QQuickDragGrabber::Item::Item(QQuickItem *item)
      self._noteCreation(QQuickDragGrabber.Item, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN17QQuickDragGrabber4ItemC1EP10QQuickItem',
          self._addressOf(item),
      ))

    @overload(THIS)
    def __init__(self, other: QQuickDragGrabber.Item) -> None:
      """
      Notes what was given, for Qt's 'QQuickDragGrabber::Item::Item(const
      QQuickDragGrabber::Item &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qquickdraggrabber-item.html#Item

      Parameters
      ----------

      other : QQuickDragGrabber.Item
        Passed on as a value: Qt reads the C++ QQuickDragGrabber::Item, which
        stays Python's own.
      """
      #  QQuickDragGrabber::Item::Item(const QQuickDragGrabber::Item &other)
      self._noteCreation(QQuickDragGrabber.Item, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN17QQuickDragGrabber4ItemC1ERKS0_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickDragGrabber'

  #  Qt's '~QQuickDragGrabber()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickDragGrabber behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QQuickDragGrabberD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickDragGrabber, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_target = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_target.GET
  def _getM_target(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QQuickDragGrabber::m_target'.
    """
    #  reads the data member QObject * QQuickDragGrabber::m_target
    address = self.uglySide.call('ritual_get_17QQuickDragGrabber8m_target')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def target(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQuickDragGrabber::target() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickdraggrabber.html#target

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQuickDragGrabber::target() const
    address = self.uglySide.call('ritual_ZNK17QQuickDragGrabber6targetEv')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QQuickDragGrabber::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickdraggrabber.html#isEmpty
    """
    #  bool QQuickDragGrabber::isEmpty() const
    return self.uglySide.call('ritual_ZNK17QQuickDragGrabber7isEmptyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_target.SET
  def _setM_target(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QQuickDragGrabber::m_target'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_target', value, QObject, NoneType)
    #  writes the data member QObject * QQuickDragGrabber::m_target
    self.uglySide.call(
        'ritual_set_17QQuickDragGrabber8m_target',
        self._addressOf(value, 'QObject'),
    )

  @overload(QObject)
  @overload(NoneType)
  def setTarget(self, target: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuickDragGrabber::setTarget(QObject *target)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickdraggrabber.html#setTarget

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDragGrabber::setTarget(QObject *target)
    self.uglySide.call(
        'ritual_ZN17QQuickDragGrabber9setTargetEP7QObject',
        self._addressOf(target, 'QObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickDragGrabber:
    """
    Gives a new QQuickDragGrabber made by Qt's copy constructor: a C++
    QQuickDragGrabber of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickDragGrabber(self)

  def __deepcopy__(self, memo: dict) -> QQuickDragGrabber:
    """As '__copy__': C++ copies a QQuickDragGrabber whole."""
    return QQuickDragGrabber(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickDragGrabber::QQuickDragGrabber()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdraggrabber.html#QQuickDragGrabber
    """
    #  QQuickDragGrabber::QQuickDragGrabber()
    self._noteCreation(QQuickDragGrabber, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickDragGrabberC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickDragGrabber) -> None:
    """
    Notes what was given, for Qt's
    'QQuickDragGrabber::QQuickDragGrabber(const QQuickDragGrabber &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdraggrabber.html#QQuickDragGrabber

    Parameters
    ----------

    other : QQuickDragGrabber
      Passed on as a value: Qt reads the C++ QQuickDragGrabber, which stays
      Python's own.
    """
    #  QQuickDragGrabber::QQuickDragGrabber(const QQuickDragGrabber &other)
    self._noteCreation(QQuickDragGrabber, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickDragGrabberC1ERKS_',
        self._valueOf(other),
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

  def resetTarget(self) -> None:
    """
    Calls Qt's 'void QQuickDragGrabber::resetTarget()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickdraggrabber.html#resetTarget
    """
    #  void QQuickDragGrabber::resetTarget()
    self.uglySide.call('ritual_ZN17QQuickDragGrabber11resetTargetEv')

  @overload(QQuickItem)
  @overload(NoneType)
  def grab(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickDragGrabber::grab(QQuickItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickdraggrabber.html#grab

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDragGrabber::grab(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN17QQuickDragGrabber4grabEP10QQuickItem',
        self._addressOf(item),
    )

  @staticmethod
  def begin(*__, **_) -> Never:
    """
    Qt's 'iterator QQuickDragGrabber::begin()': gives an iterator of C++,
    'QQuickDragGrabber::iterator', which has no cute class: '__iter__' goes
    through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QQuickDragGrabber.begin' has no cute function yet. Qt's 'iterator "
        "QQuickDragGrabber::begin()': gives an iterator of C++, "
        "'QQuickDragGrabber::iterator', which has no cute class: '__iter__' "
        "goes through the elements where the class has 'at' and 'size'.")

  @staticmethod
  def end(*__, **_) -> Never:
    """
    Qt's 'iterator QQuickDragGrabber::end()': gives an iterator of C++,
    'QQuickDragGrabber::iterator', which has no cute class: '__iter__' goes
    through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QQuickDragGrabber.end' has no cute function yet. Qt's 'iterator "
        "QQuickDragGrabber::end()': gives an iterator of C++, "
        "'QQuickDragGrabber::iterator', which has no cute class: '__iter__' "
        "goes through the elements where the class has 'at' and 'size'.")

  @staticmethod
  def ignoreList(*__, **_) -> Never:
    """
    Qt's 'QVarLengthArray<QQuickItem *, 4> &QQuickDragGrabber::ignoreList()':
    gives 'QVarLengthArray<QQuickItem *, 4>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQuickDragGrabber.ignoreList' has no cute function yet. Qt's "
        "'QVarLengthArray<QQuickItem *, 4> "
        "&QQuickDragGrabber::ignoreList()': gives "
        "'QVarLengthArray<QQuickItem *, 4>', which has no cute class yet.")

  @staticmethod
  def release(*__, **_) -> Never:
    """
    Qt's 'iterator QQuickDragGrabber::release(iterator at)': takes an
    iterator of C++, 'QQuickDragGrabber::iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QQuickDragGrabber.release' has no cute function yet. Qt's "
        "'iterator QQuickDragGrabber::release(iterator at)': takes an "
        "iterator of C++, 'QQuickDragGrabber::iterator', which has no cute "
        "class: '__iter__' goes through the elements where the class has "
        "'at' and 'size'.")
