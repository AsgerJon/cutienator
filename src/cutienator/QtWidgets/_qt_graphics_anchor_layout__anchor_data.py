"""
QtGraphicsAnchorLayout::AnchorData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsanchorlayout_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QtGraphicsAnchorLayout::AnchorData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..QtCore import QList, QSet
from . import QSimplexVariable

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AnchorData(QSimplexVariable):
  """
  The cute side of Qt's QtGraphicsAnchorLayout::AnchorData: a plain Python
  object standing in front of one C++ QtGraphicsAnchorLayout::AnchorData.

  It is built on the cute 'QSimplexVariable', as Qt's
  QtGraphicsAnchorLayout::AnchorData is built on Qt's QSimplexVariable, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QtGraphicsAnchorLayout::AnchorData that has a ritual
  and that Python can call so far, 2 names in all: 'updateChildrenSizes',
  'toString'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's
  QtGraphicsAnchorLayout::AnchorData that Python can read are attributes, 18
  in all: 'name', 'from_', 'to', 'minSize', 'prefSize', 'maxSize',
  'minPrefSize', 'maxPrefSize', 'sizeAtMinimum', 'sizeAtPreferred',
  'sizeAtMaximum', 'item', 'graphicsAnchor', 'type', 'isLayoutAnchor',
  'isCenterAnchor', 'isVertical', 'dependency'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtGraphicsAnchorLayout::AnchorData::~AnchorData()': the destructor:
    Python never removes a C++ QtGraphicsAnchorLayout::AnchorData.

  What has no ritual
  ------------------

  7 of the 10 functions Qt declares: 4 forbidden; 2 cannot be called and
  cannot be called through the meta-object and cannot be copied; 1 leans on
  'QtGraphicsAnchorLayout.

  What to expect
  --------------

  - The C++ QtGraphicsAnchorLayout::AnchorData is created at the first use,
    not by 'QtGraphicsAnchorLayout::AnchorData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtGraphicsAnchorLayout::AnchorData.
  - Each name of Qt's QtGraphicsAnchorLayout::AnchorData that has no cute
    function yet, '__init__', 'dump', 'refreshSizeHints', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QtGraphicsAnchorLayout::AnchorData, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class Dependency(CuteNum):
    """
    The enum 'QtGraphicsAnchorLayout::AnchorData::Dependency' of Qt, with the
    3 names Qt gives in it.
    """

    Independent = Kee[int](0)
    Master = Kee[int](1)
    Slave = Kee[int](2)

  class Type(CuteNum):
    """
    The enum 'QtGraphicsAnchorLayout::AnchorData::Type' of Qt, with the 3
    names Qt gives in it.
    """

    Normal = Kee[int](0)
    Sequential = Kee[int](1)
    Parallel = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtGraphicsAnchorLayout::AnchorData'

  #  A C++ QtGraphicsAnchorLayout::AnchorData Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtGraphicsAnchorLayout_AnchorData'

  #  The functions Qt calls itself that QtGraphicsAnchorLayout::AnchorData is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'updateChildrenSizes': (
          ('_ZN22QtGraphicsAnchorLayout10AnchorData19updateChildrenSizesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtGraphicsAnchorLayout::AnchorData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  from_ = Field()
  to = Field()
  minSize = Field()
  prefSize = Field()
  maxSize = Field()
  minPrefSize = Field()
  maxPrefSize = Field()
  sizeAtMinimum = Field()
  sizeAtPreferred = Field()
  sizeAtMaximum = Field()
  item = Field()
  graphicsAnchor = Field()
  type = Field()
  isLayoutAnchor = Field()
  isCenterAnchor = Field()
  isVertical = Field()
  dependency = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString
    QtGraphicsAnchorLayout::AnchorData::name'.
    """
    #  reads the data member QString QtGraphicsAnchorLayout::AnchorData::name
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData4name',
    )

  @from_.GET
  def _getFrom_(self) -> Optional[QtGraphicsAnchorLayout.AnchorVertex]:
    """
    Reads Qt's data member 'QtGraphicsAnchorLayout::AnchorVertex *
    QtGraphicsAnchorLayout::AnchorData::from'.
    """
    #  reads the data member AnchorVertex *
    #      QtGraphicsAnchorLayout::AnchorData::from
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData4from',
    )
    return QtGraphicsAnchorLayout.AnchorVertex._cuteAt(address)

  @to.GET
  def _getTo(self) -> Optional[QtGraphicsAnchorLayout.AnchorVertex]:
    """
    Reads Qt's data member 'QtGraphicsAnchorLayout::AnchorVertex *
    QtGraphicsAnchorLayout::AnchorData::to'.
    """
    #  reads the data member AnchorVertex *
    #      QtGraphicsAnchorLayout::AnchorData::to
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData2to',
    )
    return QtGraphicsAnchorLayout.AnchorVertex._cuteAt(address)

  @minSize.GET
  def _getMinSize(self) -> float:
    """
    Reads Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::minSize'.
    """
    #  reads the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::minSize
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData7minSize',
    )

  @prefSize.GET
  def _getPrefSize(self) -> float:
    """
    Reads Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::prefSize'.
    """
    #  reads the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::prefSize
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData8prefSize',
    )

  @maxSize.GET
  def _getMaxSize(self) -> float:
    """
    Reads Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::maxSize'.
    """
    #  reads the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::maxSize
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData7maxSize',
    )

  @minPrefSize.GET
  def _getMinPrefSize(self) -> float:
    """
    Reads Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::minPrefSize'.
    """
    #  reads the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::minPrefSize
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData11minPrefSize',
    )

  @maxPrefSize.GET
  def _getMaxPrefSize(self) -> float:
    """
    Reads Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::maxPrefSize'.
    """
    #  reads the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::maxPrefSize
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData11maxPrefSize',
    )

  @sizeAtMinimum.GET
  def _getSizeAtMinimum(self) -> float:
    """
    Reads Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::sizeAtMinimum'.
    """
    #  reads the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::sizeAtMinimum
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData13sizeAtMinimum',
    )

  @sizeAtPreferred.GET
  def _getSizeAtPreferred(self) -> float:
    """
    Reads Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::sizeAtPreferred'.
    """
    #  reads the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::sizeAtPreferred
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData15sizeAtPreferred',
    )

  @sizeAtMaximum.GET
  def _getSizeAtMaximum(self) -> float:
    """
    Reads Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::sizeAtMaximum'.
    """
    #  reads the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::sizeAtMaximum
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData13sizeAtMaximum',
    )

  @item.GET
  def _getItem(self) -> Optional[QGraphicsLayoutItem]:
    """
    Reads Qt's data member 'QGraphicsLayoutItem *
    QtGraphicsAnchorLayout::AnchorData::item'.
    """
    #  reads the data member QGraphicsLayoutItem *
    #      QtGraphicsAnchorLayout::AnchorData::item
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData4item',
    )
    from . import QGraphicsLayoutItem
    return QGraphicsLayoutItem._cuteAt(address)

  @graphicsAnchor.GET
  def _getGraphicsAnchor(self) -> Optional[QGraphicsAnchor]:
    """
    Reads Qt's data member 'QGraphicsAnchor *
    QtGraphicsAnchorLayout::AnchorData::graphicsAnchor'.
    """
    #  reads the data member QGraphicsAnchor *
    #      QtGraphicsAnchorLayout::AnchorData::graphicsAnchor
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData14graphicsAnchor',
    )
    from . import QGraphicsAnchor
    return QGraphicsAnchor._cuteAt(address)

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'uint QtGraphicsAnchorLayout::AnchorData::type'.
    """
    #  reads the data member uint QtGraphicsAnchorLayout::AnchorData::type
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData4type',
    )

  @isLayoutAnchor.GET
  def _getIsLayoutAnchor(self) -> int:
    """
    Reads Qt's data member 'uint
    QtGraphicsAnchorLayout::AnchorData::isLayoutAnchor'.
    """
    #  reads the data member uint
    #      QtGraphicsAnchorLayout::AnchorData::isLayoutAnchor
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData14isLayoutAnchor',
    )

  @isCenterAnchor.GET
  def _getIsCenterAnchor(self) -> int:
    """
    Reads Qt's data member 'uint
    QtGraphicsAnchorLayout::AnchorData::isCenterAnchor'.
    """
    #  reads the data member uint
    #      QtGraphicsAnchorLayout::AnchorData::isCenterAnchor
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData14isCenterAnchor',
    )

  @isVertical.GET
  def _getIsVertical(self) -> int:
    """
    Reads Qt's data member 'uint
    QtGraphicsAnchorLayout::AnchorData::isVertical'.
    """
    #  reads the data member uint
    #      QtGraphicsAnchorLayout::AnchorData::isVertical
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData10isVertical',
    )

  @dependency.GET
  def _getDependency(self) -> int:
    """
    Reads Qt's data member 'uint
    QtGraphicsAnchorLayout::AnchorData::dependency'.
    """
    #  reads the data member uint
    #      QtGraphicsAnchorLayout::AnchorData::dependency
    return self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout10AnchorData10dependency',
    )

  def toString(self) -> str:
    """
    Calls Qt's 'QString QtGraphicsAnchorLayout::AnchorData::toString()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphicsanchorlayout-anchordata.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QtGraphicsAnchorLayout::AnchorData::toString() const
    return self.uglySide.call(
        'ritual_ZNK22QtGraphicsAnchorLayout10AnchorData8toStringEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QtGraphicsAnchorLayout::AnchorData::name'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString
    #      QtGraphicsAnchorLayout::AnchorData::name
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData4name', value,
    )

  @from_.SET
  def _setFrom_(self, value: QtGraphicsAnchorLayout.AnchorVertex) -> None:
    """
    Writes Qt's data member 'QtGraphicsAnchorLayout::AnchorVertex *
    QtGraphicsAnchorLayout::AnchorData::from'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtGraphicsAnchorLayout.AnchorVertex, NoneType)):
      raise TypeException(
          'from_', value, QtGraphicsAnchorLayout.AnchorVertex, NoneType)
    #  writes the data member AnchorVertex *
    #      QtGraphicsAnchorLayout::AnchorData::from
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData4from',
        self._addressOf(value),
    )

  @to.SET
  def _setTo(self, value: QtGraphicsAnchorLayout.AnchorVertex) -> None:
    """
    Writes Qt's data member 'QtGraphicsAnchorLayout::AnchorVertex *
    QtGraphicsAnchorLayout::AnchorData::to'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtGraphicsAnchorLayout.AnchorVertex, NoneType)):
      raise TypeException(
          'to', value, QtGraphicsAnchorLayout.AnchorVertex, NoneType)
    #  writes the data member AnchorVertex *
    #      QtGraphicsAnchorLayout::AnchorData::to
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData2to',
        self._addressOf(value),
    )

  @minSize.SET
  def _setMinSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::minSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('minSize', value, int, float)
    #  writes the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::minSize
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData7minSize', value,
    )

  @prefSize.SET
  def _setPrefSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::prefSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('prefSize', value, int, float)
    #  writes the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::prefSize
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData8prefSize', value,
    )

  @maxSize.SET
  def _setMaxSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::maxSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maxSize', value, int, float)
    #  writes the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::maxSize
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData7maxSize', value,
    )

  @minPrefSize.SET
  def _setMinPrefSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::minPrefSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('minPrefSize', value, int, float)
    #  writes the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::minPrefSize
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData11minPrefSize',
        value,
    )

  @maxPrefSize.SET
  def _setMaxPrefSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::maxPrefSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maxPrefSize', value, int, float)
    #  writes the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::maxPrefSize
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData11maxPrefSize',
        value,
    )

  @sizeAtMinimum.SET
  def _setSizeAtMinimum(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::sizeAtMinimum'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('sizeAtMinimum', value, int, float)
    #  writes the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::sizeAtMinimum
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData13sizeAtMinimum',
        value,
    )

  @sizeAtPreferred.SET
  def _setSizeAtPreferred(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::sizeAtPreferred'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('sizeAtPreferred', value, int, float)
    #  writes the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::sizeAtPreferred
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData15sizeAtPreferred',
        value,
    )

  @sizeAtMaximum.SET
  def _setSizeAtMaximum(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QtGraphicsAnchorLayout::AnchorData::sizeAtMaximum'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('sizeAtMaximum', value, int, float)
    #  writes the data member qreal
    #      QtGraphicsAnchorLayout::AnchorData::sizeAtMaximum
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData13sizeAtMaximum',
        value,
    )

  @item.SET
  def _setItem(self, value: QGraphicsLayoutItem) -> None:
    """
    Writes Qt's data member 'QGraphicsLayoutItem *
    QtGraphicsAnchorLayout::AnchorData::item'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsLayoutItem
    if not isinstance(value, (QGraphicsLayoutItem, NoneType)):
      raise TypeException('item', value, QGraphicsLayoutItem, NoneType)
    #  writes the data member QGraphicsLayoutItem *
    #      QtGraphicsAnchorLayout::AnchorData::item
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData4item',
        self._addressOf(value, 'QGraphicsLayoutItem'),
    )

  @graphicsAnchor.SET
  def _setGraphicsAnchor(self, value: QGraphicsAnchor) -> None:
    """
    Writes Qt's data member 'QGraphicsAnchor *
    QtGraphicsAnchorLayout::AnchorData::graphicsAnchor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QGraphicsAnchor
    if not isinstance(value, (QGraphicsAnchor, NoneType)):
      raise TypeException('graphicsAnchor', value, QGraphicsAnchor, NoneType)
    #  writes the data member QGraphicsAnchor *
    #      QtGraphicsAnchorLayout::AnchorData::graphicsAnchor
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData14graphicsAnchor',
        self._addressOf(value),
    )

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QtGraphicsAnchorLayout::AnchorData::type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member uint QtGraphicsAnchorLayout::AnchorData::type
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData4type', value,
    )

  @isLayoutAnchor.SET
  def _setIsLayoutAnchor(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QtGraphicsAnchorLayout::AnchorData::isLayoutAnchor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isLayoutAnchor', value, int)
    #  writes the data member uint
    #      QtGraphicsAnchorLayout::AnchorData::isLayoutAnchor
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData14isLayoutAnchor',
        value,
    )

  @isCenterAnchor.SET
  def _setIsCenterAnchor(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QtGraphicsAnchorLayout::AnchorData::isCenterAnchor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isCenterAnchor', value, int)
    #  writes the data member uint
    #      QtGraphicsAnchorLayout::AnchorData::isCenterAnchor
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData14isCenterAnchor',
        value,
    )

  @isVertical.SET
  def _setIsVertical(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QtGraphicsAnchorLayout::AnchorData::isVertical'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isVertical', value, int)
    #  writes the data member uint
    #      QtGraphicsAnchorLayout::AnchorData::isVertical
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData10isVertical', value,
    )

  @dependency.SET
  def _setDependency(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QtGraphicsAnchorLayout::AnchorData::dependency'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dependency', value, int)
    #  writes the data member uint
    #      QtGraphicsAnchorLayout::AnchorData::dependency
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout10AnchorData10dependency', value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QtGraphicsAnchorLayout::AnchorData::AnchorData()': leans on
    'QtGraphicsAnchorLayout::AnchorData::~AnchorData()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QtGraphicsAnchorLayout.AnchorData.__init__' has no cute function "
        "yet. Qt's 'QtGraphicsAnchorLayout::AnchorData::AnchorData()': "
        "leans on 'QtGraphicsAnchorLayout::AnchorData::~AnchorData()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def updateChildrenSizes(self) -> None:
    """
    Calls Qt's 'void
    QtGraphicsAnchorLayout::AnchorData::updateChildrenSizes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphicsanchorlayout-anchordata.html
    """
    #  void QtGraphicsAnchorLayout::AnchorData::updateChildrenSizes()
    ritual = (
        'ritual_ZN22QtGraphicsAnchorLayout10AnchorData19updateChildrenSizes'
        'Ev')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QtGraphicsAnchorLayout10AnchorData19updateChildre'
          'nSizesEv')
    self.uglySide.call(ritual)

  @staticmethod
  def dump(*__, **_) -> Never:
    """
    Qt's 'void QtGraphicsAnchorLayout::AnchorData::dump(int indent)': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QtGraphicsAnchorLayout.AnchorData.dump' has no cute function yet. "
        "Qt's 'void QtGraphicsAnchorLayout::AnchorData::dump(int indent)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def refreshSizeHints(*__, **_) -> Never:
    """
    Qt's 'void QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(const
    QLayoutStyleInfo *styleInfo)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QtGraphicsAnchorLayout.AnchorData.refreshSizeHints' has no cute "
        "function yet. Qt's 'void "
        "QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(const "
        "QLayoutStyleInfo *styleInfo)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")


#  Qt's 'QSet<QtGraphicsAnchorLayout::AnchorData *>': the set of
#  QtGraphicsAnchorLayout::AnchorData, which 'QSet[AnchorData]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QtGraphicsAnchorLayout::AnchorData.
QSet.createKind(
    AnchorData, 'address',
    make='ritual_qset_make_QtGraphicsAnchorLayout__AnchorData_ptr',
    add='ritual_qset_add_QtGraphicsAnchorLayout__AnchorData_ptr',
    size='ritual_qset_size_QtGraphicsAnchorLayout__AnchorData_ptr',
    at='ritual_qset_at_QtGraphicsAnchorLayout__AnchorData_ptr',
    drop='ritual_qset_drop_QtGraphicsAnchorLayout__AnchorData_ptr',
)


#  Qt's 'QList<QtGraphicsAnchorLayout::AnchorData *>': the list of
#  QtGraphicsAnchorLayout::AnchorData, which 'QList[AnchorData]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QtGraphicsAnchorLayout::AnchorData.
QList.createKind(
    AnchorData, 'address',
    make='ritual_list_make_QtGraphicsAnchorLayout__AnchorData_ptr',
    add='ritual_list_add_QtGraphicsAnchorLayout__AnchorData_ptr',
    size='ritual_list_size_QtGraphicsAnchorLayout__AnchorData_ptr',
    at='ritual_list_at_QtGraphicsAnchorLayout__AnchorData_ptr',
    drop='ritual_list_drop_QtGraphicsAnchorLayout__AnchorData_ptr',
)
