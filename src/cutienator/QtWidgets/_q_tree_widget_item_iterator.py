"""
QTreeWidgetItemIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qtreewidgetitemiterator.h, Qt 6.12.0. Changes made here are
#  lost, save '__init__', '__iter__', '__next__', '__reversed__', '__doc__',
#  written by hand on 2026-12-12, and '__init__', '__next__', '__reversed__',
#  '__iadd__', '__isub__', '_noteItem', '_needItem', written by hand on
#  2026-12-23, and '_watched', '__delete_ritual__', '__init__', written by
#  hand on 2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import EndMark, Rituals, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator, Optional

  from . import QTreeWidget, QTreeWidgetItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTreeWidget = WAIT['QTreeWidget']
  QTreeWidgetItem = WAIT['QTreeWidgetItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTreeWidgetItemIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTreeWidgetItemIterator: a plain Python object
  standing in front of one C++ QTreeWidgetItemIterator.

  C++ hands a QTreeWidgetItemIterator around as a copy, so every C++
  QTreeWidgetItemIterator behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTreeWidgetItemIterator that has a ritual and that
  Python can call so far, 5 names in all: '__iadd__', '__isub__',
  '__iter__', '__next__', '__reversed__'. It can be made from Python, in 3
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTreeWidgetItemIterator::~QTreeWidgetItemIterator()': the
    destructor: Python removes its C++ QTreeWidgetItemIterator by it, and has
    no other use for it.
  - Qt's 'QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator=(const
    QTreeWidgetItemIterator &it)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'const QTreeWidgetItemIterator
    QTreeWidgetItemIterator::operator++(int a0)': the step of 'operator++()',
    which '__next__' takes, giving a copy of the iterator from before it,
    which Python has no use for.
  - Qt's 'const QTreeWidgetItemIterator
    QTreeWidgetItemIterator::operator--(int a0)': the step of 'operator--()',
    which '__reversed__' takes, giving a copy of the iterator from before
    it, which Python has no use for.

  What has no ritual
  ------------------

  3 of the 15 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QTreeWidgetItemIterator is created at the first use, not by
    'QTreeWidgetItemIterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTreeWidgetItemIterator back gives a copy the ritual
    made for Python, in a new cute QTreeWidgetItemIterator.
  - The iterator is an iterator of Python, written by hand: 'next(it)'
    gives the item it stands at, as Qt's 'operator*()' reads it, and steps
    it on to the next item its flags let through by Qt's 'operator++()';
    at the end, where 'operator*()' gives no item, it raises
    'StopIteration'. So 'for item in QTreeWidgetItemIterator(tree)' goes
    through the items as C++ writes 'while (*it) { ...; ++it; }'.
    'reversed(it)' goes back from the item it stands at to the first, by
    Qt's 'operator--()' on a copy, and leaves 'it' where it stands. Python
    has no operator of its own for either step, nor for 'operator*()';
    'it += n' and 'it -= n' are Qt's 'operator+=' and 'operator-='.
  - An iterator holds the tree it goes through, written by hand in each
    form of '__init__': Qt's iterator reads the model of the tree as long
    as it lives, its removal included, so a tree Python owns is removed
    only after every iterator of it. A tree Qt owns, Qt removes when it
    sees fit: let every iterator of it go before that.
  """

  #  The enums Qt writes inside QTreeWidgetItemIterator, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class IteratorFlag(CuteFlags):
    """
    The flags enum 'QTreeWidgetItemIterator::IteratorFlag' of Qt, with the 20
    names Qt gives in it. Qt names the type of its combinations
    'QTreeWidgetItemIterator::IteratorFlags'.
    """

    All = 0x0
    Hidden = 0x1
    NotHidden = 0x2
    Selected = 0x4
    Unselected = 0x8
    Selectable = 0x10
    NotSelectable = 0x20
    DragEnabled = 0x40
    DragDisabled = 0x80
    DropEnabled = 0x100
    DropDisabled = 0x200
    HasChildren = 0x400
    NoChildren = 0x800
    Checked = 0x1000
    NotChecked = 0x2000
    Enabled = 0x4000
    Disabled = 0x8000
    Editable = 0x10000
    NotEditable = 0x20000
    UserFlag = 0x1000000

  IteratorFlags = IteratorFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTreeWidgetItemIterator'

  #  Naming it makes this a value class: Python owns every C++
  #  QTreeWidgetItemIterator behind a cute one, and removes it by this
  #  ritual, which leaves Qt's '~QTreeWidgetItemIterator()' out where the
  #  tree is gone; see 'cute_tree_iterators.cpp'. By hand on 2026-12-23 (the
  #  ledger's P227).
  __delete_ritual__ = 'ritual_cute_iterator_remove'

  #  Fallback Variables

  #  Private Variables
  #  The mark of the moment the item it stands at was there; see '_needItem'.
  #  By hand on 2026-12-23 (the ledger's P227).
  __item_mark__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTreeWidgetItemIterator:
    """
    Gives a new QTreeWidgetItemIterator made by Qt's copy constructor: a C++
    QTreeWidgetItemIterator of its own, which Python owns, holding what this
    one holds.
    """
    return QTreeWidgetItemIterator(self)

  def __deepcopy__(self, memo: dict) -> QTreeWidgetItemIterator:
    """As '__copy__': C++ copies a QTreeWidgetItemIterator whole."""
    return QTreeWidgetItemIterator(self)

  def __iter__(self) -> QTreeWidgetItemIterator:
    """
    Gives the iterator itself, as every iterator of Python does, so that
    'for item in QTreeWidgetItemIterator(tree): ...' goes through the items
    from where it stands; see '__next__'. Written by hand.
    """
    return self

  def __next__(self) -> QTreeWidgetItem:
    """
    Gives the item the iterator stands at, as Qt's 'QTreeWidgetItem
    *QTreeWidgetItemIterator::operator*() const' reads it, and steps it on
    to the next item its flags let through by Qt's 'QTreeWidgetItemIterator
    &QTreeWidgetItemIterator::operator++()', as C++ reads '*it' and then
    writes '++it'. Where 'operator*()' gives no item, the iterator stands
    past the last, and it raises 'StopIteration' and does not step, as
    Qt's operator does not either. Written by hand, on the rituals
    RitualGenerator writes of Qt's operators. Qt's 'operator++(int)' is the
    same step, giving a copy of the iterator from before it, which Python
    has no use for: what 'next(it)' gives is the item of that place.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemiterator.html#operator-2b-2b

    Returns
    -------

    QTreeWidgetItem
      The cute object standing for the item, which the tree owns, as the
      functions of QTreeWidget give an item.

    Raises
    ------

    StopIteration
      The iterator stands past the last item.
    """
    address = self._needItem()
    if address is None:
      raise StopIteration
    from . import QTreeWidgetItem
    item = QTreeWidgetItem._cuteAt(address)
    #  QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator++(), which
    #  gives the address of this very iterator back.
    self.uglySide.call('ritual_ZN23QTreeWidgetItemIteratorppEv')
    self._noteItem()
    return item

  @staticmethod
  def _watched(address: int, tree: QTreeWidget) -> int:
    """Gives the address of a C++ iterator just made, which knows from here
    on whether its tree is cleared or gone. Written by hand on 2026-12-23
    (the ledger's P227)."""
    Rituals.callFrom('QtWidgets', 'ritual_cute_iterator_watch', address,
                     CuteMixin._lentAddressOf(tree))
    return address

  def _noteItem(self) -> Optional[int]:
    """Notes that the item the iterator stands at is there now, and has it
    tell of its end; gives its address, None past the last. Written by hand
    on 2026-12-23 (the ledger's P227)."""
    #  QTreeWidgetItem *QTreeWidgetItemIterator::operator*() const
    address = self.uglySide.call('ritual_ZNK23QTreeWidgetItemIteratordeEv')
    if address is not None:
      Ugly.startTelling('QtWidgets')
      Rituals.callFrom(
          'QtWidgets', 'ritual_cute_have_tell_QTreeWidgetItem', address)
    self.__item_mark__ = EndMark()
    return address

  def _needItem(self) -> Optional[int]:
    """
    Gives the address of the item the iterator stands at, None past the last.
    Written by hand on 2026-12-23 (the ledger's P227).

    Raises
    ------

    RuntimeError
      The item is gone, as after 'QTreeWidget.clear', which tells no
      iterator: Qt would read it with the next step.
    """
    if self.__item_mark__ is None:
      return self._noteItem()
    #  QTreeWidgetItem *QTreeWidgetItemIterator::operator*() const
    address = self.uglySide.call('ritual_ZNK23QTreeWidgetItemIteratordeEv')
    isGone = self.__item_mark__.isGone(address)
    if address is None:
      isGone = self.uglySide.call('ritual_cute_iterator_was_reset')
    if isGone:
      infoSpec = """The item this QTreeWidgetItemIterator stands at has been
      removed with the tree it was in, or the tree was cleared: make a new
      iterator."""
      raise RuntimeError(' '.join(infoSpec.split()))
    return address

  def __reversed__(self) -> Iterator[QTreeWidgetItem]:
    """
    Gives the items from the one the iterator stands at back to the first
    its flags let through, as C++ reads '*it' and then writes '--it' until
    '*it' is no item. A copy of the iterator, made here by Qt's copy
    constructor of where it stands now, takes the steps, by Qt's
    'QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator--()', one
    for each item asked for; the iterator itself stays where it stands.
    Nothing for an iterator standing past the last item: Qt's operator
    does not step back from there. Qt's 'operator--(int)' is the same step,
    giving a copy of the iterator from before it, which Python has no use
    for. Written by hand, on the rituals RitualGenerator writes of Qt's
    operators.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemiterator.html#operator--

    Returns
    -------

    Iterator[QTreeWidgetItem]
      Each item, the cute object standing for it, which the tree owns.
    """
    walker = QTreeWidgetItemIterator(self)
    #  The copy is made now, of where this iterator stands at the call, and
    #  not where it stands at the first step back.
    walker._needItem()
    from . import QTreeWidgetItem

    def walkBack() -> Iterator[QTreeWidgetItem]:
      """Reads the item the copy stands at and steps it back."""
      while True:
        address = walker._needItem()
        if address is None:
          return
        yield QTreeWidgetItem._cuteAt(address)
        walker._needItem()
        #  QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator--()
        walker.uglySide.call('ritual_ZN23QTreeWidgetItemIteratormmEv')
        walker._noteItem()

    return walkBack()

  @overload(int)
  def __iadd__(self, n: int) -> QTreeWidgetItemIterator:
    """
    Calls Qt's 'QTreeWidgetItemIterator
    &QTreeWidgetItemIterator::operator+=(int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemiterator.html#operator+=

    Parameters
    ----------

    n : int
      Passed on as it is.
    """
    #  QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator+=(int n)
    self._needItem()
    self.uglySide.call('ritual_ZN23QTreeWidgetItemIteratorpLEi', n)
    self._noteItem()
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
  def __isub__(self, n: int) -> QTreeWidgetItemIterator:
    """
    Calls Qt's 'QTreeWidgetItemIterator
    &QTreeWidgetItemIterator::operator-=(int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemiterator.html#operator-=

    Parameters
    ----------

    n : int
      Passed on as it is.
    """
    #  QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator-=(int n)
    self._needItem()
    self.uglySide.call('ritual_ZN23QTreeWidgetItemIteratormIEi', n)
    self._noteItem()
    return self

  @overload.fallback
  def __isub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, it: QTreeWidgetItemIterator) -> None:
    """
    Notes what was given, for Qt's
    'QTreeWidgetItemIterator::QTreeWidgetItemIterator(const
    QTreeWidgetItemIterator &it)', which is called at the first use.

    The copy stands on the tree 'it' stands on, as Qt's copy reads its
    model as long as it lives, its removal included; see
    'CuteMixin._standOn'. Written by hand on 2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemiterator.html

    Parameters
    ----------

    it : QTreeWidgetItemIterator
      Passed on as a value: Qt reads the C++ QTreeWidgetItemIterator, which
      stays Python's own.
    """
    #  Where 'it' stands is there, or is said to be gone; see '_needItem'.
    it._needItem()
    self.__item_mark__ = it.__item_mark__
    #  QTreeWidgetItemIterator::QTreeWidgetItemIterator(const
    #      QTreeWidgetItemIterator &it)
    #  Its ritual watches the tree as well; see 'cute_tree_iterators.cpp'.
    self._noteCreation(QTreeWidgetItemIterator, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_cute_iterator_copy', self._valueOf(it),
    ))
    self._standOn(*(it.__stands_on__ or ()))

  @overload(QTreeWidget)
  @overload(NoneType)
  @overload(QTreeWidget, IteratorFlags)
  @overload(NoneType, IteratorFlags)
  def __init__(
      self,
      widget: Optional[QTreeWidget],
      flags: IteratorFlags = IteratorFlags.All,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QTreeWidgetItemIterator::QTreeWidgetItemIterator(QTreeWidget *widget,
    IteratorFlags flags)', which is called at the first use.

    The iterator stands on 'widget': Qt's iterator reads the model of the
    tree as long as it lives, its removal included (Qt's destructor takes
    the iterator off the model's list), so the tree is held, and where
    Python owns it, removed only after the iterator; see
    'CuteMixin._standOn'. A tree Qt owns, Qt removes when it sees fit.
    Written by hand on 2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemiterator.html

    Parameters
    ----------

    widget : Optional[QTreeWidget]
      Passed on as the address of its C++ object. None is refused: Qt reads
      the model of the tree as the iterator is made. Qt goes on reading it,
      so the object made holds it for as long as it lives itself; the program
      may let go of it.

    flags : IteratorFlags
      Passed on as its number. May be left out, as in Qt: it is then
      IteratorFlags.All.

    Raises
    ------

    ValueError
      'widget' is None: Qt would read the model of no tree, and end the
      program. Raised at once, before anything reaches C++.
    """
    if widget is None:
      infoSpec = """A QTreeWidgetItemIterator goes over the items of a
      QTreeWidget, and None is no tree: Qt would read the model of no
      object, and end the program."""
      raise ValueError(' '.join(infoSpec.split()))
    #  QTreeWidgetItemIterator::QTreeWidgetItemIterator(QTreeWidget *widget,
    #      IteratorFlags flags)
    self._noteCreation(QTreeWidgetItemIterator, lambda: self._watched(
        Rituals.callFrom(
            'QtWidgets',
            'ritual_ZN23QTreeWidgetItemIteratorC1EP11QTreeWidget6QFlagsINS_1'
            '2IteratorFlagEE',
            self._madeOnAddress(widget), flags.value,
        ), widget))
    self._standOn(widget)

  @overload(QTreeWidgetItem)
  @overload(QTreeWidgetItem, IteratorFlags)
  def __init__(
      self,
      item: Optional[QTreeWidgetItem],
      flags: IteratorFlags = IteratorFlags.All,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QTreeWidgetItemIterator::QTreeWidgetItemIterator(QTreeWidgetItem *item,
    IteratorFlags flags)', which is called at the first use.

    The iterator stands on the tree of 'item', 'item.treeWidget()', as on
    the tree it is made of in the form taking a QTreeWidget: Qt's iterator
    reads the model of that tree as long as it lives, its removal
    included; see 'CuteMixin._standOn'. Written by hand on 2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemiterator.html

    Parameters
    ----------

    item : Optional[QTreeWidgetItem]
      Passed on as the address of its C++ object. It has to be in a tree:
      Qt reads the model of its tree as the iterator is made.

    flags : IteratorFlags
      Passed on as its number. May be left out, as in Qt: it is then
      IteratorFlags.All.

    Raises
    ------

    ValueError
      'item' is in no tree, its 'treeWidget()' is None: Qt would read the
      model of no tree, and end the program. Raised at once, before
      anything reaches C++.
    """
    tree = QTreeWidgetItem.treeWidget(item)
    if tree is None:
      infoSpec = """The QTreeWidgetItem is in no QTreeWidget, and a
      QTreeWidgetItemIterator goes over the items of one: Qt would read
      the model of no tree, and end the program. Add the item to a tree
      first."""
      raise ValueError(' '.join(infoSpec.split()))
    #  QTreeWidgetItemIterator::QTreeWidgetItemIterator(QTreeWidgetItem
    #      *item, IteratorFlags flags)
    self._noteCreation(QTreeWidgetItemIterator, lambda: self._watched(
        Rituals.callFrom(
            'QtWidgets',
            'ritual_ZN23QTreeWidgetItemIteratorC1EP15QTreeWidgetItem6QFlagsI'
            'NS_12IteratorFlagEE',
            self._addressOf(item), flags.value,
        ), tree))
    self._standOn(tree)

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
