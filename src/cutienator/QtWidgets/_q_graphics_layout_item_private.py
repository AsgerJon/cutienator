"""
QGraphicsLayoutItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicslayoutitem_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGraphicsLayoutItemPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QSizeF
  from . import QGraphicsItem, QGraphicsLayoutItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsLayoutItem = WAIT['QGraphicsLayoutItem']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsLayoutItemPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGraphicsLayoutItemPrivate: a plain Python object
  standing in front of one C++ QGraphicsLayoutItemPrivate.

  C++ hands a QGraphicsLayoutItemPrivate around as a copy, so every C++
  QGraphicsLayoutItemPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QGraphicsLayoutItemPrivate that has a ritual and
  that Python can call so far, 9 names in all: 'q_func', 'get', 'init',
  'parentItem', 'ensureUserSizeHints', 'setSize', 'setSizeComponent',
  'hasHeightForWidth', 'hasWidthForHeight'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QGraphicsLayoutItemPrivate
  that Python can read are attributes, 11 in all: 'sizePolicy', 'parent',
  'userSizeHints', 'cachedConstraint', 'sizeHintCacheDirty',
  'sizeHintWithConstraintCacheDirty', 'isLayout', 'ownedByLayout', 'q_ptr',
  'geom', 'graphicsItem'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsLayoutItem *QGraphicsLayoutItemPrivate::q_func()
    const': takes in Python what 'QGraphicsLayoutItem
    *QGraphicsLayoutItemPrivate::q_func()' takes.
  - Qt's 'QGraphicsLayoutItemPrivate::~QGraphicsLayoutItemPrivate()': the
    destructor: Python removes its C++ QGraphicsLayoutItemPrivate by it, and
    has no other use for it.
  - Qt's 'const QGraphicsLayoutItemPrivate
    *QGraphicsLayoutItemPrivate::get(const QGraphicsLayoutItem *q)': takes in
    Python what 'QGraphicsLayoutItemPrivate
    *QGraphicsLayoutItemPrivate::get(QGraphicsLayoutItem *q)' takes.

  What has no ritual
  ------------------

  1 of the 15 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QGraphicsLayoutItemPrivate is created at the first use, not by
    'QGraphicsLayoutItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGraphicsLayoutItemPrivate back gives a copy the
    ritual made for Python, in a new cute QGraphicsLayoutItemPrivate.
  - Each name of Qt's QGraphicsLayoutItemPrivate that has no cute function
    yet, 'effectiveSizeHints', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QGraphicsLayoutItemPrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class SizeComponent(CuteNum):
    """
    The enum 'QGraphicsLayoutItemPrivate::SizeComponent' of Qt, with the 2
    names Qt gives in it.
    """

    Width = Kee[int](0)
    Height = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGraphicsLayoutItem)
  @overload(NoneType)
  def get(
      q: Optional[QGraphicsLayoutItem],
  ) -> Optional[QGraphicsLayoutItemPrivate]:
    """
    Calls Qt's 'QGraphicsLayoutItemPrivate
    *QGraphicsLayoutItemPrivate::get(QGraphicsLayoutItem *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitemprivate.html#get

    Parameters
    ----------

    q : Optional[QGraphicsLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGraphicsLayoutItemPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsLayoutItemPrivate
    #      *QGraphicsLayoutItemPrivate::get(QGraphicsLayoutItem *q)
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN26QGraphicsLayoutItemPrivate3getEP19QGraphicsLayoutItem',
        CuteMixin._addressOf(q, 'QGraphicsLayoutItem'),
    )
    return QGraphicsLayoutItemPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsLayoutItemPrivate'

  #  Qt's '~QGraphicsLayoutItemPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QGraphicsLayoutItemPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QGraphicsLayoutItemPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsLayoutItemPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  sizePolicy = Field()
  parent = Field()
  userSizeHints = Field()
  cachedConstraint = Field()
  sizeHintCacheDirty = Field()
  sizeHintWithConstraintCacheDirty = Field()
  isLayout = Field()
  ownedByLayout = Field()
  q_ptr = Field()
  geom = Field()
  graphicsItem = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sizePolicy.GET
  def _getSizePolicy(self) -> QSizePolicy:
    """
    Reads Qt's data member 'QSizePolicy
    QGraphicsLayoutItemPrivate::sizePolicy' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGraphicsLayoutItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSizePolicy
    #      QGraphicsLayoutItemPrivate::sizePolicy
    address = self.uglySide.call(
        'ritual_get_26QGraphicsLayoutItemPrivate10sizePolicy',
    )
    from . import QSizePolicy
    return QSizePolicy._cuteInside(address, self)

  @parent.GET
  def _getParent(self) -> Optional[QGraphicsLayoutItem]:
    """
    Reads Qt's data member 'QGraphicsLayoutItem *
    QGraphicsLayoutItemPrivate::parent'.
    """
    #  reads the data member QGraphicsLayoutItem *
    #      QGraphicsLayoutItemPrivate::parent
    address = self.uglySide.call(
        'ritual_get_26QGraphicsLayoutItemPrivate6parent',
    )
    from . import QGraphicsLayoutItem
    return QGraphicsLayoutItem._cuteAt(address)

  @userSizeHints.GET
  def _getUserSizeHints(self) -> Optional[QSizeF]:
    """
    Reads Qt's data member 'QSizeF *
    QGraphicsLayoutItemPrivate::userSizeHints'.
    """
    #  reads the data member QSizeF *
    #      QGraphicsLayoutItemPrivate::userSizeHints
    address = self.uglySide.call(
        'ritual_get_26QGraphicsLayoutItemPrivate13userSizeHints',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteAt(address)

  @cachedConstraint.GET
  def _getCachedConstraint(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF
    QGraphicsLayoutItemPrivate::cachedConstraint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsLayoutItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSizeF
    #      QGraphicsLayoutItemPrivate::cachedConstraint
    address = self.uglySide.call(
        'ritual_get_26QGraphicsLayoutItemPrivate16cachedConstraint',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @sizeHintCacheDirty.GET
  def _getSizeHintCacheDirty(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsLayoutItemPrivate::sizeHintCacheDirty'.
    """
    #  reads the data member quint32
    #      QGraphicsLayoutItemPrivate::sizeHintCacheDirty
    return self.uglySide.call(
        'ritual_get_26QGraphicsLayoutItemPrivate18sizeHintCacheDirty',
    )

  @sizeHintWithConstraintCacheDirty.GET
  def _getSizeHintWithConstraintCacheDirty(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsLayoutItemPrivate::sizeHintWithConstraintCacheDirty'.
    """
    #  reads the data member quint32
    #      QGraphicsLayoutItemPrivate::sizeHintWithConstraintCacheDirty
    return self.uglySide.call(
        'ritual_get_26QGraphicsLayoutItemPrivate32sizeHintWithConstraintCac'
        'heDirty',
    )

  @isLayout.GET
  def _getIsLayout(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsLayoutItemPrivate::isLayout'.
    """
    #  reads the data member quint32 QGraphicsLayoutItemPrivate::isLayout
    return self.uglySide.call(
        'ritual_get_26QGraphicsLayoutItemPrivate8isLayout',
    )

  @ownedByLayout.GET
  def _getOwnedByLayout(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsLayoutItemPrivate::ownedByLayout'.
    """
    #  reads the data member quint32
    #      QGraphicsLayoutItemPrivate::ownedByLayout
    return self.uglySide.call(
        'ritual_get_26QGraphicsLayoutItemPrivate13ownedByLayout',
    )

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QGraphicsLayoutItem]:
    """
    Reads Qt's data member 'QGraphicsLayoutItem *
    QGraphicsLayoutItemPrivate::q_ptr'.
    """
    #  reads the data member QGraphicsLayoutItem *
    #      QGraphicsLayoutItemPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_26QGraphicsLayoutItemPrivate5q_ptr',
    )
    from . import QGraphicsLayoutItem
    return QGraphicsLayoutItem._cuteAt(address)

  @geom.GET
  def _getGeom(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QGraphicsLayoutItemPrivate::geom' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsLayoutItemPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRectF QGraphicsLayoutItemPrivate::geom
    address = self.uglySide.call(
        'ritual_get_26QGraphicsLayoutItemPrivate4geom',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @graphicsItem.GET
  def _getGraphicsItem(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem *
    QGraphicsLayoutItemPrivate::graphicsItem'.
    """
    #  reads the data member QGraphicsItem *
    #      QGraphicsLayoutItemPrivate::graphicsItem
    address = self.uglySide.call(
        'ritual_get_26QGraphicsLayoutItemPrivate12graphicsItem',
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  def parentItem(self) -> Optional[QGraphicsItem]:
    """
    Calls Qt's 'QGraphicsItem *QGraphicsLayoutItemPrivate::parentItem()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitemprivate.html#parentItem

    Returns
    -------

    Optional[QGraphicsItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsItem *QGraphicsLayoutItemPrivate::parentItem() const
    address = self.uglySide.call(
        'ritual_ZNK26QGraphicsLayoutItemPrivate10parentItemEv',
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  def hasHeightForWidth(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsLayoutItemPrivate::hasHeightForWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitemprivate.html#hasHeightForWidth
    """
    #  bool QGraphicsLayoutItemPrivate::hasHeightForWidth() const
    return self.uglySide.call(
        'ritual_ZNK26QGraphicsLayoutItemPrivate17hasHeightForWidthEv',
    )

  def hasWidthForHeight(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsLayoutItemPrivate::hasWidthForHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitemprivate.html#hasWidthForHeight
    """
    #  bool QGraphicsLayoutItemPrivate::hasWidthForHeight() const
    return self.uglySide.call(
        'ritual_ZNK26QGraphicsLayoutItemPrivate17hasWidthForHeightEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sizePolicy.SET
  def _setSizePolicy(self, value: QSizePolicy) -> None:
    """
    Writes Qt's data member 'QSizePolicy
    QGraphicsLayoutItemPrivate::sizePolicy'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSizePolicy
    if not isinstance(value, QSizePolicy):
      raise TypeException('sizePolicy', value, QSizePolicy)
    #  writes the data member QSizePolicy
    #      QGraphicsLayoutItemPrivate::sizePolicy
    self.uglySide.call(
        'ritual_set_26QGraphicsLayoutItemPrivate10sizePolicy',
        self._valueOf(value),
    )

  @parent.SET
  def _setParent(self, value: QGraphicsLayoutItem) -> None:
    """
    Writes Qt's data member 'QGraphicsLayoutItem *
    QGraphicsLayoutItemPrivate::parent'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGraphicsLayoutItem
    if not isinstance(value, (QGraphicsLayoutItem, NoneType)):
      raise TypeException('parent', value, QGraphicsLayoutItem, NoneType)
    #  writes the data member QGraphicsLayoutItem *
    #      QGraphicsLayoutItemPrivate::parent
    self.uglySide.call(
        'ritual_set_26QGraphicsLayoutItemPrivate6parent',
        self._addressOf(value, 'QGraphicsLayoutItem'),
    )

  @userSizeHints.SET
  def _setUserSizeHints(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF *
    QGraphicsLayoutItemPrivate::userSizeHints'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, (QSizeF, NoneType)):
      raise TypeException('userSizeHints', value, QSizeF, NoneType)
    #  writes the data member QSizeF *
    #      QGraphicsLayoutItemPrivate::userSizeHints
    self.uglySide.call(
        'ritual_set_26QGraphicsLayoutItemPrivate13userSizeHints',
        self._addressOf(value),
    )

  @cachedConstraint.SET
  def _setCachedConstraint(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF
    QGraphicsLayoutItemPrivate::cachedConstraint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('cachedConstraint', value, QSizeF)
    #  writes the data member QSizeF
    #      QGraphicsLayoutItemPrivate::cachedConstraint
    self.uglySide.call(
        'ritual_set_26QGraphicsLayoutItemPrivate16cachedConstraint',
        self._valueOf(value),
    )

  @sizeHintCacheDirty.SET
  def _setSizeHintCacheDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsLayoutItemPrivate::sizeHintCacheDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sizeHintCacheDirty', value, int)
    #  writes the data member quint32
    #      QGraphicsLayoutItemPrivate::sizeHintCacheDirty
    self.uglySide.call(
        'ritual_set_26QGraphicsLayoutItemPrivate18sizeHintCacheDirty', value,
    )

  @sizeHintWithConstraintCacheDirty.SET
  def _setSizeHintWithConstraintCacheDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsLayoutItemPrivate::sizeHintWithConstraintCacheDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sizeHintWithConstraintCacheDirty', value, int)
    #  writes the data member quint32
    #      QGraphicsLayoutItemPrivate::sizeHintWithConstraintCacheDirty
    self.uglySide.call(
        'ritual_set_26QGraphicsLayoutItemPrivate32sizeHintWithConstraintCac'
        'heDirty',
        value,
    )

  @isLayout.SET
  def _setIsLayout(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsLayoutItemPrivate::isLayout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isLayout', value, int)
    #  writes the data member quint32 QGraphicsLayoutItemPrivate::isLayout
    self.uglySide.call(
        'ritual_set_26QGraphicsLayoutItemPrivate8isLayout', value,
    )

  @ownedByLayout.SET
  def _setOwnedByLayout(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsLayoutItemPrivate::ownedByLayout'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ownedByLayout', value, int)
    #  writes the data member quint32
    #      QGraphicsLayoutItemPrivate::ownedByLayout
    self.uglySide.call(
        'ritual_set_26QGraphicsLayoutItemPrivate13ownedByLayout', value,
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QGraphicsLayoutItem) -> None:
    """
    Writes Qt's data member 'QGraphicsLayoutItem *
    QGraphicsLayoutItemPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphicsLayoutItem
    if not isinstance(value, (QGraphicsLayoutItem, NoneType)):
      raise TypeException('q_ptr', value, QGraphicsLayoutItem, NoneType)
    #  writes the data member QGraphicsLayoutItem *
    #      QGraphicsLayoutItemPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_26QGraphicsLayoutItemPrivate5q_ptr',
        self._addressOf(value, 'QGraphicsLayoutItem'),
    )

  @geom.SET
  def _setGeom(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QGraphicsLayoutItemPrivate::geom'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('geom', value, QRectF)
    #  writes the data member QRectF QGraphicsLayoutItemPrivate::geom
    self.uglySide.call(
        'ritual_set_26QGraphicsLayoutItemPrivate4geom', self._valueOf(value),
    )

  @graphicsItem.SET
  def _setGraphicsItem(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem *
    QGraphicsLayoutItemPrivate::graphicsItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('graphicsItem', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem *
    #      QGraphicsLayoutItemPrivate::graphicsItem
    self.uglySide.call(
        'ritual_set_26QGraphicsLayoutItemPrivate12graphicsItem',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @overload(Qt.SizeHint, QSizeF)
  def setSize(self, which: Qt.SizeHint, size: QSizeF) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItemPrivate::setSize(Qt::SizeHint which,
    const QSizeF &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitemprivate.html#setSize

    Parameters
    ----------

    which : Qt.SizeHint
      Passed on as its number.

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QGraphicsLayoutItemPrivate::setSize(Qt::SizeHint which, const
    #      QSizeF &size)
    self.uglySide.call(
        'ritual_ZN26QGraphicsLayoutItemPrivate7setSizeEN2Qt8SizeHintERK6QSi'
        'zeF',
        which.value, self._valueOf(size),
    )

  @overload(Qt.SizeHint, SizeComponent, float)
  def setSizeComponent(
      self,
      which: Qt.SizeHint,
      component: SizeComponent,
      value: float,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsLayoutItemPrivate::setSizeComponent(Qt::SizeHint which,
    SizeComponent component, qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitemprivate.html#setSizeComponent

    Parameters
    ----------

    which : Qt.SizeHint
      Passed on as its number.

    component : SizeComponent
      Passed on as its number.

    value : float
      Passed on as it is.
    """
    #  void QGraphicsLayoutItemPrivate::setSizeComponent(Qt::SizeHint which,
    #      SizeComponent component, qreal value)
    self.uglySide.call(
        'ritual_ZN26QGraphicsLayoutItemPrivate16setSizeComponentEN2Qt8SizeH'
        'intENS_13SizeComponentEd',
        which.value, component.value, value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGraphicsLayoutItemPrivate:
    """
    Gives a new QGraphicsLayoutItemPrivate made by Qt's copy constructor: a
    C++ QGraphicsLayoutItemPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QGraphicsLayoutItemPrivate(self)

  def __deepcopy__(self, memo: dict) -> QGraphicsLayoutItemPrivate:
    """As '__copy__': C++ copies a QGraphicsLayoutItemPrivate whole."""
    return QGraphicsLayoutItemPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QGraphicsLayoutItem, bool)
  @overload(NoneType, bool)
  def __init__(
      self,
      parent: Optional[QGraphicsLayoutItem],
      isLayout: bool,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsLayoutItemPrivate::QGraphicsLayoutItemPrivate(
    QGraphicsLayoutItem *parent, bool isLayout)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitemprivate.html

    Parameters
    ----------

    parent : Optional[QGraphicsLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isLayout : bool
      Passed on as it is.
    """
    #  QGraphicsLayoutItemPrivate::QGraphicsLayoutItemPrivate(
    #      QGraphicsLayoutItem *parent, bool isLayout)
    self._noteCreation(QGraphicsLayoutItemPrivate, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN26QGraphicsLayoutItemPrivateC1EP19QGraphicsLayoutItemb',
        self._addressOf(parent, 'QGraphicsLayoutItem'), isLayout,
    ))

  @overload(THIS)
  def __init__(self, other: QGraphicsLayoutItemPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsLayoutItemPrivate::QGraphicsLayoutItemPrivate(const
    QGraphicsLayoutItemPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitemprivate.html

    Parameters
    ----------

    other : QGraphicsLayoutItemPrivate
      Passed on as a value: Qt reads the C++ QGraphicsLayoutItemPrivate,
      which stays Python's own.
    """
    #  QGraphicsLayoutItemPrivate::QGraphicsLayoutItemPrivate(const
    #      QGraphicsLayoutItemPrivate &other)
    self._noteCreation(QGraphicsLayoutItemPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN26QGraphicsLayoutItemPrivateC1ERKS_',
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

  def q_func(self) -> Optional[QGraphicsLayoutItem]:
    """
    Calls Qt's 'QGraphicsLayoutItem *QGraphicsLayoutItemPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitemprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsLayoutItem *QGraphicsLayoutItemPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QGraphicsLayoutItemPrivate6q_funcEv',
    )
    from . import QGraphicsLayoutItem
    return QGraphicsLayoutItem._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItemPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitemprivate.html#init
    """
    #  void QGraphicsLayoutItemPrivate::init()
    self.uglySide.call('ritual_ZN26QGraphicsLayoutItemPrivate4initEv')

  def ensureUserSizeHints(self) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItemPrivate::ensureUserSizeHints()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitemprivate.html
    """
    #  void QGraphicsLayoutItemPrivate::ensureUserSizeHints()
    self.uglySide.call(
        'ritual_ZN26QGraphicsLayoutItemPrivate19ensureUserSizeHintsEv',
    )

  @staticmethod
  def effectiveSizeHints(*__, **_) -> Never:
    """
    Qt's 'QSizeF *QGraphicsLayoutItemPrivate::effectiveSizeHints(const QSizeF
    &constraint) const': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'combineSize'.
    """
    raise NotImplementedError(
        "'QGraphicsLayoutItemPrivate.effectiveSizeHints' has no cute "
        "function yet. Qt's 'QSizeF "
        "*QGraphicsLayoutItemPrivate::effectiveSizeHints(const QSizeF "
        "&constraint) const': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'combineSize'.")
