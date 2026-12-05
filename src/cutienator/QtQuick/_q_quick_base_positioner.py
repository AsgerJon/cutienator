"""
QQuickBasePositioner binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpositioners_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickBasePositioner to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QQuickImplicitSizeItem, QQuickItem, QQuickItemViewTransitioner

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPointF, QRectF, QSizeF
  from . import QQuickBasePositionerPrivate, QQuickPositionerAttached
  from . import QQuickTransition
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickBasePositionerPrivate = WAIT['QQuickBasePositionerPrivate']
  QQuickPositionerAttached = WAIT['QQuickPositionerAttached']
  QQuickTransition = WAIT['QQuickTransition']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickBasePositioner(QQuickImplicitSizeItem):
  """
  The cute side of Qt's QQuickBasePositioner: a plain Python object standing
  in front of one C++ QQuickBasePositioner.

  It is built on the cute 'QQuickImplicitSizeItem', as Qt's
  QQuickBasePositioner is built on Qt's QQuickImplicitSizeItem, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickBasePositioner that has a ritual and that
  Python can call so far, 48 names in all: 'metaObject', 'tr', 'spacing',
  'setSpacing', 'populate', 'setPopulate', 'move', 'setMove', 'add',
  'setAdd', 'qmlAttachedProperties', 'updateAttachedProperties', 'padding',
  'setPadding', 'resetPadding', 'topPadding', 'setTopPadding',
  'resetTopPadding', 'leftPadding', 'setLeftPadding', 'resetLeftPadding',
  'rightPadding', 'setRightPadding', 'resetRightPadding', 'bottomPadding',
  'setBottomPadding', 'resetBottomPadding', 'forceLayout',
  'componentComplete', 'itemChange', 'updatePolish', 'spacingChanged',
  'populateChanged', 'moveChanged', 'addChanged', 'paddingChanged',
  'topPaddingChanged', 'leftPaddingChanged', 'rightPaddingChanged',
  'bottomPaddingChanged', 'positioningComplete', 'prePositioning',
  'doPositioning', 'reportConflictingAnchors', 'positionItem',
  'positionItemX', 'positionItemY', 'd_func'. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickBasePositioner::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickBasePositioner::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickBasePositioner::qt_qmlMarker_uncreatable()': one of Qt's
    own inner workings.
  - Qt's 'void QQuickBasePositioner::qt_qmlMarker_attached()': one of Qt's
    own inner workings.
  - Qt's 'QQuickBasePositioner::~QQuickBasePositioner()': the destructor:
    Python never removes a C++ QQuickBasePositioner.
  - Qt's 'const QQuickBasePositionerPrivate *QQuickBasePositioner::d_func()
    const': takes in Python what 'QQuickBasePositionerPrivate
    *QQuickBasePositioner::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 60 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQuickBasePositioner is created at the first use, not by
    'QQuickBasePositioner(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickBasePositioner.
  - Qt tells when it has removed the C++ QQuickBasePositioner. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickBasePositioner, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class PositionerType(CuteNum):
    """
    The enum 'QQuickBasePositioner::PositionerType' of Qt, with the 4 names
    Qt gives in it.
    """

    NULL = Kee[int](0)
    Horizontal = Kee[int](1)
    Vertical = Kee[int](2)
    Both = Kee[int](3)

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQuickBasePositioner::QmlIsUncreatable' of Qt, with the 1 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

  #  The classes Qt writes inside QQuickBasePositioner, each a class in here
  #  as in C++.

  class PositionedItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickBasePositioner::PositionedItem: a plain
    Python object standing in front of one C++
    QQuickBasePositioner::PositionedItem.

    What exists
    -----------

    Every function of Qt's QQuickBasePositioner::PositionedItem that has a
    ritual and that Python can call so far, 8 names in all: '__eq__',
    'itemX', 'itemY', 'moveTo', 'transitionNextReposition',
    'prepareTransition', 'startTransition', 'updatePadding'. It can be made
    from Python, in 1 way; see '__init__'. The data members of Qt's
    QQuickBasePositioner::PositionedItem that Python can read are attributes,
    8 in all: 'item', 'index', 'isNew', 'isVisible', 'topPadding',
    'leftPadding', 'rightPadding', 'bottomPadding'; see the section
    'NAMESPACE'.

    What to expect
    --------------

    - The C++ QQuickBasePositioner::PositionedItem is created at the first
      use, not by 'QQuickBasePositioner::PositionedItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QQuickBasePositioner::PositionedItem.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QPointF = WAIT['QPointF']
      QQuickItem = WAIT['QQuickItem']
      QRectF = WAIT['QRectF']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickBasePositioner::PositionedItem'

    #  What C++ makes a QQuickBasePositioner::PositionedItem of, unasked,
    #  where a QQuickBasePositioner::PositionedItem is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a QQuickBasePositioner::PositionedItem is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QQuickItem',)

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickBasePositioner::PositionedItem, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    item = Field()
    index = Field()
    isNew = Field()
    isVisible = Field()
    topPadding = Field()
    leftPadding = Field()
    rightPadding = Field()
    bottomPadding = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.GET
    def _getItem(self) -> Optional[QQuickItem]:
      """
      Reads Qt's data member 'QQuickItem *
      QQuickBasePositioner::PositionedItem::item'.
      """
      #  reads the data member QQuickItem *
      #      QQuickBasePositioner::PositionedItem::item
      address = self.uglySide.call(
          'ritual_get_20QQuickBasePositioner14PositionedItem4item',
      )
      from . import QQuickItem
      return QQuickItem._cuteAt(address)

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickBasePositioner::PositionedItem::index'.
      """
      #  reads the data member int
      #      QQuickBasePositioner::PositionedItem::index
      return self.uglySide.call(
          'ritual_get_20QQuickBasePositioner14PositionedItem5index',
      )

    @isNew.GET
    def _getIsNew(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickBasePositioner::PositionedItem::isNew'.
      """
      #  reads the data member bool
      #      QQuickBasePositioner::PositionedItem::isNew
      return self.uglySide.call(
          'ritual_get_20QQuickBasePositioner14PositionedItem5isNew',
      )

    @isVisible.GET
    def _getIsVisible(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickBasePositioner::PositionedItem::isVisible'.
      """
      #  reads the data member bool
      #      QQuickBasePositioner::PositionedItem::isVisible
      return self.uglySide.call(
          'ritual_get_20QQuickBasePositioner14PositionedItem9isVisible',
      )

    @topPadding.GET
    def _getTopPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickBasePositioner::PositionedItem::topPadding'.
      """
      #  reads the data member qreal
      #      QQuickBasePositioner::PositionedItem::topPadding
      return self.uglySide.call(
          'ritual_get_20QQuickBasePositioner14PositionedItem10topPadding',
      )

    @leftPadding.GET
    def _getLeftPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickBasePositioner::PositionedItem::leftPadding'.
      """
      #  reads the data member qreal
      #      QQuickBasePositioner::PositionedItem::leftPadding
      return self.uglySide.call(
          'ritual_get_20QQuickBasePositioner14PositionedItem11leftPadding',
      )

    @rightPadding.GET
    def _getRightPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickBasePositioner::PositionedItem::rightPadding'.
      """
      #  reads the data member qreal
      #      QQuickBasePositioner::PositionedItem::rightPadding
      return self.uglySide.call(
          'ritual_get_20QQuickBasePositioner14PositionedItem12rightPadding',
      )

    @bottomPadding.GET
    def _getBottomPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickBasePositioner::PositionedItem::bottomPadding'.
      """
      #  reads the data member qreal
      #      QQuickBasePositioner::PositionedItem::bottomPadding
      return self.uglySide.call(
          'ritual_get_20QQuickBasePositioner14PositionedItem13bottomPadding',
      )

    def itemX(self) -> float:
      """
      Calls Qt's 'qreal QQuickBasePositioner::PositionedItem::itemX() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickbasepositioner-positioneditem.html#itemX
      """
      #  qreal QQuickBasePositioner::PositionedItem::itemX() const
      return self.uglySide.call(
          'ritual_ZNK20QQuickBasePositioner14PositionedItem5itemXEv',
      )

    def itemY(self) -> float:
      """
      Calls Qt's 'qreal QQuickBasePositioner::PositionedItem::itemY() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickbasepositioner-positioneditem.html#itemY
      """
      #  qreal QQuickBasePositioner::PositionedItem::itemY() const
      return self.uglySide.call(
          'ritual_ZNK20QQuickBasePositioner14PositionedItem5itemYEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.SET
    def _setItem(self, value: QQuickItem) -> None:
      """
      Writes Qt's data member 'QQuickItem *
      QQuickBasePositioner::PositionedItem::item'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQuickItem
      if not isinstance(value, (QQuickItem, NoneType)):
        raise TypeException('item', value, QQuickItem, NoneType)
      #  writes the data member QQuickItem *
      #      QQuickBasePositioner::PositionedItem::item
      self.uglySide.call(
          'ritual_set_20QQuickBasePositioner14PositionedItem4item',
          self._addressOf(value),
      )

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickBasePositioner::PositionedItem::index'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member int
      #      QQuickBasePositioner::PositionedItem::index
      self.uglySide.call(
          'ritual_set_20QQuickBasePositioner14PositionedItem5index', value,
      )

    @isNew.SET
    def _setIsNew(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickBasePositioner::PositionedItem::isNew'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isNew', value, bool)
      #  writes the data member bool
      #      QQuickBasePositioner::PositionedItem::isNew
      self.uglySide.call(
          'ritual_set_20QQuickBasePositioner14PositionedItem5isNew', value,
      )

    @isVisible.SET
    def _setIsVisible(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickBasePositioner::PositionedItem::isVisible'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isVisible', value, bool)
      #  writes the data member bool
      #      QQuickBasePositioner::PositionedItem::isVisible
      self.uglySide.call(
          'ritual_set_20QQuickBasePositioner14PositionedItem9isVisible',
          value,
      )

    @topPadding.SET
    def _setTopPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickBasePositioner::PositionedItem::topPadding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('topPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickBasePositioner::PositionedItem::topPadding
      self.uglySide.call(
          'ritual_set_20QQuickBasePositioner14PositionedItem10topPadding',
          value,
      )

    @leftPadding.SET
    def _setLeftPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickBasePositioner::PositionedItem::leftPadding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('leftPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickBasePositioner::PositionedItem::leftPadding
      self.uglySide.call(
          'ritual_set_20QQuickBasePositioner14PositionedItem11leftPadding',
          value,
      )

    @rightPadding.SET
    def _setRightPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickBasePositioner::PositionedItem::rightPadding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rightPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickBasePositioner::PositionedItem::rightPadding
      self.uglySide.call(
          'ritual_set_20QQuickBasePositioner14PositionedItem12rightPadding',
          value,
      )

    @bottomPadding.SET
    def _setBottomPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickBasePositioner::PositionedItem::bottomPadding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('bottomPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickBasePositioner::PositionedItem::bottomPadding
      self.uglySide.call(
          'ritual_set_20QQuickBasePositioner14PositionedItem13bottomPadding',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __eq__(self, other: QQuickBasePositioner.PositionedItem) -> bool:
      """
      Calls Qt's 'bool QQuickBasePositioner::PositionedItem::operator==(const
      PositionedItem &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickbasepositioner-positioneditem.html

      Parameters
      ----------

      other : QQuickBasePositioner.PositionedItem
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  bool QQuickBasePositioner::PositionedItem::operator==(const
      #      PositionedItem &other) const
      return self.uglySide.call(
          'ritual_ZNK20QQuickBasePositioner14PositionedItemeqERKS0_',
          self._addressOf(other),
      )

    @overload(QQuickItem)
    @overload(NoneType)
    def __eq__(self, other: Optional[QQuickItem]) -> bool:
      """
      Calls Qt's 'bool QQuickBasePositioner::PositionedItem::operator==(const
      QQuickItem *other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickbasepositioner-positioneditem.html

      Parameters
      ----------

      other : Optional[QQuickItem]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  bool QQuickBasePositioner::PositionedItem::operator==(const
      #      QQuickItem *other) const
      return self.uglySide.call(
          'ritual_ZNK20QQuickBasePositioner14PositionedItemeqEPK10QQuickIte'
          'm',
          self._addressOf(other),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QQuickItem)
    @overload(NoneType)
    def __init__(self, i: Optional[QQuickItem]) -> None:
      """
      Notes what was given, for Qt's
      'QQuickBasePositioner::PositionedItem::PositionedItem(QQuickItem *i)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickbasepositioner-positioneditem.html

      Parameters
      ----------

      i : Optional[QQuickItem]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QQuickBasePositioner::PositionedItem::PositionedItem(QQuickItem *i)
      self._noteCreation(
          QQuickBasePositioner.PositionedItem, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN20QQuickBasePositioner14PositionedItemC1EP10QQuickI'
              'tem',
              self._addressOf(i),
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

    @overload(QPointF)
    def moveTo(self, pos: QPointF) -> None:
      """
      Calls Qt's 'void QQuickBasePositioner::PositionedItem::moveTo(const
      QPointF &pos)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickbasepositioner-positioneditem.html#moveTo

      Parameters
      ----------

      pos : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.
      """
      #  void QQuickBasePositioner::PositionedItem::moveTo(const QPointF
      #      &pos)
      self.uglySide.call(
          'ritual_ZN20QQuickBasePositioner14PositionedItem6moveToERK7QPoint'
          'F',
          self._valueOf(pos, 'QPointF'),
      )

    @overload(
        QQuickItemViewTransitioner,
        QQuickItemViewTransitioner.TransitionType, bool,
    )
    @overload(NoneType, QQuickItemViewTransitioner.TransitionType, bool)
    def transitionNextReposition(
        self,
        transitioner: Optional[QQuickItemViewTransitioner],
        type: QQuickItemViewTransitioner.TransitionType,
        asTarget: bool,
    ) -> None:
      """
      Calls Qt's 'void
      QQuickBasePositioner::PositionedItem::transitionNextReposition(
      QQuickItemViewTransitioner *transitioner,
      QQuickItemViewTransitioner::TransitionType type, bool asTarget)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickbasepositioner-positioneditem.html

      Parameters
      ----------

      transitioner : Optional[QQuickItemViewTransitioner]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      type : QQuickItemViewTransitioner.TransitionType
        Passed on as its number.

      asTarget : bool
        Passed on as it is.
      """
      #  void QQuickBasePositioner::PositionedItem::transitionNextReposition(
      #      QQuickItemViewTransitioner *transitioner,
      #      QQuickItemViewTransitioner::TransitionType type, bool asTarget)
      self.uglySide.call(
          'ritual_ZN20QQuickBasePositioner14PositionedItem24transitionNextR'
          'epositionEP26QQuickItemViewTransitionerNS1_14TransitionTypeEb',
          self._addressOf(transitioner), type.value, asTarget,
      )

    @overload(QQuickItemViewTransitioner, QRectF)
    @overload(NoneType, QRectF)
    def prepareTransition(
        self,
        transitioner: Optional[QQuickItemViewTransitioner],
        viewBounds: QRectF,
    ) -> bool:
      """
      Calls Qt's 'bool
      QQuickBasePositioner::PositionedItem::prepareTransition(
      QQuickItemViewTransitioner *transitioner, const QRectF &viewBounds)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickbasepositioner-positioneditem.html

      Parameters
      ----------

      transitioner : Optional[QQuickItemViewTransitioner]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      viewBounds : QRectF
        Passed on as a value: Qt reads the C++ QRectF, which stays Python's
        own.
      """
      #  bool QQuickBasePositioner::PositionedItem::prepareTransition(
      #      QQuickItemViewTransitioner *transitioner, const QRectF
      #      &viewBounds)
      return self.uglySide.call(
          'ritual_ZN20QQuickBasePositioner14PositionedItem17prepareTransiti'
          'onEP26QQuickItemViewTransitionerRK6QRectF',
          self._addressOf(transitioner), self._valueOf(viewBounds),
      )

    @overload(QQuickItemViewTransitioner)
    @overload(NoneType)
    def startTransition(
        self,
        transitioner: Optional[QQuickItemViewTransitioner],
    ) -> None:
      """
      Calls Qt's 'void QQuickBasePositioner::PositionedItem::startTransition(
      QQuickItemViewTransitioner *transitioner)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickbasepositioner-positioneditem.html

      Parameters
      ----------

      transitioner : Optional[QQuickItemViewTransitioner]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QQuickBasePositioner::PositionedItem::startTransition(
      #      QQuickItemViewTransitioner *transitioner)
      self.uglySide.call(
          'ritual_ZN20QQuickBasePositioner14PositionedItem15startTransition'
          'EP26QQuickItemViewTransitioner',
          self._addressOf(transitioner),
      )

    @overload(float, float, float, float)
    def updatePadding(
        self,
        lp: float,
        tp: float,
        rp: float,
        bp: float,
    ) -> None:
      """
      Calls Qt's 'void
      QQuickBasePositioner::PositionedItem::updatePadding(qreal lp, qreal tp,
      qreal rp, qreal bp)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickbasepositioner-positioneditem.html

      Parameters
      ----------

      lp : float
        Passed on as it is.

      tp : float
        Passed on as it is.

      rp : float
        Passed on as it is.

      bp : float
        Passed on as it is.
      """
      #  void QQuickBasePositioner::PositionedItem::updatePadding(qreal lp,
      #      qreal tp, qreal rp, qreal bp)
      self.uglySide.call(
          'ritual_ZN20QQuickBasePositioner14PositionedItem13updatePaddingEd'
          'ddd',
          lp, tp, rp, bp,
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuickBasePositioner::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickbasepositioner.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickBasePositioner::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickBasePositioner2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def qmlAttachedProperties(
      obj: Optional[QObject],
  ) -> Optional[QQuickPositionerAttached]:
    """
    Calls Qt's 'QQuickPositionerAttached
    *QQuickBasePositioner::qmlAttachedProperties(QObject *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#qmlAttachedProperties

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickPositionerAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPositionerAttached
    #      *QQuickBasePositioner::qmlAttachedProperties(QObject *obj)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN20QQuickBasePositioner21qmlAttachedPropertiesEP7QObject',
        CuteMixin._addressOf(obj, 'QObject'),
    )
    from . import QQuickPositionerAttached
    return QQuickPositionerAttached._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickBasePositioner'
  #  The signals Qt declares in QQuickBasePositioner, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'spacingChanged', 'populateChanged', 'moveChanged', 'addChanged',
      'paddingChanged', 'topPaddingChanged', 'leftPaddingChanged',
      'rightPaddingChanged', 'bottomPaddingChanged', 'positioningComplete',
  )

  #  A C++ QQuickBasePositioner Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickBasePositioner'

  #  The functions Qt calls itself that QQuickBasePositioner is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'doPositioning': (
          ('_ZN20QQuickBasePositioner13doPositioningEP6QSizeF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QSizeF'),
           )),
      ),
      'reportConflictingAnchors': (
          ('_ZN20QQuickBasePositioner24reportConflictingAnchorsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickBasePositioner::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickBasePositioner::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickBasePositioner10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def spacing(self) -> float:
    """
    Calls Qt's 'qreal QQuickBasePositioner::spacing() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickbasepositioner.html#spacing
    """
    #  qreal QQuickBasePositioner::spacing() const
    return self.uglySide.call('ritual_ZNK20QQuickBasePositioner7spacingEv')

  def populate(self) -> Optional[QQuickTransition]:
    """
    Calls Qt's 'QQuickTransition *QQuickBasePositioner::populate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickbasepositioner.html#populate

    Returns
    -------

    Optional[QQuickTransition]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTransition *QQuickBasePositioner::populate() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickBasePositioner8populateEv',
    )
    from . import QQuickTransition
    return QQuickTransition._cuteAt(address)

  def move(self) -> Optional[QQuickTransition]:
    """
    Calls Qt's 'QQuickTransition *QQuickBasePositioner::move() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickbasepositioner.html#move

    Returns
    -------

    Optional[QQuickTransition]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTransition *QQuickBasePositioner::move() const
    address = self.uglySide.call('ritual_ZNK20QQuickBasePositioner4moveEv')
    from . import QQuickTransition
    return QQuickTransition._cuteAt(address)

  def add(self) -> Optional[QQuickTransition]:
    """
    Calls Qt's 'QQuickTransition *QQuickBasePositioner::add() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickbasepositioner.html#add

    Returns
    -------

    Optional[QQuickTransition]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTransition *QQuickBasePositioner::add() const
    address = self.uglySide.call('ritual_ZNK20QQuickBasePositioner3addEv')
    from . import QQuickTransition
    return QQuickTransition._cuteAt(address)

  def padding(self) -> float:
    """
    Calls Qt's 'qreal QQuickBasePositioner::padding() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickbasepositioner.html#padding
    """
    #  qreal QQuickBasePositioner::padding() const
    return self.uglySide.call('ritual_ZNK20QQuickBasePositioner7paddingEv')

  def topPadding(self) -> float:
    """
    Calls Qt's 'qreal QQuickBasePositioner::topPadding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#topPadding
    """
    #  qreal QQuickBasePositioner::topPadding() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickBasePositioner10topPaddingEv',
    )

  def leftPadding(self) -> float:
    """
    Calls Qt's 'qreal QQuickBasePositioner::leftPadding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#leftPadding
    """
    #  qreal QQuickBasePositioner::leftPadding() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickBasePositioner11leftPaddingEv',
    )

  def rightPadding(self) -> float:
    """
    Calls Qt's 'qreal QQuickBasePositioner::rightPadding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#rightPadding
    """
    #  qreal QQuickBasePositioner::rightPadding() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickBasePositioner12rightPaddingEv',
    )

  def bottomPadding(self) -> float:
    """
    Calls Qt's 'qreal QQuickBasePositioner::bottomPadding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#bottomPadding
    """
    #  qreal QQuickBasePositioner::bottomPadding() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickBasePositioner13bottomPaddingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setSpacing(self, s: float) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::setSpacing(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#setSpacing

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QQuickBasePositioner::setSpacing(qreal a0)
    self.uglySide.call('ritual_ZN20QQuickBasePositioner10setSpacingEd', s)

  @overload(QQuickTransition)
  @overload(NoneType)
  def setPopulate(self, transition: Optional[QQuickTransition]) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::setPopulate(QQuickTransition
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#setPopulate

    Parameters
    ----------

    transition : Optional[QQuickTransition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickBasePositioner::setPopulate(QQuickTransition *a0)
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner11setPopulateEP16QQuickTransition',
        self._addressOf(transition),
    )

  @overload(QQuickTransition)
  @overload(NoneType)
  def setMove(self, mt: Optional[QQuickTransition]) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::setMove(QQuickTransition *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickbasepositioner.html#setMove

    Parameters
    ----------

    mt : Optional[QQuickTransition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickBasePositioner::setMove(QQuickTransition *a0)
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner7setMoveEP16QQuickTransition',
        self._addressOf(mt),
    )

  @overload(QQuickTransition)
  @overload(NoneType)
  def setAdd(self, add: Optional[QQuickTransition]) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::setAdd(QQuickTransition *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickbasepositioner.html#setAdd

    Parameters
    ----------

    add : Optional[QQuickTransition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickBasePositioner::setAdd(QQuickTransition *a0)
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner6setAddEP16QQuickTransition',
        self._addressOf(add),
    )

  @overload(float)
  def setPadding(self, padding: float) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::setPadding(qreal padding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#setPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.
    """
    #  void QQuickBasePositioner::setPadding(qreal padding)
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner10setPaddingEd', padding,
    )

  @overload(float)
  def setTopPadding(self, padding: float) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::setTopPadding(qreal padding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#setTopPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.
    """
    #  void QQuickBasePositioner::setTopPadding(qreal padding)
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner13setTopPaddingEd', padding,
    )

  @overload(float)
  def setLeftPadding(self, padding: float) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::setLeftPadding(qreal padding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#setLeftPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.
    """
    #  void QQuickBasePositioner::setLeftPadding(qreal padding)
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner14setLeftPaddingEd', padding,
    )

  @overload(float)
  def setRightPadding(self, padding: float) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::setRightPadding(qreal padding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#setRightPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.
    """
    #  void QQuickBasePositioner::setRightPadding(qreal padding)
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner15setRightPaddingEd', padding,
    )

  @overload(float)
  def setBottomPadding(self, padding: float) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::setBottomPadding(qreal padding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#setBottomPadding

    Parameters
    ----------

    padding : float
      Passed on as it is.
    """
    #  void QQuickBasePositioner::setBottomPadding(qreal padding)
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner16setBottomPaddingEd', padding,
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

  @overload(PositionerType, QQuickItem)
  @overload(PositionerType, NoneType)
  def __init__(
      self,
      at: PositionerType,
      parent: Optional[QQuickItem],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickBasePositioner::QQuickBasePositioner(PositionerType a0, QQuickItem
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#QQuickBasePositioner

    Parameters
    ----------

    at : PositionerType
      Passed on as its number.

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickBasePositioner::QQuickBasePositioner(PositionerType a0,
    #      QQuickItem *parent)
    self._noteCreation(QQuickBasePositioner, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN20QQuickBasePositionerC1ENS_14PositionerTypeEP10QQuickIte'
        'm',
        at.value, self._addressOf(parent),
    ))

  @overload(QQuickBasePositionerPrivate, PositionerType, QQuickItem)
  @overload(QQuickBasePositionerPrivate, PositionerType, NoneType)
  def __init__(
      self,
      dd: QQuickBasePositionerPrivate,
      at: PositionerType,
      parent: Optional[QQuickItem],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickBasePositioner::QQuickBasePositioner(QQuickBasePositionerPrivate
    &dd, PositionerType at, QQuickItem *parent)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#QQuickBasePositioner

    Parameters
    ----------

    dd : QQuickBasePositionerPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    at : PositionerType
      Passed on as its number.

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickBasePositioner::QQuickBasePositioner(QQuickBasePositionerPrivate
    #      &dd, PositionerType at, QQuickItem *parent)
    self._noteCreation(QQuickBasePositioner, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN20QQuickBasePositionerC1ER27QQuickBasePositionerPrivateNS'
        '_14PositionerTypeEP10QQuickItem',
        self._addressOf(dd), at.value, self._addressOf(parent),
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

  @overload()
  @overload(QQuickPositionerAttached)
  @overload(NoneType)
  @overload(QQuickPositionerAttached, QQuickItem)
  @overload(QQuickPositionerAttached, NoneType)
  @overload(NoneType, QQuickItem)
  @overload(NoneType, NoneType)
  def updateAttachedProperties(
      self,
      specificProperty: Optional[QQuickPositionerAttached] = None,
      specificPropertyOwner: Optional[QQuickItem] = None,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickBasePositioner::updateAttachedProperties(QQuickPositionerAttached
    *specificProperty, QQuickItem *specificPropertyOwner) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#updateAttachedProperties

    Parameters
    ----------

    specificProperty : Optional[QQuickPositionerAttached]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    specificPropertyOwner : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QQuickBasePositioner::updateAttachedProperties(
    #      QQuickPositionerAttached *specificProperty, QQuickItem
    #      *specificPropertyOwner) const
    self.uglySide.call(
        'ritual_ZNK20QQuickBasePositioner24updateAttachedPropertiesEP24QQui'
        'ckPositionerAttachedP10QQuickItem',
        self._addressOf(specificProperty),
        self._addressOf(specificPropertyOwner),
    )

  def resetPadding(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::resetPadding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#resetPadding
    """
    #  void QQuickBasePositioner::resetPadding()
    self.uglySide.call('ritual_ZN20QQuickBasePositioner12resetPaddingEv')

  def resetTopPadding(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::resetTopPadding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#resetTopPadding
    """
    #  void QQuickBasePositioner::resetTopPadding()
    self.uglySide.call('ritual_ZN20QQuickBasePositioner15resetTopPaddingEv')

  def resetLeftPadding(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::resetLeftPadding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#resetLeftPadding
    """
    #  void QQuickBasePositioner::resetLeftPadding()
    self.uglySide.call('ritual_ZN20QQuickBasePositioner16resetLeftPaddingEv')

  def resetRightPadding(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::resetRightPadding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#resetRightPadding
    """
    #  void QQuickBasePositioner::resetRightPadding()
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner17resetRightPaddingEv',
    )

  def resetBottomPadding(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::resetBottomPadding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#resetBottomPadding
    """
    #  void QQuickBasePositioner::resetBottomPadding()
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner18resetBottomPaddingEv',
    )

  def forceLayout(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::forceLayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#forceLayout
    """
    #  void QQuickBasePositioner::forceLayout()
    self.uglySide.call('ritual_ZN20QQuickBasePositioner11forceLayoutEv')

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#componentComplete
    """
    #  void QQuickBasePositioner::componentComplete()
    ritual = 'ritual_ZN20QQuickBasePositioner17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QQuickBasePositioner17componentCompleteEv'
    self.uglySide.call(ritual)

  @overload(QQuickItem.ItemChange, QQuickItem.ItemChangeData)
  def itemChange(
      self,
      change: QQuickItem.ItemChange,
      value: QQuickItem.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::itemChange(ItemChange a0, const
    ItemChangeData &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#itemChange

    Parameters
    ----------

    change : QQuickItem.ItemChange
      Passed on as its number.

    value : QQuickItem.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuickItem::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuickBasePositioner::itemChange(ItemChange a0, const
    #      ItemChangeData &a1)
    ritual = (
        'ritual_ZN20QQuickBasePositioner10itemChangeEN10QQuickItem10ItemCha'
        'ngeERKNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QQuickBasePositioner10itemChangeEN10QQuickItem10I'
          'temChangeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(value))

  def updatePolish(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::updatePolish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#updatePolish
    """
    #  void QQuickBasePositioner::updatePolish()
    ritual = 'ritual_ZN20QQuickBasePositioner12updatePolishEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QQuickBasePositioner12updatePolishEv'
    self.uglySide.call(ritual)

  def spacingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::spacingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#spacingChanged
    """
    #  void QQuickBasePositioner::spacingChanged()
    self.uglySide.call('ritual_ZN20QQuickBasePositioner14spacingChangedEv')

  def populateChanged(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::populateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#populateChanged
    """
    #  void QQuickBasePositioner::populateChanged()
    self.uglySide.call('ritual_ZN20QQuickBasePositioner15populateChangedEv')

  def moveChanged(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::moveChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#moveChanged
    """
    #  void QQuickBasePositioner::moveChanged()
    self.uglySide.call('ritual_ZN20QQuickBasePositioner11moveChangedEv')

  def addChanged(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::addChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#addChanged
    """
    #  void QQuickBasePositioner::addChanged()
    self.uglySide.call('ritual_ZN20QQuickBasePositioner10addChangedEv')

  def paddingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::paddingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#paddingChanged
    """
    #  void QQuickBasePositioner::paddingChanged()
    self.uglySide.call('ritual_ZN20QQuickBasePositioner14paddingChangedEv')

  def topPaddingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::topPaddingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#topPaddingChanged
    """
    #  void QQuickBasePositioner::topPaddingChanged()
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner17topPaddingChangedEv',
    )

  def leftPaddingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::leftPaddingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#leftPaddingChanged
    """
    #  void QQuickBasePositioner::leftPaddingChanged()
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner18leftPaddingChangedEv',
    )

  def rightPaddingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::rightPaddingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#rightPaddingChanged
    """
    #  void QQuickBasePositioner::rightPaddingChanged()
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner19rightPaddingChangedEv',
    )

  def bottomPaddingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::bottomPaddingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#bottomPaddingChanged
    """
    #  void QQuickBasePositioner::bottomPaddingChanged()
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner20bottomPaddingChangedEv',
    )

  def positioningComplete(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::positioningComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#positioningComplete
    """
    #  void QQuickBasePositioner::positioningComplete()
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner19positioningCompleteEv',
    )

  def prePositioning(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::prePositioning()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#prePositioning
    """
    #  void QQuickBasePositioner::prePositioning()
    self.uglySide.call('ritual_ZN20QQuickBasePositioner14prePositioningEv')

  @overload(QSizeF)
  @overload(NoneType)
  @abstract
  def doPositioning(self, contentSize: Optional[QSizeF]) -> None:
    """
    Qt's 'void QQuickBasePositioner::doPositioning(QSizeF *contentSize)', an
    abstract method: a class built on QQuickBasePositioner writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#doPositioning

    Parameters
    ----------

    contentSize : Optional[QSizeF]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @abstract
  def reportConflictingAnchors(self) -> None:
    """
    Qt's 'void QQuickBasePositioner::reportConflictingAnchors()', an abstract
    method: a class built on QQuickBasePositioner writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#reportConflictingAnchors
    """

  @overload(float, float, PositionedItem)
  @overload(float, float, NoneType)
  def positionItem(
      self,
      x: float,
      y: float,
      target: Optional[PositionedItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::positionItem(qreal x, qreal y,
    PositionedItem *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#positionItem

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    target : Optional[PositionedItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickBasePositioner::positionItem(qreal x, qreal y,
    #      PositionedItem *target)
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner12positionItemEddPNS_14PositionedIt'
        'emE',
        x, y, self._addressOf(target),
    )

  @overload(float, PositionedItem)
  @overload(float, NoneType)
  def positionItemX(
      self,
      x: float,
      target: Optional[PositionedItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::positionItemX(qreal a0,
    PositionedItem *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#positionItemX

    Parameters
    ----------

    x : float
      Passed on as it is.

    target : Optional[PositionedItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickBasePositioner::positionItemX(qreal a0, PositionedItem
    #      *target)
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner13positionItemXEdPNS_14PositionedIt'
        'emE',
        x, self._addressOf(target),
    )

  @overload(float, PositionedItem)
  @overload(float, NoneType)
  def positionItemY(
      self,
      y: float,
      target: Optional[PositionedItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickBasePositioner::positionItemY(qreal a0,
    PositionedItem *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositioner.html#positionItemY

    Parameters
    ----------

    y : float
      Passed on as it is.

    target : Optional[PositionedItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickBasePositioner::positionItemY(qreal a0, PositionedItem
    #      *target)
    self.uglySide.call(
        'ritual_ZN20QQuickBasePositioner13positionItemYEdPNS_14PositionedIt'
        'emE',
        y, self._addressOf(target),
    )

  def d_func(self) -> Optional[QQuickBasePositionerPrivate]:
    """
    Calls Qt's 'QQuickBasePositionerPrivate *QQuickBasePositioner::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickbasepositioner.html#d_func

    Returns
    -------

    Optional[QQuickBasePositionerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickBasePositionerPrivate *QQuickBasePositioner::d_func()
    address = self.uglySide.call('ritual_ZN20QQuickBasePositioner6d_funcEv')
    from . import QQuickBasePositionerPrivate
    return QQuickBasePositionerPrivate._cuteAt(address)
