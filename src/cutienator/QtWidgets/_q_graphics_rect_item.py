"""
QGraphicsRectItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qgraphicsitem.h, Qt 6.12.0. Changes made here are lost, save
#  'ItemType', written by hand on 2026-12-13, and '__init__', written by hand
#  on 2026-12-20, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from . import QAbstractGraphicsShapeItem, QGraphicsItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRectF, QVariant
  from ..QtGui import QPainter, QPainterPath
  from . import QStyleOptionGraphicsItem, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QStyleOptionGraphicsItem = WAIT['QStyleOptionGraphicsItem']
  QVariant = WAIT['QVariant']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsRectItem(QAbstractGraphicsShapeItem):
  """
  The cute side of Qt's QGraphicsRectItem: a plain Python object standing in
  front of one C++ QGraphicsRectItem.

  It is built on the cute 'QAbstractGraphicsShapeItem', as Qt's
  QGraphicsRectItem is built on Qt's QAbstractGraphicsShapeItem, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsRectItem that has a ritual and that Python
  can call so far, 12 names in all: 'rect', 'setRect', 'boundingRect',
  'shape', 'contains', 'paint', 'isObscuredBy', 'opaqueArea', 'type',
  'supportsExtension', 'setExtension', 'extension'. It can be made from
  Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGraphicsRectItem::~QGraphicsRectItem()': the destructor: Python
    never removes a C++ QGraphicsRectItem.

  What has no ritual
  ------------------

  4 of the 21 functions Qt declares: 2 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QGraphicsRectItem is created at the first use, not by
    'QGraphicsRectItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsRectItem.
  """

  #  The enum Qt writes inside QGraphicsRectItem without a name of its own,
  #  with 'Type = 3'. The name 'ItemType' is cutienator's, not Qt's. C++ has
  #  no name for this enum: its name is a name of QGraphicsRectItem alone,
  #  'QGraphicsRectItem::Type'. PySide6 has no class for it either: where it
  #  has such a name at all, as 'QGraphicsItem.UserType', it is a plain
  #  number. Here a name of an enum is never a plain number, so the enum has
  #  a class as every other, and a class needs a name (decided 2026-12-13).
  #  'ItemType' is what Qt itself calls the same names in QListWidgetItem,
  #  QTreeWidgetItem and QTableWidgetItem, 'enum ItemType { Type = 0,
  #  UserType = 1000 };'. As for every enum, 'QGraphicsRectItem.Type' is
  #  'QGraphicsRectItem.ItemType.Type', the very same member; Qt's
  #  documentation and C++ write only the first. The class statement says
  #  'invented=True', and 'QGraphicsRectItem.ItemType.isInvented()' gives
  #  True; see ShortNameMeta. Written by hand on 2026-12-13; see
  #  bin/dev_tooling/by_hand.txt.
  class ItemType(CuteNum, invented=True):
    """
    The enum Qt writes in QGraphicsRectItem without a name, with the one name
    Qt gives in it. The name 'ItemType' is cutienator's own, not Qt's, and no
    documentation of Qt has it; the comment over this class says why. As for
    every enum, 'QGraphicsRectItem.Type' is
    'QGraphicsRectItem.ItemType.Type', the very same member.
    """

    Type = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsRectItem'

  #  A C++ QGraphicsRectItem Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsRectItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def rect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGraphicsRectItem::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsrectitem.html#rect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGraphicsRectItem::rect() const
    address = self.uglySide.call('ritual_ZNK17QGraphicsRectItem4rectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def boundingRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGraphicsRectItem::boundingRect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsrectitem.html#boundingRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGraphicsRectItem::boundingRect() const
    ritual = 'ritual_ZNK17QGraphicsRectItem12boundingRectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QGraphicsRectItem12boundingRectEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def shape(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QGraphicsRectItem::shape() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsrectitem.html#shape

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QGraphicsRectItem::shape() const
    ritual = 'ritual_ZNK17QGraphicsRectItem5shapeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QGraphicsRectItem5shapeEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  @overload(QPointF)
  def contains(self, point: QPointF) -> bool:
    """
    Calls Qt's 'bool QGraphicsRectItem::contains(const QPointF &point)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsrectitem.html#contains

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QGraphicsRectItem::contains(const QPointF &point) const
    ritual = 'ritual_ZNK17QGraphicsRectItem8containsERK7QPointF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QGraphicsRectItem8containsERK7QPointF'
    return self.uglySide.call(ritual, self._valueOf(point))

  @overload(QGraphicsItem)
  @overload(NoneType)
  def isObscuredBy(self, item: Optional[QGraphicsItem]) -> bool:
    """
    Calls Qt's 'bool QGraphicsRectItem::isObscuredBy(const QGraphicsItem
    *item) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsrectitem.html#isObscuredBy

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGraphicsRectItem::isObscuredBy(const QGraphicsItem *item) const
    ritual = 'ritual_ZNK17QGraphicsRectItem12isObscuredByEPK13QGraphicsItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK17QGraphicsRectItem12isObscuredByEPK13QGraphicsIte'
          'm')
    return self.uglySide.call(ritual, self._addressOf(item, 'QGraphicsItem'))

  def opaqueArea(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QGraphicsRectItem::opaqueArea() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsrectitem.html#opaqueArea

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QGraphicsRectItem::opaqueArea() const
    ritual = 'ritual_ZNK17QGraphicsRectItem10opaqueAreaEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QGraphicsRectItem10opaqueAreaEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  def type(self) -> int:
    """
    Calls Qt's 'int QGraphicsRectItem::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsrectitem.html#type
    """
    #  int QGraphicsRectItem::type() const
    ritual = 'ritual_ZNK17QGraphicsRectItem4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QGraphicsRectItem4typeEv'
    return self.uglySide.call(ritual)

  @overload(QGraphicsItem.Extension)
  def supportsExtension(self, extension: QGraphicsItem.Extension) -> bool:
    """
    Calls Qt's 'bool QGraphicsRectItem::supportsExtension(Extension
    extension) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsrectitem.html#supportsExtension

    Parameters
    ----------

    extension : QGraphicsItem.Extension
      Passed on as its number.
    """
    #  bool QGraphicsRectItem::supportsExtension(Extension extension) const
    ritual = (
        'ritual_ZNK17QGraphicsRectItem17supportsExtensionEN13QGraphicsItem9'
        'ExtensionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK17QGraphicsRectItem17supportsExtensionEN13QGraphic'
          'sItem9ExtensionE')
    return self.uglySide.call(ritual, extension.value)

  @overload(QVariant)
  def extension(self, variant: QVariant) -> QVariant:
    """
    Calls Qt's 'QVariant QGraphicsRectItem::extension(const QVariant
    &variant) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsrectitem.html#extension

    Parameters
    ----------

    variant : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QGraphicsRectItem::extension(const QVariant &variant) const
    ritual = 'ritual_ZNK17QGraphicsRectItem9extensionERK8QVariant'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QGraphicsRectItem9extensionERK8QVariant'
    address = self.uglySide.call(ritual, self._valueOf(variant))
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRectF)
  def setRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QGraphicsRectItem::setRect(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsrectitem.html#setRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QGraphicsRectItem::setRect(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN17QGraphicsRectItem7setRectERK6QRectF',
        self._valueOf(rect),
    )

  @overload(float, float, float, float)
  def setRect(self, x: float, y: float, w: float, h: float) -> None:
    """
    Calls Qt's 'void QGraphicsRectItem::setRect(qreal x, qreal y, qreal w,
    qreal h)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsrectitem.html#setRect

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.
    """
    #  void QGraphicsRectItem::setRect(qreal x, qreal y, qreal w, qreal h)
    self.uglySide.call(
        'ritual_ZN17QGraphicsRectItem7setRectEdddd', x, y, w, h,
    )

  @overload(QGraphicsItem.Extension, QVariant)
  def setExtension(
      self,
      extension: QGraphicsItem.Extension,
      variant: QVariant,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsRectItem::setExtension(Extension extension,
    const QVariant &variant)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsrectitem.html#setExtension

    Parameters
    ----------

    extension : QGraphicsItem.Extension
      Passed on as its number.

    variant : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QGraphicsRectItem::setExtension(Extension extension, const
    #      QVariant &variant)
    ritual = (
        'ritual_ZN17QGraphicsRectItem12setExtensionEN13QGraphicsItem9Extens'
        'ionERK8QVariant')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QGraphicsRectItem12setExtensionEN13QGraphicsItem9'
          'ExtensionERK8QVariant')
    self.uglySide.call(ritual, extension.value, self._valueOf(variant))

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
  @overload(QGraphicsItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QGraphicsItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsRectItem::QGraphicsRectItem(QGraphicsItem *parent)', which is
    called at the first use.

    Written by hand on 2026-12-20: where 'parent' is not None, the C++
    object is made at once, as in C++, and the parent holds it from then
    on and removes it with itself: Python leaves it to Qt ('Ugly.disown')
    and never removes it (the ledger's P65).

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsrectitem.html#QGraphicsRectItem

    Parameters
    ----------

    parent : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QGraphicsRectItem::QGraphicsRectItem(QGraphicsItem *parent)
    self._noteCreation(QGraphicsRectItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QGraphicsRectItemC1EP13QGraphicsItem',
        self._addressOf(parent, 'QGraphicsItem'),
    ))
    if parent is not None:
      #  Made at once: Qt's parent holds it from now on, and removes it
      #  with itself (the ledger's P65).
      self._getUglySide()
      self.uglySide.disown()

  @overload(QRectF)
  @overload(QRectF, QGraphicsItem)
  @overload(QRectF, NoneType)
  def __init__(
      self,
      rect: QRectF,
      parent: Optional[QGraphicsItem] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsRectItem::QGraphicsRectItem(const QRectF &rect, QGraphicsItem
    *parent)', which is called at the first use.

    Written by hand on 2026-12-20: where 'parent' is not None, the C++
    object is made at once, as in C++, and the parent holds it from then
    on and removes it with itself: Python leaves it to Qt ('Ugly.disown')
    and never removes it (the ledger's P65).

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsrectitem.html#QGraphicsRectItem

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    parent : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QGraphicsRectItem::QGraphicsRectItem(const QRectF &rect, QGraphicsItem
    #      *parent)
    self._noteCreation(QGraphicsRectItem, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN17QGraphicsRectItemC1ERK6QRectFP13QGraphicsItem',
        self._valueOf(rect), self._addressOf(parent, 'QGraphicsItem'),
    ))
    if parent is not None:
      #  Made at once: Qt's parent holds it from now on, and removes it
      #  with itself (the ledger's P65).
      self._getUglySide()
      self.uglySide.disown()

  @overload(float, float, float, float)
  @overload(float, float, float, float, QGraphicsItem)
  @overload(float, float, float, float, NoneType)
  def __init__(
      self,
      x: float,
      y: float,
      w: float,
      h: float,
      parent: Optional[QGraphicsItem] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsRectItem::QGraphicsRectItem(qreal x, qreal y, qreal w, qreal h,
    QGraphicsItem *parent)', which is called at the first use.

    Written by hand on 2026-12-20: where 'parent' is not None, the C++
    object is made at once, as in C++, and the parent holds it from then
    on and removes it with itself: Python leaves it to Qt ('Ugly.disown')
    and never removes it (the ledger's P65).

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsrectitem.html#QGraphicsRectItem

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.

    parent : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QGraphicsRectItem::QGraphicsRectItem(qreal x, qreal y, qreal w, qreal
    #      h, QGraphicsItem *parent)
    self._noteCreation(QGraphicsRectItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QGraphicsRectItemC1EddddP13QGraphicsItem',
        x, y, w, h, self._addressOf(parent, 'QGraphicsItem'),
    ))
    if parent is not None:
      #  Made at once: Qt's parent holds it from now on, and removes it
      #  with itself (the ledger's P65).
      self._getUglySide()
      self.uglySide.disown()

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

  @overload(QPainter, QStyleOptionGraphicsItem)
  @overload(QPainter, NoneType)
  @overload(NoneType, QStyleOptionGraphicsItem)
  @overload(NoneType, NoneType)
  @overload(QPainter, QStyleOptionGraphicsItem, QWidget)
  @overload(QPainter, QStyleOptionGraphicsItem, NoneType)
  @overload(QPainter, NoneType, QWidget)
  @overload(QPainter, NoneType, NoneType)
  @overload(NoneType, QStyleOptionGraphicsItem, QWidget)
  @overload(NoneType, QStyleOptionGraphicsItem, NoneType)
  @overload(NoneType, NoneType, QWidget)
  @overload(NoneType, NoneType, NoneType)
  def paint(
      self,
      painter: Optional[QPainter],
      option: Optional[QStyleOptionGraphicsItem],
      widget: Optional[QWidget] = None,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsRectItem::paint(QPainter *painter, const
    QStyleOptionGraphicsItem *option, QWidget *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsrectitem.html#paint

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    option : Optional[QStyleOptionGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QGraphicsRectItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    ritual = (
        'ritual_ZN17QGraphicsRectItem5paintEP8QPainterPK24QStyleOptionGraph'
        'icsItemP7QWidget')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QGraphicsRectItem5paintEP8QPainterPK24QStyleOptio'
          'nGraphicsItemP7QWidget')
    self.uglySide.call(
        ritual,
        self._addressOf(painter), self._addressOf(option),
        self._addressOf(widget),
    )
