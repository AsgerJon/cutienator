"""
QSpacerItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qlayoutitem.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QLayoutItem, QSizePolicy

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect, QSize
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']


class QSpacerItem(QLayoutItem):
  """
  The cute side of Qt's QSpacerItem: a plain Python object standing in front
  of one C++ QSpacerItem.

  It is built on the cute 'QLayoutItem', as Qt's QSpacerItem is built on Qt's
  QLayoutItem, and has everything that class has.

  C++ hands a QSpacerItem around as a copy, so every C++ QSpacerItem behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSpacerItem that has a ritual and that Python can
  call so far, 10 names in all: 'changeSize', 'sizeHint', 'minimumSize',
  'maximumSize', 'expandingDirections', 'isEmpty', 'setGeometry', 'geometry',
  'spacerItem', 'sizePolicy'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QSpacerItem that Python can read are
  attributes, 4 in all: 'width', 'height', 'sizeP', 'rect'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSpacerItem::~QSpacerItem()': the destructor: Python removes its
    C++ QSpacerItem by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSpacerItem is created at the first use, not by
    'QSpacerItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSpacerItem back gives a copy the ritual made for
    Python, in a new cute QSpacerItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSpacerItem'

  #  A C++ QSpacerItem Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSpacerItem'

  #  Qt's '~QSpacerItem()'. Naming it makes this a value class: Python owns
  #  every C++ QSpacerItem behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QSpacerItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSpacerItem, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  width = Field()
  height = Field()
  sizeP = Field()
  rect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'int QSpacerItem::width'.
    """
    #  reads the data member int QSpacerItem::width
    return self.uglySide.call('ritual_get_11QSpacerItem5width')

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'int QSpacerItem::height'.
    """
    #  reads the data member int QSpacerItem::height
    return self.uglySide.call('ritual_get_11QSpacerItem6height')

  @sizeP.GET
  def _getSizeP(self) -> QSizePolicy:
    """
    Reads Qt's data member 'QSizePolicy QSpacerItem::sizeP' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSpacerItem. It keeps this object alive while it is held.
    """
    #  reads the data member QSizePolicy QSpacerItem::sizeP
    address = self.uglySide.call('ritual_get_11QSpacerItem5sizeP')
    return QSizePolicy._cuteInside(address, self)

  @rect.GET
  def _getRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QSpacerItem::rect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSpacerItem. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QSpacerItem::rect
    address = self.uglySide.call('ritual_get_11QSpacerItem4rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QSpacerItem::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qspaceritem.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSpacerItem::sizeHint() const
    ritual = 'ritual_ZNK11QSpacerItem8sizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSpacerItem8sizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def minimumSize(self) -> QSize:
    """
    Calls Qt's 'QSize QSpacerItem::minimumSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qspaceritem.html#minimumSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSpacerItem::minimumSize() const
    ritual = 'ritual_ZNK11QSpacerItem11minimumSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSpacerItem11minimumSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def maximumSize(self) -> QSize:
    """
    Calls Qt's 'QSize QSpacerItem::maximumSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qspaceritem.html#maximumSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSpacerItem::maximumSize() const
    ritual = 'ritual_ZNK11QSpacerItem11maximumSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSpacerItem11maximumSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def expandingDirections(self) -> Qt.Orientations:
    """
    Calls Qt's 'Qt::Orientations QSpacerItem::expandingDirections() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qspaceritem.html#expandingDirections

    Returns
    -------

    Qt.Orientations
      The value standing for the combination Qt gave back.
    """
    #  Qt::Orientations QSpacerItem::expandingDirections() const
    ritual = 'ritual_ZNK11QSpacerItem19expandingDirectionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSpacerItem19expandingDirectionsEv'
    return Qt.Orientations(self.uglySide.call(ritual))

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QSpacerItem::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qspaceritem.html#isEmpty
    """
    #  bool QSpacerItem::isEmpty() const
    ritual = 'ritual_ZNK11QSpacerItem7isEmptyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSpacerItem7isEmptyEv'
    return self.uglySide.call(ritual)

  def geometry(self) -> QRect:
    """
    Calls Qt's 'QRect QSpacerItem::geometry() const'.

    Qt's own words: https://doc.qt.io/qt-6/qspaceritem.html#geometry

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QSpacerItem::geometry() const
    ritual = 'ritual_ZNK11QSpacerItem8geometryEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSpacerItem8geometryEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def sizePolicy(self) -> QSizePolicy:
    """
    Calls Qt's 'QSizePolicy QSpacerItem::sizePolicy() const'.

    Qt's own words: https://doc.qt.io/qt-6/qspaceritem.html#sizePolicy

    Returns
    -------

    QSizePolicy
      A new cute QSizePolicy around the copy Qt gave back. Python owns it.
    """
    #  QSizePolicy QSpacerItem::sizePolicy() const
    address = self.uglySide.call('ritual_ZNK11QSpacerItem10sizePolicyEv')
    return QSizePolicy._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSpacerItem::width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member int QSpacerItem::width
    self.uglySide.call('ritual_set_11QSpacerItem5width', value)

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSpacerItem::height'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member int QSpacerItem::height
    self.uglySide.call('ritual_set_11QSpacerItem6height', value)

  @sizeP.SET
  def _setSizeP(self, value: QSizePolicy) -> None:
    """
    Writes Qt's data member 'QSizePolicy QSpacerItem::sizeP'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSizePolicy):
      raise TypeException('sizeP', value, QSizePolicy)
    #  writes the data member QSizePolicy QSpacerItem::sizeP
    self.uglySide.call(
        'ritual_set_11QSpacerItem5sizeP', self._valueOf(value),
    )

  @rect.SET
  def _setRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QSpacerItem::rect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rect', value, QRect)
    #  writes the data member QRect QSpacerItem::rect
    self.uglySide.call('ritual_set_11QSpacerItem4rect', self._valueOf(value))

  @overload(QRect)
  def setGeometry(self, r: QRect) -> None:
    """
    Calls Qt's 'void QSpacerItem::setGeometry(const QRect &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qspaceritem.html#setGeometry

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QSpacerItem::setGeometry(const QRect &a0)
    ritual = 'ritual_ZN11QSpacerItem11setGeometryERK5QRect'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSpacerItem11setGeometryERK5QRect'
    self.uglySide.call(ritual, self._valueOf(r))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSpacerItem:
    """
    Gives a new QSpacerItem made by Qt's copy constructor: a C++ QSpacerItem
    of its own, which Python owns, holding what this one holds.
    """
    return QSpacerItem(self)

  def __deepcopy__(self, memo: dict) -> QSpacerItem:
    """As '__copy__': C++ copies a QSpacerItem whole."""
    return QSpacerItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, int)
  @overload(int, int, QSizePolicy.Policy)
  @overload(int, int, QSizePolicy.Policy, QSizePolicy.Policy)
  def __init__(
      self,
      w: int,
      h: int,
      hData: QSizePolicy.Policy = QSizePolicy.Policy.Minimum,
      vData: QSizePolicy.Policy = QSizePolicy.Policy.Minimum,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSpacerItem::QSpacerItem(int w, int h,
    QSizePolicy::Policy hData, QSizePolicy::Policy vData)', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qspaceritem.html#QSpacerItem

    Parameters
    ----------

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    hData : QSizePolicy.Policy
      Passed on as its number. May be left out, as in Qt: it is then
      QSizePolicy.Policy.Minimum.

    vData : QSizePolicy.Policy
      Passed on as its number. May be left out, as in Qt: it is then
      QSizePolicy.Policy.Minimum.
    """
    #  QSpacerItem::QSpacerItem(int w, int h, QSizePolicy::Policy hData,
    #      QSizePolicy::Policy vData)
    self._noteCreation(QSpacerItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QSpacerItemC1EiiN11QSizePolicy6PolicyES1_',
        w, h, hData.value, vData.value,
    ))

  @overload(THIS)
  def __init__(self, other: QSpacerItem) -> None:
    """
    Notes what was given, for Qt's 'QSpacerItem::QSpacerItem(const
    QSpacerItem &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qspaceritem.html#QSpacerItem

    Parameters
    ----------

    other : QSpacerItem
      Passed on as a value: Qt reads the C++ QSpacerItem, which stays
      Python's own.
    """
    #  QSpacerItem::QSpacerItem(const QSpacerItem &other)
    self._noteCreation(QSpacerItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QSpacerItemC1ERKS_', self._valueOf(other),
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

  @overload(int, int)
  @overload(int, int, QSizePolicy.Policy)
  @overload(int, int, QSizePolicy.Policy, QSizePolicy.Policy)
  def changeSize(
      self,
      w: int,
      h: int,
      hData: QSizePolicy.Policy = QSizePolicy.Policy.Minimum,
      vData: QSizePolicy.Policy = QSizePolicy.Policy.Minimum,
  ) -> None:
    """
    Calls Qt's 'void QSpacerItem::changeSize(int w, int h,
    QSizePolicy::Policy hData, QSizePolicy::Policy vData)'.

    Qt's own words: https://doc.qt.io/qt-6/qspaceritem.html#changeSize

    Parameters
    ----------

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    hData : QSizePolicy.Policy
      Passed on as its number. May be left out, as in Qt: it is then
      QSizePolicy.Policy.Minimum.

    vData : QSizePolicy.Policy
      Passed on as its number. May be left out, as in Qt: it is then
      QSizePolicy.Policy.Minimum.
    """
    #  void QSpacerItem::changeSize(int w, int h, QSizePolicy::Policy hData,
    #      QSizePolicy::Policy vData)
    self.uglySide.call(
        'ritual_ZN11QSpacerItem10changeSizeEiiN11QSizePolicy6PolicyES1_',
        w, h, hData.value, vData.value,
    )

  def spacerItem(self) -> Optional[QSpacerItem]:
    """
    Calls Qt's 'QSpacerItem *QSpacerItem::spacerItem()'.

    Qt's own words: https://doc.qt.io/qt-6/qspaceritem.html#spacerItem

    Returns
    -------

    Optional[QSpacerItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSpacerItem *QSpacerItem::spacerItem()
    ritual = 'ritual_ZN11QSpacerItem10spacerItemEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSpacerItem10spacerItemEv'
    address = self.uglySide.call(ritual)
    return QSpacerItem._cuteAt(address)
