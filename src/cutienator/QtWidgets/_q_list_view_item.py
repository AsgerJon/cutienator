"""
QListViewItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qlistview_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QListViewItem to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QPoint, QRect, QSize
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']


class QListViewItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QListViewItem: a plain Python object standing in
  front of one C++ QListViewItem.

  C++ hands a QListViewItem around as a copy, so every C++ QListViewItem
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QListViewItem that has a ritual and that Python can
  call so far, 9 names in all: '__eq__', '__ne__', 'isValid', 'invalidate',
  'resize', 'move', 'width', 'height', 'rect'. It can be made from Python, in
  3 ways; see '__init__'. The data members of Qt's QListViewItem that Python
  can read are attributes, 6 in all: 'x', 'y', 'w', 'h', 'indexHint',
  'visited'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QListViewItem::~QListViewItem()': the destructor: Python removes
    its C++ QListViewItem by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QListViewItem is created at the first use, not by
    'QListViewItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QListViewItem back gives a copy the ritual made for
    Python, in a new cute QListViewItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QListViewItem'

  #  Qt's '~QListViewItem()'. Naming it makes this a value class: Python owns
  #  every C++ QListViewItem behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QListViewItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QListViewItem, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  x = Field()
  y = Field()
  w = Field()
  h = Field()
  indexHint = Field()
  visited = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> int:
    """
    Reads Qt's data member 'int QListViewItem::x'.
    """
    #  reads the data member int QListViewItem::x
    return self.uglySide.call('ritual_get_13QListViewItem1x')

  @y.GET
  def _getY(self) -> int:
    """
    Reads Qt's data member 'int QListViewItem::y'.
    """
    #  reads the data member int QListViewItem::y
    return self.uglySide.call('ritual_get_13QListViewItem1y')

  @w.GET
  def _getW(self) -> int:
    """
    Reads Qt's data member 'short QListViewItem::w'.
    """
    #  reads the data member short QListViewItem::w
    return self.uglySide.call('ritual_get_13QListViewItem1w')

  @h.GET
  def _getH(self) -> int:
    """
    Reads Qt's data member 'short QListViewItem::h'.
    """
    #  reads the data member short QListViewItem::h
    return self.uglySide.call('ritual_get_13QListViewItem1h')

  @indexHint.GET
  def _getIndexHint(self) -> int:
    """
    Reads Qt's data member 'int QListViewItem::indexHint'.
    """
    #  reads the data member int QListViewItem::indexHint
    return self.uglySide.call('ritual_get_13QListViewItem9indexHint')

  @visited.GET
  def _getVisited(self) -> int:
    """
    Reads Qt's data member 'uint QListViewItem::visited'.
    """
    #  reads the data member uint QListViewItem::visited
    return self.uglySide.call('ritual_get_13QListViewItem7visited')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QListViewItem::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewitem.html#isValid
    """
    #  bool QListViewItem::isValid() const
    return self.uglySide.call('ritual_ZNK13QListViewItem7isValidEv')

  def width(self) -> int:
    """
    Calls Qt's 'int QListViewItem::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewitem.html#width
    """
    #  int QListViewItem::width() const
    return self.uglySide.call('ritual_ZNK13QListViewItem5widthEv')

  def height(self) -> int:
    """
    Calls Qt's 'int QListViewItem::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewitem.html#height
    """
    #  int QListViewItem::height() const
    return self.uglySide.call('ritual_ZNK13QListViewItem6heightEv')

  def rect(self) -> QRect:
    """
    Calls Qt's 'QRect QListViewItem::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewitem.html#rect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QListViewItem::rect() const
    address = self.uglySide.call('ritual_ZNK13QListViewItem4rectEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: int) -> None:
    """
    Writes Qt's data member 'int QListViewItem::x'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('x', value, int)
    #  writes the data member int QListViewItem::x
    self.uglySide.call('ritual_set_13QListViewItem1x', value)

  @y.SET
  def _setY(self, value: int) -> None:
    """
    Writes Qt's data member 'int QListViewItem::y'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('y', value, int)
    #  writes the data member int QListViewItem::y
    self.uglySide.call('ritual_set_13QListViewItem1y', value)

  @w.SET
  def _setW(self, value: int) -> None:
    """
    Writes Qt's data member 'short QListViewItem::w'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('w', value, int)
    #  writes the data member short QListViewItem::w
    self.uglySide.call('ritual_set_13QListViewItem1w', value)

  @h.SET
  def _setH(self, value: int) -> None:
    """
    Writes Qt's data member 'short QListViewItem::h'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('h', value, int)
    #  writes the data member short QListViewItem::h
    self.uglySide.call('ritual_set_13QListViewItem1h', value)

  @indexHint.SET
  def _setIndexHint(self, value: int) -> None:
    """
    Writes Qt's data member 'int QListViewItem::indexHint'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indexHint', value, int)
    #  writes the data member int QListViewItem::indexHint
    self.uglySide.call('ritual_set_13QListViewItem9indexHint', value)

  @visited.SET
  def _setVisited(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QListViewItem::visited'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('visited', value, int)
    #  writes the data member uint QListViewItem::visited
    self.uglySide.call('ritual_set_13QListViewItem7visited', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QListViewItem:
    """
    Gives a new QListViewItem made by Qt's copy constructor: a C++
    QListViewItem of its own, which Python owns, holding what this one holds.
    """
    return QListViewItem(self)

  def __deepcopy__(self, memo: dict) -> QListViewItem:
    """As '__copy__': C++ copies a QListViewItem whole."""
    return QListViewItem(self)

  @overload(THIS)
  def __eq__(self, other: QListViewItem) -> bool:
    """
    Calls Qt's 'bool QListViewItem::operator==(const QListViewItem &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewitem.html#operator==

    Parameters
    ----------

    other : QListViewItem
      Passed on as a value: Qt reads the C++ QListViewItem, which stays
      Python's own.
    """
    #  bool QListViewItem::operator==(const QListViewItem &other) const
    return self.uglySide.call(
        'ritual_ZNK13QListViewItemeqERKS_', self._valueOf(other),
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
  def __ne__(self, other: QListViewItem) -> bool:
    """
    Calls Qt's 'bool QListViewItem::operator!=(const QListViewItem &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewitem.html#operator!=

    Parameters
    ----------

    other : QListViewItem
      Passed on as a value: Qt reads the C++ QListViewItem, which stays
      Python's own.
    """
    #  bool QListViewItem::operator!=(const QListViewItem &other) const
    return self.uglySide.call(
        'ritual_ZNK13QListViewItemneERKS_', self._valueOf(other),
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
    Notes what was given, for Qt's 'QListViewItem::QListViewItem()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewitem.html#QListViewItem
    """
    #  QListViewItem::QListViewItem()
    self._noteCreation(QListViewItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QListViewItemC1Ev',
    ))

  @overload(QRect, int)
  def __init__(self, r: QRect, i: int) -> None:
    """
    Notes what was given, for Qt's 'QListViewItem::QListViewItem(QRect r, int
    i)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewitem.html#QListViewItem

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    i : int
      Passed on as it is.
    """
    #  QListViewItem::QListViewItem(QRect r, int i)
    self._noteCreation(QListViewItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QListViewItemC1E5QRecti',
        self._valueOf(r), i,
    ))

  @overload(THIS)
  def __init__(self, other: QListViewItem) -> None:
    """
    Notes what was given, for Qt's 'QListViewItem::QListViewItem(const
    QListViewItem &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewitem.html#QListViewItem

    Parameters
    ----------

    other : QListViewItem
      Passed on as a value: Qt reads the C++ QListViewItem, which stays
      Python's own.
    """
    #  QListViewItem::QListViewItem(const QListViewItem &other)
    self._noteCreation(QListViewItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QListViewItemC1ERKS_', self._valueOf(other),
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

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QListViewItem::invalidate()'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewitem.html#invalidate
    """
    #  void QListViewItem::invalidate()
    self.uglySide.call('ritual_ZN13QListViewItem10invalidateEv')

  @overload(QSize)
  def resize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QListViewItem::resize(QSize size)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewitem.html#resize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QListViewItem::resize(QSize size)
    self.uglySide.call(
        'ritual_ZN13QListViewItem6resizeE5QSize', self._valueOf(size),
    )

  @overload(QPoint)
  def move(self, position: QPoint) -> None:
    """
    Calls Qt's 'void QListViewItem::move(QPoint position)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistviewitem.html#move

    Parameters
    ----------

    position : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QListViewItem::move(QPoint position)
    self.uglySide.call(
        'ritual_ZN13QListViewItem4moveE6QPoint', self._valueOf(position),
    )


#  Qt's 'QList<QListViewItem>': the list of QListViewItem, which
#  'QList[QListViewItem]' gives. It is made here, so that there is one as
#  soon as there can be a QListViewItem.
QList.createSpecialization(
    QListViewItem, 'value',
    make='ritual_list_make_QListViewItem',
    add='ritual_list_add_QListViewItem',
    size='ritual_list_size_QListViewItem',
    at='ritual_list_at_QListViewItem',
    drop='ritual_list_drop_QListViewItem',
)
