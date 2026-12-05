"""
QTreeWidgetItemIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qtreewidgetitemiterator.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QTreeWidget, QTreeWidgetItem, QTreeWidgetItemIteratorPrivate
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
  Python can call so far, 4 names in all: '__iadd__', '__isub__',
  'matchesFlags', 'd_func'. It can be made from Python, in 3 ways; see
  '__init__'. The data members of Qt's QTreeWidgetItemIterator that Python
  can read are attributes, 2 in all: 'current', 'flags'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTreeWidgetItemIterator::~QTreeWidgetItemIterator()': the
    destructor: Python removes its C++ QTreeWidgetItemIterator by it, and has
    no other use for it.
  - Qt's 'QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator=(const
    QTreeWidgetItemIterator &it)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator++()': an
    operator Python has no name for.
  - Qt's 'const QTreeWidgetItemIterator
    QTreeWidgetItemIterator::operator++(int a0)': an operator Python has no
    name for.
  - Qt's 'QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator--()': an
    operator Python has no name for.
  - Qt's 'const QTreeWidgetItemIterator
    QTreeWidgetItemIterator::operator--(int a0)': an operator Python has no
    name for.
  - Qt's 'QTreeWidgetItem *QTreeWidgetItemIterator::operator*() const': an
    operator Python has no name for.
  - Qt's 'const QTreeWidgetItemIteratorPrivate
    *QTreeWidgetItemIterator::d_func() const': takes in Python what
    'QTreeWidgetItemIteratorPrivate *QTreeWidgetItemIterator::d_func()'
    takes.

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

  #  Qt's '~QTreeWidgetItemIterator()'. Naming it makes this a value class:
  #  Python owns every C++ QTreeWidgetItemIterator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QTreeWidgetItemIteratorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTreeWidgetItemIterator, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  current = Field()
  flags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @current.GET
  def _getCurrent(self) -> Optional[QTreeWidgetItem]:
    """
    Reads Qt's data member 'QTreeWidgetItem *
    QTreeWidgetItemIterator::current'.
    """
    #  reads the data member QTreeWidgetItem *
    #      QTreeWidgetItemIterator::current
    address = self.uglySide.call(
        'ritual_get_23QTreeWidgetItemIterator7current',
    )
    from . import QTreeWidgetItem
    return QTreeWidgetItem._cuteAt(address)

  @flags.GET
  def _getFlags(self) -> IteratorFlags:
    """
    Reads Qt's data member 'QTreeWidgetItemIterator::IteratorFlags
    QTreeWidgetItemIterator::flags'.
    """
    #  reads the data member IteratorFlags QTreeWidgetItemIterator::flags
    return QTreeWidgetItemIterator.IteratorFlags(self.uglySide.call(
        'ritual_get_23QTreeWidgetItemIterator5flags',
    ))

  @overload(QTreeWidgetItem)
  @overload(NoneType)
  def matchesFlags(self, item: Optional[QTreeWidgetItem]) -> bool:
    """
    Calls Qt's 'bool QTreeWidgetItemIterator::matchesFlags(const
    QTreeWidgetItem *item) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemiterator.html#matchesFlags

    Parameters
    ----------

    item : Optional[QTreeWidgetItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QTreeWidgetItemIterator::matchesFlags(const QTreeWidgetItem
    #      *item) const
    return self.uglySide.call(
        'ritual_ZNK23QTreeWidgetItemIterator12matchesFlagsEPK15QTreeWidgetI'
        'tem',
        self._addressOf(item),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @current.SET
  def _setCurrent(self, value: QTreeWidgetItem) -> None:
    """
    Writes Qt's data member 'QTreeWidgetItem *
    QTreeWidgetItemIterator::current'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QTreeWidgetItem
    if not isinstance(value, (QTreeWidgetItem, NoneType)):
      raise TypeException('current', value, QTreeWidgetItem, NoneType)
    #  writes the data member QTreeWidgetItem *
    #      QTreeWidgetItemIterator::current
    self.uglySide.call(
        'ritual_set_23QTreeWidgetItemIterator7current',
        self._addressOf(value),
    )

  @flags.SET
  def _setFlags(self, value: IteratorFlags) -> None:
    """
    Writes Qt's data member 'QTreeWidgetItemIterator::IteratorFlags
    QTreeWidgetItemIterator::flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTreeWidgetItemIterator.IteratorFlags):
      raise TypeException(
          'flags', value, QTreeWidgetItemIterator.IteratorFlags)
    #  writes the data member IteratorFlags QTreeWidgetItemIterator::flags
    self.uglySide.call(
        'ritual_set_23QTreeWidgetItemIterator5flags', value.value,
    )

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
    self.uglySide.call('ritual_ZN23QTreeWidgetItemIteratorpLEi', n)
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
    self.uglySide.call('ritual_ZN23QTreeWidgetItemIteratormIEi', n)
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

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemiterator.html

    Parameters
    ----------

    it : QTreeWidgetItemIterator
      Passed on as a value: Qt reads the C++ QTreeWidgetItemIterator, which
      stays Python's own.
    """
    #  QTreeWidgetItemIterator::QTreeWidgetItemIterator(const
    #      QTreeWidgetItemIterator &it)
    self._noteCreation(QTreeWidgetItemIterator, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN23QTreeWidgetItemIteratorC1ERKS_',
        self._valueOf(it),
    ))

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

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemiterator.html

    Parameters
    ----------

    widget : Optional[QTreeWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : IteratorFlags
      Passed on as its number. May be left out, as in Qt: it is then
      IteratorFlags.All.
    """
    #  QTreeWidgetItemIterator::QTreeWidgetItemIterator(QTreeWidget *widget,
    #      IteratorFlags flags)
    self._noteCreation(QTreeWidgetItemIterator, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN23QTreeWidgetItemIteratorC1EP11QTreeWidget6QFlagsINS_12It'
        'eratorFlagEE',
        self._addressOf(widget), flags.value,
    ))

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

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemiterator.html

    Parameters
    ----------

    item : Optional[QTreeWidgetItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : IteratorFlags
      Passed on as its number. May be left out, as in Qt: it is then
      IteratorFlags.All.
    """
    #  QTreeWidgetItemIterator::QTreeWidgetItemIterator(QTreeWidgetItem
    #      *item, IteratorFlags flags)
    self._noteCreation(QTreeWidgetItemIterator, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN23QTreeWidgetItemIteratorC1EP15QTreeWidgetItem6QFlagsINS_'
        '12IteratorFlagEE',
        self._addressOf(item), flags.value,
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

  def d_func(self) -> Optional[QTreeWidgetItemIteratorPrivate]:
    """
    Calls Qt's 'QTreeWidgetItemIteratorPrivate
    *QTreeWidgetItemIterator::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreewidgetitemiterator.html#d_func

    Returns
    -------

    Optional[QTreeWidgetItemIteratorPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTreeWidgetItemIteratorPrivate *QTreeWidgetItemIterator::d_func()
    address = self.uglySide.call(
        'ritual_ZN23QTreeWidgetItemIterator6d_funcEv',
    )
    from . import QTreeWidgetItemIteratorPrivate
    return QTreeWidgetItemIteratorPrivate._cuteAt(address)


#  Qt's 'QList<QTreeWidgetItemIterator *>': the list of
#  QTreeWidgetItemIterator, which 'QList[QTreeWidgetItemIterator]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QTreeWidgetItemIterator.
QList.createSpecialization(
    QTreeWidgetItemIterator, 'address',
    make='ritual_list_make_QTreeWidgetItemIterator_ptr',
    add='ritual_list_add_QTreeWidgetItemIterator_ptr',
    size='ritual_list_size_QTreeWidgetItemIterator_ptr',
    at='ritual_list_at_QTreeWidgetItemIterator_ptr',
    drop='ritual_list_drop_QTreeWidgetItemIterator_ptr',
)
