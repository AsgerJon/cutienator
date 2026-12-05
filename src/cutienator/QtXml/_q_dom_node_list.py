"""
QDomNodeList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtXml/qdom.h, Qt
#  6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator, Never, Optional

  from . import QDomNode, QDomNodeListPrivate, QDomNodePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDomNodeListPrivate = WAIT['QDomNodeListPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDomNodeList(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDomNodeList: a plain Python object standing in front
  of one C++ QDomNodeList.

  C++ hands a QDomNodeList around as a copy, so every C++ QDomNodeList behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDomNodeList that has a ritual and that Python can
  call so far, 9 names in all: 'item', 'at', 'length', 'count', 'size',
  'isEmpty', '__eq__', '__ne__', 'noexceptLength'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's QDomNodeList
  that Python can read are attributes, 1 in all: 'impl'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomNodeList &QDomNodeList::operator=(const QDomNodeList &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QDomNodeList::~QDomNodeList()': the destructor: Python removes its
    C++ QDomNodeList by it, and has no other use for it.
  - Qt's 'const_iterator QDomNodeList::begin() const': gives an iterator of
    C++, 'QDomNodeList::const_iterator', which has no cute class: '__iter__'
    goes through the elements where the class has 'at' and 'size'.
  - Qt's 'const_iterator QDomNodeList::end() const': gives an iterator of
    C++, 'QDomNodeList::const_iterator', which has no cute class: '__iter__'
    goes through the elements where the class has 'at' and 'size'.
  - Qt's 'const_iterator QDomNodeList::cbegin() const': gives an iterator of
    C++, 'QDomNodeList::const_iterator', which has no cute class: '__iter__'
    goes through the elements where the class has 'at' and 'size'.
  - Qt's 'const_iterator QDomNodeList::cend() const': gives an iterator of
    C++, 'QDomNodeList::const_iterator', which has no cute class: '__iter__'
    goes through the elements where the class has 'at' and 'size'.
  - Qt's 'const_reverse_iterator QDomNodeList::rbegin() const': gives an
    iterator of C++, 'QDomNodeList::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
  - Qt's 'const_reverse_iterator QDomNodeList::rend() const': gives an
    iterator of C++, 'QDomNodeList::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
  - Qt's 'const_reverse_iterator QDomNodeList::crbegin() const': gives an
    iterator of C++, 'QDomNodeList::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
  - Qt's 'const_reverse_iterator QDomNodeList::crend() const': gives an
    iterator of C++, 'QDomNodeList::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
  - Qt's 'const_iterator QDomNodeList::constBegin() const': gives an iterator
    of C++, 'QDomNodeList::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
  - Qt's 'const_iterator QDomNodeList::constEnd() const': gives an iterator
    of C++, 'QDomNodeList::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.

  What to expect
  --------------

  - The C++ QDomNodeList is created at the first use, not by
    'QDomNodeList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomNodeList back gives a copy the ritual made for
    Python, in a new cute QDomNodeList.
  - Each name of Qt's QDomNodeList that has no cute function yet, 'begin',
    'cbegin', 'cend', 'constBegin', 'constEnd', 'crbegin', 'crend', 'end',
    'rbegin', 'rend', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside QDomNodeList, each a class in here as in
  #  C++.

  class It(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDomNodeList::It: a plain Python object standing in
    front of one C++ QDomNodeList::It.

    C++ hands a QDomNodeList::It around as a copy, so every C++
    QDomNodeList::It behind a cute one is Python's own: it is removed, by the
    ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QDomNodeList::It that has a ritual and that Python
    can call so far, 4 names in all: '__eq__', '__ne__', 'findNextInOrder',
    'findPrevInOrder'. It can be made from Python, in 3 ways; see '__init__'.
    The data members of Qt's QDomNodeList::It that Python can read are
    attributes, 2 in all: 'parent', 'current'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'reference QDomNodeList::It::operator*() const': an operator
      Python has no name for.
    - Qt's 'pointer QDomNodeList::It::operator->() const': an operator Python
      has no name for.
    - Qt's 'It &QDomNodeList::It::operator++()': an operator Python has no
      name for.
    - Qt's 'It QDomNodeList::It::operator++(int a0)': an operator Python has
      no name for.
    - Qt's 'It &QDomNodeList::It::operator--()': an operator Python has no
      name for.
    - Qt's 'It QDomNodeList::It::operator--(int a0)': an operator Python has
      no name for.
    - Qt's 'QDomNodeList::It::~It()': the destructor: Python removes its C++
      QDomNodeList::It by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QDomNodeList::It is created at the first use, not by
      'QDomNodeList::It(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDomNodeList::It back gives a copy the ritual made
      for Python, in a new cute QDomNodeList::It.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QDomNodeListPrivate = WAIT['QDomNodeListPrivate']
      QDomNodePrivate = WAIT['QDomNodePrivate']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(QDomNodeListPrivate, QDomNodePrivate)
    @overload(QDomNodeListPrivate, NoneType)
    @overload(NoneType, QDomNodePrivate)
    @overload(NoneType, NoneType)
    def findNextInOrder(
        parent: Optional[QDomNodeListPrivate],
        current: Optional[QDomNodePrivate],
    ) -> Optional[QDomNodePrivate]:
      """
      Calls Qt's 'QDomNodePrivate *QDomNodeList::It::findNextInOrder(const
      QDomNodeListPrivate *parent, QDomNodePrivate *current)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdomnodelist-it.html#findNextInOrder

      Parameters
      ----------

      parent : Optional[QDomNodeListPrivate]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      current : Optional[QDomNodePrivate]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      Returns
      -------

      Optional[QDomNodePrivate]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  QDomNodePrivate *QDomNodeList::It::findNextInOrder(const
      #      QDomNodeListPrivate *parent, QDomNodePrivate *current)
      address = Rituals.callFrom(
          'QtXml',
          'ritual_ZN12QDomNodeList2It15findNextInOrderEPK19QDomNodeListPriv'
          'ateP15QDomNodePrivate',
          CuteMixin._addressOf(parent), CuteMixin._addressOf(current),
      )
      from . import QDomNodePrivate
      return QDomNodePrivate._cuteAt(address)

    @staticmethod
    @overload(QDomNodeListPrivate, QDomNodePrivate)
    @overload(QDomNodeListPrivate, NoneType)
    @overload(NoneType, QDomNodePrivate)
    @overload(NoneType, NoneType)
    def findPrevInOrder(
        parent: Optional[QDomNodeListPrivate],
        current: Optional[QDomNodePrivate],
    ) -> Optional[QDomNodePrivate]:
      """
      Calls Qt's 'QDomNodePrivate *QDomNodeList::It::findPrevInOrder(const
      QDomNodeListPrivate *parent, QDomNodePrivate *current)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdomnodelist-it.html#findPrevInOrder

      Parameters
      ----------

      parent : Optional[QDomNodeListPrivate]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      current : Optional[QDomNodePrivate]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      Returns
      -------

      Optional[QDomNodePrivate]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  QDomNodePrivate *QDomNodeList::It::findPrevInOrder(const
      #      QDomNodeListPrivate *parent, QDomNodePrivate *current)
      address = Rituals.callFrom(
          'QtXml',
          'ritual_ZN12QDomNodeList2It15findPrevInOrderEPK19QDomNodeListPriv'
          'ateP15QDomNodePrivate',
          CuteMixin._addressOf(parent), CuteMixin._addressOf(current),
      )
      from . import QDomNodePrivate
      return QDomNodePrivate._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDomNodeList::It'

    #  Qt's '~QDomNodeList::It()'. Naming it makes this a value class: Python
    #  owns every C++ QDomNodeList::It behind a cute one, and removes it by
    #  this ritual.
    __delete_ritual__ = 'ritual_ZN12QDomNodeList2ItD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDomNodeList::It, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    parent = Field()
    current = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @parent.GET
    def _getParent(self) -> Optional[QDomNodeListPrivate]:
      """
      Reads Qt's data member 'const QDomNodeListPrivate *
      QDomNodeList::It::parent'.
      """
      #  reads the data member const QDomNodeListPrivate *
      #      QDomNodeList::It::parent
      address = self.uglySide.call('ritual_get_12QDomNodeList2It6parent')
      from . import QDomNodeListPrivate
      return QDomNodeListPrivate._cuteAt(address)

    @current.GET
    def _getCurrent(self) -> Optional[QDomNodePrivate]:
      """
      Reads Qt's data member 'QDomNodePrivate * QDomNodeList::It::current'.
      """
      #  reads the data member QDomNodePrivate * QDomNodeList::It::current
      address = self.uglySide.call('ritual_get_12QDomNodeList2It7current')
      from . import QDomNodePrivate
      return QDomNodePrivate._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @parent.SET
    def _setParent(self, value: QDomNodeListPrivate) -> None:
      """
      Writes Qt's data member 'const QDomNodeListPrivate *
      QDomNodeList::It::parent'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      from . import QDomNodeListPrivate
      if not isinstance(value, (QDomNodeListPrivate, NoneType)):
        raise TypeException('parent', value, QDomNodeListPrivate, NoneType)
      #  writes the data member const QDomNodeListPrivate *
      #      QDomNodeList::It::parent
      self.uglySide.call(
          'ritual_set_12QDomNodeList2It6parent', self._addressOf(value),
      )

    @current.SET
    def _setCurrent(self, value: QDomNodePrivate) -> None:
      """
      Writes Qt's data member 'QDomNodePrivate * QDomNodeList::It::current'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QDomNodePrivate
      if not isinstance(value, (QDomNodePrivate, NoneType)):
        raise TypeException('current', value, QDomNodePrivate, NoneType)
      #  writes the data member QDomNodePrivate * QDomNodeList::It::current
      self.uglySide.call(
          'ritual_set_12QDomNodeList2It7current', self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> It:
      """
      Gives a new QDomNodeList::It made by Qt's copy constructor: a C++
      QDomNodeList::It of its own, which Python owns, holding what this one
      holds.
      """
      return QDomNodeList.It(self)

    def __deepcopy__(self, memo: dict) -> It:
      """As '__copy__': C++ copies a QDomNodeList::It whole."""
      return QDomNodeList.It(self)

    @overload(THIS)
    def __eq__(self, rhs: QDomNodeList.It) -> bool:
      """
      Calls Qt's 'bool operator==(const It &lhs, const It &rhs)'.

      Qt's own words: https://doc.qt.io/qt-6/qdomnodelist-it.html#operator==

      Parameters
      ----------

      rhs : QDomNodeList.It
        Passed on as a value: Qt reads the C++ QDomNodeList::It, which stays
        Python's own.
      """
      #  bool operator==(const It &lhs, const It &rhs)
      return Rituals.callFrom(
          'QtXml', 'ritual_ZeqRKN12QDomNodeList2ItES2_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ne__(self, rhs: QDomNodeList.It) -> bool:
      """
      Calls Qt's 'bool operator!=(const It &lhs, const It &rhs)'.

      Qt's own words: https://doc.qt.io/qt-6/qdomnodelist-it.html#operator!=

      Parameters
      ----------

      rhs : QDomNodeList.It
        Passed on as a value: Qt reads the C++ QDomNodeList::It, which stays
        Python's own.
      """
      #  bool operator!=(const It &lhs, const It &rhs)
      return Rituals.callFrom(
          'QtXml', 'ritual_ZneRKN12QDomNodeList2ItES2_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QDomNodeListPrivate, bool)
    @overload(NoneType, bool)
    def __init__(
        self,
        lp: Optional[QDomNodeListPrivate],
        start: bool,
    ) -> None:
      """
      Notes what was given, for Qt's 'QDomNodeList::It::It(const
      QDomNodeListPrivate *lp, bool start)', which is called at the first
      use.

      Qt's own words: https://doc.qt.io/qt-6/qdomnodelist-it.html#It

      Parameters
      ----------

      lp : Optional[QDomNodeListPrivate]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      start : bool
        Passed on as it is.
      """
      #  QDomNodeList::It::It(const QDomNodeListPrivate *lp, bool start)
      self._noteCreation(QDomNodeList.It, lambda: Rituals.callFrom(
          'QtXml', 'ritual_ZN12QDomNodeList2ItC1EPK19QDomNodeListPrivateb',
          self._addressOf(lp), start,
      ))

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QDomNodeList::It::It()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qdomnodelist-it.html#It
      """
      #  QDomNodeList::It::It()
      self._noteCreation(QDomNodeList.It, lambda: Rituals.callFrom(
          'QtXml', 'ritual_ZN12QDomNodeList2ItC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QDomNodeList.It) -> None:
      """
      Notes what was given, for Qt's 'QDomNodeList::It::It(const
      QDomNodeList::It &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qdomnodelist-it.html#It

      Parameters
      ----------

      other : QDomNodeList.It
        Passed on as a value: Qt reads the C++ QDomNodeList::It, which stays
        Python's own.
      """
      #  QDomNodeList::It::It(const QDomNodeList::It &other)
      self._noteCreation(QDomNodeList.It, lambda: Rituals.callFrom(
          'QtXml', 'ritual_ZN12QDomNodeList2ItC1ERKS0_',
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
  __qt_class__ = 'QDomNodeList'

  #  What C++ makes a QDomNodeList of, unasked, where a QDomNodeList is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QDomNodeList is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QDomNodeListPrivate',)

  #  Qt's '~QDomNodeList()'. Naming it makes this a value class: Python owns
  #  every C++ QDomNodeList behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QDomNodeListD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDomNodeList, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  impl = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @impl.GET
  def _getImpl(self) -> Optional[QDomNodeListPrivate]:
    """
    Reads Qt's data member 'QDomNodeListPrivate * QDomNodeList::impl'.
    """
    #  reads the data member QDomNodeListPrivate * QDomNodeList::impl
    address = self.uglySide.call('ritual_get_12QDomNodeList4impl')
    from . import QDomNodeListPrivate
    return QDomNodeListPrivate._cuteAt(address)

  @overload(int)
  def item(self, index: int) -> QDomNode:
    """
    Calls Qt's 'QDomNode QDomNodeList::item(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#item

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QDomNode
      A new cute QDomNode around the copy Qt gave back. Python owns it.
    """
    #  QDomNode QDomNodeList::item(int index) const
    address = self.uglySide.call('ritual_ZNK12QDomNodeList4itemEi', index)
    from . import QDomNode
    return QDomNode._cuteOwning(address)

  @overload(int)
  def at(self, index: int) -> QDomNode:
    """
    Calls Qt's 'QDomNode QDomNodeList::at(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#at

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QDomNode
      A new cute QDomNode around the copy Qt gave back. Python owns it.
    """
    #  QDomNode QDomNodeList::at(int index) const
    address = self.uglySide.call('ritual_ZNK12QDomNodeList2atEi', index)
    from . import QDomNode
    return QDomNode._cuteOwning(address)

  def length(self) -> int:
    """
    Calls Qt's 'int QDomNodeList::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#length
    """
    #  int QDomNodeList::length() const
    return self.uglySide.call('ritual_ZNK12QDomNodeList6lengthEv')

  def count(self) -> int:
    """
    Calls Qt's 'int QDomNodeList::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#count
    """
    #  int QDomNodeList::count() const
    return self.uglySide.call('ritual_ZNK12QDomNodeList5countEv')

  def size(self) -> int:
    """
    Calls Qt's 'int QDomNodeList::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#size
    """
    #  int QDomNodeList::size() const
    return self.uglySide.call('ritual_ZNK12QDomNodeList4sizeEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QDomNodeList::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#isEmpty
    """
    #  bool QDomNodeList::isEmpty() const
    return self.uglySide.call('ritual_ZNK12QDomNodeList7isEmptyEv')

  def noexceptLength(self) -> int:
    """
    Calls Qt's 'int QDomNodeList::noexceptLength() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#noexceptLength
    """
    #  int QDomNodeList::noexceptLength() const
    return self.uglySide.call('ritual_ZNK12QDomNodeList14noexceptLengthEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @impl.SET
  def _setImpl(self, value: QDomNodeListPrivate) -> None:
    """
    Writes Qt's data member 'QDomNodeListPrivate * QDomNodeList::impl'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QDomNodeListPrivate
    if not isinstance(value, (QDomNodeListPrivate, NoneType)):
      raise TypeException('impl', value, QDomNodeListPrivate, NoneType)
    #  writes the data member QDomNodeListPrivate * QDomNodeList::impl
    self.uglySide.call(
        'ritual_set_12QDomNodeList4impl', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDomNodeList:
    """
    Gives a new QDomNodeList made by Qt's copy constructor: a C++
    QDomNodeList of its own, which Python owns, holding what this one holds.
    """
    return QDomNodeList(self)

  def __deepcopy__(self, memo: dict) -> QDomNodeList:
    """As '__copy__': C++ copies a QDomNodeList whole."""
    return QDomNodeList(self)

  def __iter__(self) -> Iterator[QDomNode]:
    """
    Gives each element in turn, as 'at' gives it, from the first up to the
    count 'size' gives. Qt goes through them by 'begin()' and 'end()', whose
    iterators have no cute class: this stands in for them.
    """
    for index in range(self.size()):
      yield self.at(index)

  @overload(THIS)
  def __eq__(self, rhs: QDomNodeList) -> bool:
    """
    Calls Qt's 'bool operator==(const QDomNodeList &lhs, const QDomNodeList
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#operator==

    Parameters
    ----------

    rhs : QDomNodeList
      Passed on as a value: Qt reads the C++ QDomNodeList, which stays
      Python's own.
    """
    #  bool operator==(const QDomNodeList &lhs, const QDomNodeList &rhs)
    return Rituals.callFrom(
        'QtXml', 'ritual_ZeqRK12QDomNodeListS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QDomNodeList) -> bool:
    """
    Calls Qt's 'bool operator!=(const QDomNodeList &lhs, const QDomNodeList
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#operator!=

    Parameters
    ----------

    rhs : QDomNodeList
      Passed on as a value: Qt reads the C++ QDomNodeList, which stays
      Python's own.
    """
    #  bool operator!=(const QDomNodeList &lhs, const QDomNodeList &rhs)
    return Rituals.callFrom(
        'QtXml', 'ritual_ZneRK12QDomNodeListS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDomNodeList::QDomNodeList()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#QDomNodeList
    """
    #  QDomNodeList::QDomNodeList()
    self._noteCreation(QDomNodeList, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN12QDomNodeListC1Ev',
    ))

  @overload(THIS)
  def __init__(self, nodeList: QDomNodeList) -> None:
    """
    Notes what was given, for Qt's 'QDomNodeList::QDomNodeList(const
    QDomNodeList &nodeList)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#QDomNodeList

    Parameters
    ----------

    nodeList : QDomNodeList
      Passed on as a value: Qt reads the C++ QDomNodeList, which stays
      Python's own.
    """
    #  QDomNodeList::QDomNodeList(const QDomNodeList &nodeList)
    self._noteCreation(QDomNodeList, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN12QDomNodeListC1ERKS_', self._valueOf(nodeList),
    ))

  @overload(QDomNodeListPrivate)
  @overload(NoneType)
  def __init__(self, a0: Optional[QDomNodeListPrivate]) -> None:
    """
    Notes what was given, for Qt's
    'QDomNodeList::QDomNodeList(QDomNodeListPrivate *a0)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#QDomNodeList

    Parameters
    ----------

    a0 : Optional[QDomNodeListPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDomNodeList::QDomNodeList(QDomNodeListPrivate *a0)
    self._noteCreation(QDomNodeList, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN12QDomNodeListC1EP19QDomNodeListPrivate',
        self._addressOf(a0),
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

  @staticmethod
  def begin(*__, **_) -> Never:
    """
    Qt's 'const_iterator QDomNodeList::begin() const': gives an iterator of
    C++, 'QDomNodeList::const_iterator', which has no cute class: '__iter__'
    goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QDomNodeList.begin' has no cute function yet. Qt's "
        "'const_iterator QDomNodeList::begin() const': gives an iterator of "
        "C++, 'QDomNodeList::const_iterator', which has no cute class: "
        "'__iter__' goes through the elements where the class has 'at' and "
        "'size'.")

  @staticmethod
  def cbegin(*__, **_) -> Never:
    """
    Qt's 'const_iterator QDomNodeList::cbegin() const': gives an iterator of
    C++, 'QDomNodeList::const_iterator', which has no cute class: '__iter__'
    goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QDomNodeList.cbegin' has no cute function yet. Qt's "
        "'const_iterator QDomNodeList::cbegin() const': gives an iterator "
        "of C++, 'QDomNodeList::const_iterator', which has no cute class: "
        "'__iter__' goes through the elements where the class has 'at' and "
        "'size'.")

  @staticmethod
  def cend(*__, **_) -> Never:
    """
    Qt's 'const_iterator QDomNodeList::cend() const': gives an iterator of
    C++, 'QDomNodeList::const_iterator', which has no cute class: '__iter__'
    goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QDomNodeList.cend' has no cute function yet. Qt's 'const_iterator "
        "QDomNodeList::cend() const': gives an iterator of C++, "
        "'QDomNodeList::const_iterator', which has no cute class: "
        "'__iter__' goes through the elements where the class has 'at' and "
        "'size'.")

  @staticmethod
  def constBegin(*__, **_) -> Never:
    """
    Qt's 'const_iterator QDomNodeList::constBegin() const': gives an iterator
    of C++, 'QDomNodeList::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QDomNodeList.constBegin' has no cute function yet. Qt's "
        "'const_iterator QDomNodeList::constBegin() const': gives an "
        "iterator of C++, 'QDomNodeList::const_iterator', which has no cute "
        "class: '__iter__' goes through the elements where the class has "
        "'at' and 'size'.")

  @staticmethod
  def constEnd(*__, **_) -> Never:
    """
    Qt's 'const_iterator QDomNodeList::constEnd() const': gives an iterator
    of C++, 'QDomNodeList::const_iterator', which has no cute class:
    '__iter__' goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QDomNodeList.constEnd' has no cute function yet. Qt's "
        "'const_iterator QDomNodeList::constEnd() const': gives an iterator "
        "of C++, 'QDomNodeList::const_iterator', which has no cute class: "
        "'__iter__' goes through the elements where the class has 'at' and "
        "'size'.")

  @staticmethod
  def crbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QDomNodeList::crbegin() const': gives an
    iterator of C++, 'QDomNodeList::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
    """
    raise NotImplementedError(
        "'QDomNodeList.crbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QDomNodeList::crbegin() const': gives an "
        "iterator of C++, 'QDomNodeList::const_reverse_iterator', which has "
        "no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")

  @staticmethod
  def crend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QDomNodeList::crend() const': gives an
    iterator of C++, 'QDomNodeList::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
    """
    raise NotImplementedError(
        "'QDomNodeList.crend' has no cute function yet. Qt's "
        "'const_reverse_iterator QDomNodeList::crend() const': gives an "
        "iterator of C++, 'QDomNodeList::const_reverse_iterator', which has "
        "no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")

  @staticmethod
  def end(*__, **_) -> Never:
    """
    Qt's 'const_iterator QDomNodeList::end() const': gives an iterator of
    C++, 'QDomNodeList::const_iterator', which has no cute class: '__iter__'
    goes through the elements where the class has 'at' and 'size'.
    """
    raise NotImplementedError(
        "'QDomNodeList.end' has no cute function yet. Qt's 'const_iterator "
        "QDomNodeList::end() const': gives an iterator of C++, "
        "'QDomNodeList::const_iterator', which has no cute class: "
        "'__iter__' goes through the elements where the class has 'at' and "
        "'size'.")

  @staticmethod
  def rbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QDomNodeList::rbegin() const': gives an
    iterator of C++, 'QDomNodeList::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
    """
    raise NotImplementedError(
        "'QDomNodeList.rbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QDomNodeList::rbegin() const': gives an "
        "iterator of C++, 'QDomNodeList::const_reverse_iterator', which has "
        "no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")

  @staticmethod
  def rend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QDomNodeList::rend() const': gives an
    iterator of C++, 'QDomNodeList::const_reverse_iterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
    """
    raise NotImplementedError(
        "'QDomNodeList.rend' has no cute function yet. Qt's "
        "'const_reverse_iterator QDomNodeList::rend() const': gives an "
        "iterator of C++, 'QDomNodeList::const_reverse_iterator', which has "
        "no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")
