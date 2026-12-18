"""
QDomNodeList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtXml/qdom.h, Qt
#  6.12.0. Changes made here are lost, save '__iter__', '__reversed__',
#  'begin', 'cbegin', 'cend', 'constBegin', 'constEnd', 'crbegin', 'crend',
#  'end', 'rbegin', 'rend', written by hand on 2026-12-05 (the docstrings and
#  messages of 'crbegin', 'crend', 'rbegin' and 'rend' written anew by hand
#  on 2026-12-12; 'begin', 'cbegin', 'cend', 'constBegin', 'constEnd' and
#  'end' again on 2026-12-13), and 'const_iterator', written by hand on
#  2026-12-13, and '__len__', written by hand on 2026-12-17, and
#  'const_iterator.__getitem__', 'const_iterator.__add__',
#  'const_iterator.__iadd__', 'const_iterator.__isub__',
#  'const_iterator._cuteSteps', written by hand on 2026-12-18, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator, Never, Optional

  from . import QDomNode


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
  call so far, 14 names in all: 'item', 'at', 'length', 'count', 'size',
  'isEmpty', '__eq__', '__ne__', 'begin', 'end', 'cbegin', 'cend',
  'constBegin', 'constEnd'. It can be made from Python, in 3 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomNodeList &QDomNodeList::operator=(const QDomNodeList &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QDomNodeList::~QDomNodeList()': the destructor: Python removes its
    C++ QDomNodeList by it, and has no other use for it.
  - Qt's 'const_reverse_iterator QDomNodeList::rbegin() const': gives an
    iterator of C++, 'QDomNodeList::const_reverse_iterator', which has no
    cute class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QDomNodeList::rend() const': gives an
    iterator of C++, 'QDomNodeList::const_reverse_iterator', which has no
    cute class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QDomNodeList::crbegin() const': gives an
    iterator of C++, 'QDomNodeList::const_reverse_iterator', which has no
    cute class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QDomNodeList::crend() const': gives an
    iterator of C++, 'QDomNodeList::const_reverse_iterator', which has no
    cute class: Python goes through it backwards with reversed(x).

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
  - Each name of Qt's QDomNodeList that has no cute function yet,
    'crbegin', 'crend', 'rbegin', 'rend', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's 'begin', 'end', 'cbegin', 'cend', 'constBegin' and 'constEnd' are
    written by hand: each gives a cute 'QDomNodeList.const_iterator', the
    class Qt writes as 'It' and names 'const_iterator' in its public part,
    on rituals written by hand, as below. It holds the QDomNodeList.
  """

  class const_iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDomNodeList::const_iterator: a plain Python
    object standing in front of one, which stands at a node of a
    QDomNodeList and steps from the first node to the last, or back.
    'begin', 'cbegin', 'constBegin', 'end', 'cend' and 'constEnd' give it.
    Qt writes the class as 'It' in a private part of QDomNodeList, and names
    it in its public part, 'using const_iterator = It;': Python names it by
    that public name only, as the rituals do. Written by hand on
    2026-12-13, on rituals written by hand; no class run writes it.

    A C++ QDomNodeList::const_iterator behind a cute one is Python's own,
    made for it by a ritual: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes. It holds the
    QDomNodeList that gave it, which so lives at least as long.

    Qt writes four operators on it: '*it', the node it stands at; '++it'
    and '--it', one step on and one step back; and 'it == other'. Python
    has no '*it' and no '++', so they go by the names every cute iterator
    written by hand has: 'it[0]' and 'it += 1'.

    What exists
    -----------

    - 'it[0]', C++'s '*it': the node the iterator stands at, a QDomNode,
      as 'QDomNodeList.at' gives it. 'it[n]' is the node 'n' steps on,
      back with 'n' below 0, as C++'s '*std::next(it, n)'.
    - 'it += n' and 'it -= n' step this one, 'n' times Qt's '++it' or
      '--it', as C++'s 'std::advance(it, n)': C++'s '++it' is 'it += 1' and
      '--it' is 'it -= 1'.
    - 'it + n', 'n + it' and 'it - n': a new iterator 'n' steps on, or
      back, as C++'s 'std::next(it, n)'; 'it + 0' is a copy of the
      iterator.
    - 'it == other' and 'it != other', as C++ compares them: whether both
      stand at the same node.
    - 'for node in it': each node from the one it stands at to the last,
      as C++'s 'for (; it != x.cend(); ++it)' reads them; the iterator
      itself stays where it stands.

    What to expect
    --------------

    - Python cannot make one: a function of the QDomNodeList gives it.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - Qt's iterator steps one node at a time, so it has no 'it - other'
      and no 'it < other': Qt writes neither. 'x.size()' is the count.
    - As in C++, the iterator reads the QDomNodeList it came from, and the
      nodes of the document by their place: a step past the last node or
      before the first is not checked, but one further than the list is
      long is refused, with IndexError (Qt takes the steps one at a time,
      and such a step lands outside the list from wherever the iterator
      stands). One step on from where 'end' stands is
      the first node again; one step back from the first is no node at
      all, where 'it[0]' gives a QDomNode whose 'isNull()' is True. A node
      taken out of the document while an iterator stands at it leaves the
      iterator reading what is gone: walk it before changing the document.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDomNodeList::const_iterator'

    #  The ritual removing a C++ QDomNodeList::const_iterator a ritual made
    #  for Python. Naming it makes Python own every one behind a cute one.
    __delete_ritual__ = (
        'ritual_drop_QDomNodeList__QDomNodeList_const_iterator')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int)
    def __getitem__(self, n: int) -> QDomNode:
      """
      Calls Qt's 'reference QDomNodeList::const_iterator::operator*()
      const', by a ritual written by hand: the node 'n' steps on from where
      the iterator stands, back with 'n' below 0, as C++'s
      '*std::next(it, n)'; 'it[0]' is the one it stands at, C++'s '*it'. As
      in C++, a step past the nodes of the QDomNodeList is not checked, but
      for one further than the list is long.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      QDomNode
        A new cute QDomNode around the copy Qt gave back. Python owns it.
        Where the iterator stands at no node, its 'isNull()' is True.

      Raises
      ------

      IndexError
        The iterator would stand more steps away than the list has nodes,
        past its first or its last.
      """
      #  reference const_iterator::operator*() const
      self._cuteSteps(n)
      address = self.uglySide.call(
          'ritual_cute_dom_node_list_iterator_at', n,
      )
      from . import QDomNode
      return QDomNode._cuteOwning(address)

    @overload(THIS)
    def __eq__(self, other: QDomNodeList.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator==(const const_iterator &lhs, const
      const_iterator &rhs)' of QDomNodeList::const_iterator, by a ritual
      written by hand: whether both stand at the same node.

      Parameters
      ----------

      other : QDomNodeList.const_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator==(const const_iterator &lhs, const const_iterator
      #      &rhs)
      return self.uglySide.call(
          'ritual_cute_dom_node_list_iterator_equal',
          self._valueOf(other),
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
    def __ne__(self, other: QDomNodeList.const_iterator) -> bool:
      """
      Calls Qt's 'bool operator!=(const const_iterator &lhs, const
      const_iterator &rhs)' of QDomNodeList::const_iterator, which is
      '!(lhs == rhs)': on the ritual of '__eq__'.

      Parameters
      ----------

      other : QDomNodeList.const_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator!=(const const_iterator &lhs, const const_iterator
      #      &rhs), as !(lhs == rhs)
      return not self.uglySide.call(
          'ritual_cute_dom_node_list_iterator_equal',
          self._valueOf(other),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __add__(self, n: int) -> QDomNodeList.const_iterator:
      """
      Gives a new iterator 'n' steps on, towards the last node, back with
      'n' below 0, as C++'s 'std::next(it, n)', which runs Qt's
      'operator++()' or 'operator--()' of QDomNodeList::const_iterator 'n'
      times on a copy: by a ritual written by hand. 'it + 0' is a copy of
      the iterator. It holds the QDomNodeList this one holds.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      QDomNodeList.const_iterator
        A new cute QDomNodeList::const_iterator around the one the ritual
        made. Python owns it.

      Raises
      ------

      IndexError
        The iterator would stand more steps away than the list has nodes,
        past its first or its last.
      """
      #  std::next(it, n), on const_iterator &const_iterator::operator++()
      #      and operator--()
      self._cuteSteps(n)
      address = self.uglySide.call(
          'ritual_cute_dom_node_list_iterator_plus', n,
      )
      made = QDomNodeList.const_iterator._cuteOwning(address)
      made._standOn(*(self.__stands_on__ or ()))
      return made

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __radd__(self, n: int) -> QDomNodeList.const_iterator:
      """
      As '__add__': 'n + it' is 'it + n'.
      """
      return self + n

    @overload.fallback
    def __radd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __sub__(self, n: int) -> QDomNodeList.const_iterator:
      """
      Gives a new iterator 'n' steps back, as C++'s 'std::prev(it, n)': as
      '__add__' with '-n'. Qt writes no 'it - other' for two iterators:
      its iterator steps one node at a time.
      """
      return self + -n

    @overload.fallback
    def __sub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __iadd__(self, n: int) -> QDomNodeList.const_iterator:
      """
      Steps this iterator 'n' nodes on, towards the last, back with 'n'
      below 0, as C++'s 'std::advance(it, n)', which runs Qt's
      'const_iterator &QDomNodeList::const_iterator::operator++()' or
      'operator--()' 'n' times: by a ritual written by hand. C++'s '++it'
      is 'it += 1'.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Raises
      ------

      IndexError
        The iterator would stand more steps away than the list has nodes,
        past its first or its last.
      """
      #  std::advance(it, n), on const_iterator
      #      &const_iterator::operator++() and operator--()
      self._cuteSteps(n)
      self.uglySide.call(
          'ritual_cute_dom_node_list_iterator_step', n,
      )
      return self

    @overload.fallback
    def __iadd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __isub__(self, n: int) -> QDomNodeList.const_iterator:
      """
      Steps this iterator 'n' nodes back, as '__iadd__' with '-n': on the
      ritual of '__iadd__'; C++'s '--it' is 'it -= 1'.

      Parameters
      ----------

      n : int
        Passed on as its negative.

      Raises
      ------

      IndexError
        The iterator would stand more steps away than the list has nodes,
        past its first or its last.
      """
      #  std::advance(it, -n), on const_iterator
      #      &const_iterator::operator--() and operator++()
      self._cuteSteps(n)
      self.uglySide.call(
          'ritual_cute_dom_node_list_iterator_step', -n,
      )
      return self

    @overload.fallback
    def __isub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    def __iter__(self) -> Iterator[QDomNode]:
      """
      Gives each node from the one this iterator stands at to the last of
      the QDomNodeList, as C++'s 'for (; it != x.cend(); ++it)' reads
      them, as 'for node in x.begin()'. Written by hand: a copy of the
      iterator, 'it + 0', steps on by '+= 1' until it equals 'cend()' of
      the QDomNodeList the iterator holds, and '[0]' reads each; the
      iterator itself stays where it stands. The walk ends as well where
      the copy stands at no node at all, as Qt's 'begin()' does for a node
      that has no children, and one stepped back past the first node:
      Qt's '++it' leaves such an iterator where it is, so C++'s loop
      would not end. As in C++, the document must not change while the
      walk goes on.

      Returns
      -------

      Iterator[QDomNode]
        Each node, as '__getitem__' gives it.

      Raises
      ------

      TypeError
        The iterator holds no QDomNodeList: no function of one gave it.
      """
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QDomNodeList):
          break
      else:
        infoSpec = """This const_iterator holds no %s, so where it
        ends is not known: no function of one gave it."""
        raise TypeError(' '.join((infoSpec % 'QDomNodeList').split()))
      walker = self + 0
      end = owner.cend()

      def walk() -> Iterator[QDomNode]:
        """Reads each, from where the iterator stands."""
        while walker != end:
          node = walker[0]
          if node.isNull():
            return
          yield node
          #  'walker += 1' would bind a name of this function.
          walker.__iadd__(1)

      return walk()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def _cuteSteps(self, n: int) -> None:
      """
      Refuses a step further than the QDomNodeList the iterator holds is
      long: from wherever it stands, such a step lands past the first node
      or the last, and Qt steps one node at a time, 'n' times. Written by
      hand on 2026-12-18.

      Parameters
      ----------

      n : int
        The steps, back with 'n' below 0.

      Raises
      ------

      IndexError
        The steps are more than the list has nodes.
      """
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QDomNodeList):
          if abs(n) > owner.size():
            infoSpec = """There is no node %d steps away: the list has %d
            nodes."""
            words = infoSpec % (n, owner.size())
            raise IndexError(' '.join(words.split()))
          return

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

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    count 'size' gives. Qt goes through them by 'begin()' and 'end()', and
    so does 'for node in x.begin()'; this is Python's word for it.
    """
    for index in range(self.size()):
      yield self.at(index)

  def __reversed__(self) -> Iterator[QDomNode]:
    """
    Gives each element in turn, as 'at' gives it, from the last down to the
    first. Qt goes through them backwards by 'rbegin()' and 'rend()', whose
    iterators have no cute class: this stands in for them.
    """
    for index in range(self.size() - 1, -1, -1):
      yield self.at(index)

  def __len__(self) -> int:
    """Gives how many nodes it holds, as 'size()'. Written by hand."""
    return self.size()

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
    Calls Qt's 'QDomNodeList::QDomNodeList(const QDomNodeList &nodeList)' at
    once, as C++ does: Qt reads what it is handed as it is now.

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
    self._getUglySide()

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

  def begin(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QDomNodeList::begin() const'. Written by
    hand: the iterator, the class Qt writes as 'It' and names
    'const_iterator', is the cute QDomNodeList.const_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#begin

    Returns
    -------

    const_iterator
      A new cute QDomNodeList::const_iterator around the copy Qt gave back.
      Python owns it, and it holds this QDomNodeList.
    """
    #  const_iterator QDomNodeList::begin() const
    address = self.uglySide.call('ritual_ZNK12QDomNodeList5beginEv')
    iterator = QDomNodeList.const_iterator._cuteOwning(address)
    #  The iterator reads this QDomNodeList as long as it lives.
    iterator._standOn(self)
    return iterator

  def cbegin(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QDomNodeList::cbegin() const'. Written by
    hand: the iterator, the class Qt writes as 'It' and names
    'const_iterator', is the cute QDomNodeList.const_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#cbegin

    Returns
    -------

    const_iterator
      A new cute QDomNodeList::const_iterator around the copy Qt gave back.
      Python owns it, and it holds this QDomNodeList.
    """
    #  const_iterator QDomNodeList::cbegin() const
    address = self.uglySide.call('ritual_ZNK12QDomNodeList6cbeginEv')
    iterator = QDomNodeList.const_iterator._cuteOwning(address)
    #  The iterator reads this QDomNodeList as long as it lives.
    iterator._standOn(self)
    return iterator

  def cend(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QDomNodeList::cend() const'. Written by
    hand: the iterator, the class Qt writes as 'It' and names
    'const_iterator', is the cute QDomNodeList.const_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#cend

    Returns
    -------

    const_iterator
      A new cute QDomNodeList::const_iterator around the copy Qt gave back.
      Python owns it, and it holds this QDomNodeList.
    """
    #  const_iterator QDomNodeList::cend() const
    address = self.uglySide.call('ritual_ZNK12QDomNodeList4cendEv')
    iterator = QDomNodeList.const_iterator._cuteOwning(address)
    #  The iterator reads this QDomNodeList as long as it lives.
    iterator._standOn(self)
    return iterator

  def constBegin(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QDomNodeList::constBegin() const'. Written by
    hand: the iterator, the class Qt writes as 'It' and names
    'const_iterator', is the cute QDomNodeList.const_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#constBegin

    Returns
    -------

    const_iterator
      A new cute QDomNodeList::const_iterator around the copy Qt gave back.
      Python owns it, and it holds this QDomNodeList.
    """
    #  const_iterator QDomNodeList::constBegin() const
    address = self.uglySide.call('ritual_ZNK12QDomNodeList10constBeginEv')
    iterator = QDomNodeList.const_iterator._cuteOwning(address)
    #  The iterator reads this QDomNodeList as long as it lives.
    iterator._standOn(self)
    return iterator

  def constEnd(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QDomNodeList::constEnd() const'. Written by
    hand: the iterator, the class Qt writes as 'It' and names
    'const_iterator', is the cute QDomNodeList.const_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#constEnd

    Returns
    -------

    const_iterator
      A new cute QDomNodeList::const_iterator around the copy Qt gave back.
      Python owns it, and it holds this QDomNodeList.
    """
    #  const_iterator QDomNodeList::constEnd() const
    address = self.uglySide.call('ritual_ZNK12QDomNodeList8constEndEv')
    iterator = QDomNodeList.const_iterator._cuteOwning(address)
    #  The iterator reads this QDomNodeList as long as it lives.
    iterator._standOn(self)
    return iterator

  @staticmethod
  def crbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QDomNodeList::crbegin() const': gives
    'QDomNodeList::const_reverse_iterator', which is
    'std::reverse_iterator<QDomNodeList::It>', a specialization of a class
    template of the C++ standard library, and has no cute class. Python goes
    through it backwards with reversed(x).

    The road, which needs a file this one is not: a cute class
    'QDomNodeList.const_reverse_iterator', written inside QDomNodeList,
    reading the QDomNode it stands at and stepping on, on rituals written by
    hand for 'operator*', 'operator++' and 'operator==' of
    std::reverse_iterator, in this class's ritual file (QDomNodeList::It
    steps one place at a time, so there is no 'operator[]'); and its line in
    the table '__late_names__' of QtXml/__init__.py, which PackageGenerator
    writes, without which the class cannot be made. The ritual of this
    function, 'ritual_ZNK12QDomNodeList7crbeginEv', and the one removing what
    it gives,
    'ritual_drop_QDomNodeList__QDomNodeList_const_reverse_iterator', are
    built already. Written by hand on 2026-12-12.
    """
    raise NotImplementedError(
        "'QDomNodeList.crbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QDomNodeList::crbegin() const' gives "
        "'std::reverse_iterator<QDomNodeList::It>', which has no cute "
        "class: Python goes through it backwards with reversed(x). A cute "
        "class 'QDomNodeList.const_reverse_iterator' would cover it, with "
        "its line in '__late_names__' of QtXml/__init__.py; see the "
        "docstring.")

  @staticmethod
  def crend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QDomNodeList::crend() const': gives
    'QDomNodeList::const_reverse_iterator', which is
    'std::reverse_iterator<QDomNodeList::It>', a specialization of a class
    template of the C++ standard library, and has no cute class. Python goes
    through it backwards with reversed(x).

    The road, which needs a file this one is not: a cute class
    'QDomNodeList.const_reverse_iterator', written inside QDomNodeList,
    reading the QDomNode it stands at and stepping on, on rituals written by
    hand for 'operator*', 'operator++' and 'operator==' of
    std::reverse_iterator, in this class's ritual file (QDomNodeList::It
    steps one place at a time, so there is no 'operator[]'); and its line in
    the table '__late_names__' of QtXml/__init__.py, which PackageGenerator
    writes, without which the class cannot be made. The ritual of this
    function, 'ritual_ZNK12QDomNodeList5crendEv', and the one removing what
    it gives,
    'ritual_drop_QDomNodeList__QDomNodeList_const_reverse_iterator', are
    built already. Written by hand on 2026-12-12.
    """
    raise NotImplementedError(
        "'QDomNodeList.crend' has no cute function yet. Qt's "
        "'const_reverse_iterator QDomNodeList::crend() const' gives "
        "'std::reverse_iterator<QDomNodeList::It>', which has no cute "
        "class: Python goes through it backwards with reversed(x). A cute "
        "class 'QDomNodeList.const_reverse_iterator' would cover it, with "
        "its line in '__late_names__' of QtXml/__init__.py; see the "
        "docstring.")

  def end(self) -> const_iterator:
    """
    Calls Qt's 'const_iterator QDomNodeList::end() const'. Written by
    hand: the iterator, the class Qt writes as 'It' and names
    'const_iterator', is the cute QDomNodeList.const_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qdomnodelist.html#end

    Returns
    -------

    const_iterator
      A new cute QDomNodeList::const_iterator around the copy Qt gave back.
      Python owns it, and it holds this QDomNodeList.
    """
    #  const_iterator QDomNodeList::end() const
    address = self.uglySide.call('ritual_ZNK12QDomNodeList3endEv')
    iterator = QDomNodeList.const_iterator._cuteOwning(address)
    #  The iterator reads this QDomNodeList as long as it lives.
    iterator._standOn(self)
    return iterator

  @staticmethod
  def rbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QDomNodeList::rbegin() const': gives
    'QDomNodeList::const_reverse_iterator', which is
    'std::reverse_iterator<QDomNodeList::It>', a specialization of a class
    template of the C++ standard library, and has no cute class. Python goes
    through it backwards with reversed(x).

    The road, which needs a file this one is not: a cute class
    'QDomNodeList.const_reverse_iterator', written inside QDomNodeList,
    reading the QDomNode it stands at and stepping on, on rituals written by
    hand for 'operator*', 'operator++' and 'operator==' of
    std::reverse_iterator, in this class's ritual file (QDomNodeList::It
    steps one place at a time, so there is no 'operator[]'); and its line in
    the table '__late_names__' of QtXml/__init__.py, which PackageGenerator
    writes, without which the class cannot be made. The ritual of this
    function, 'ritual_ZNK12QDomNodeList6rbeginEv', and the one removing what
    it gives,
    'ritual_drop_QDomNodeList__QDomNodeList_const_reverse_iterator', are
    built already. Written by hand on 2026-12-12.
    """
    raise NotImplementedError(
        "'QDomNodeList.rbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QDomNodeList::rbegin() const' gives "
        "'std::reverse_iterator<QDomNodeList::It>', which has no cute "
        "class: Python goes through it backwards with reversed(x). A cute "
        "class 'QDomNodeList.const_reverse_iterator' would cover it, with "
        "its line in '__late_names__' of QtXml/__init__.py; see the "
        "docstring.")

  @staticmethod
  def rend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QDomNodeList::rend() const': gives
    'QDomNodeList::const_reverse_iterator', which is
    'std::reverse_iterator<QDomNodeList::It>', a specialization of a class
    template of the C++ standard library, and has no cute class. Python goes
    through it backwards with reversed(x).

    The road, which needs a file this one is not: a cute class
    'QDomNodeList.const_reverse_iterator', written inside QDomNodeList,
    reading the QDomNode it stands at and stepping on, on rituals written by
    hand for 'operator*', 'operator++' and 'operator==' of
    std::reverse_iterator, in this class's ritual file (QDomNodeList::It
    steps one place at a time, so there is no 'operator[]'); and its line in
    the table '__late_names__' of QtXml/__init__.py, which PackageGenerator
    writes, without which the class cannot be made. The ritual of this
    function, 'ritual_ZNK12QDomNodeList4rendEv', and the one removing what it
    gives, 'ritual_drop_QDomNodeList__QDomNodeList_const_reverse_iterator',
    are built already. Written by hand on 2026-12-12.
    """
    raise NotImplementedError(
        "'QDomNodeList.rend' has no cute function yet. Qt's "
        "'const_reverse_iterator QDomNodeList::rend() const' gives "
        "'std::reverse_iterator<QDomNodeList::It>', which has no cute "
        "class: Python goes through it backwards with reversed(x). A cute "
        "class 'QDomNodeList.const_reverse_iterator' would cover it, with "
        "its line in '__late_names__' of QtXml/__init__.py; see the "
        "docstring.")
