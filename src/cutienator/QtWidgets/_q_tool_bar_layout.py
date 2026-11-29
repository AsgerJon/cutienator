"""
QToolBarLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qtoolbarlayout_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QToolBarLayout to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import Qt, QList
from . import QLayout, QLayoutItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QRect, QSize
  from ..QtGui import QAction
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAction = WAIT['QAction']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QToolBarLayout(QLayout):
  """
  The cute side of Qt's QToolBarLayout: a plain Python object standing in
  front of one C++ QToolBarLayout.

  It is built on the cute 'QLayout', as Qt's QToolBarLayout is built on Qt's
  QLayout, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QToolBarLayout that has a ritual and that Python can
  call so far, 22 names in all: 'metaObject', 'addItem', 'itemAt', 'takeAt',
  'count', 'isEmpty', 'invalidate', 'expandingDirections', 'setGeometry',
  'minimumSize', 'sizeHint', 'indexOf', 'layoutActions', 'expandedSize',
  'setUsePopupMenu', 'checkUsePopupMenu', 'movable',
  'updateMarginAndSpacing', 'hasExpandFlag', 'updateMacBorderMetrics',
  'setExpanded', 'updateGeomArray'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QToolBarLayout that Python can read are attributes, 13 in all:
  'expanded', 'animating', 'items', 'hint', 'minSize', 'dirty', 'expanding',
  'empty', 'expandFlag', 'geomArray', 'handRect', 'extension', 'popupMenu';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QToolBarLayout::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QToolBarLayout::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QToolBarLayout::~QToolBarLayout()': the destructor: Python never
    removes a C++ QToolBarLayout.

  What has no ritual
  ------------------

  6 of the 31 functions Qt declares: 2 not a gap; 2 leans on 'QToolBarLayout;
  2 leans on 'vtable for QToolBarSeparator', which Qt's source does not mark
  for use from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QToolBarLayout is created at the first use, not by
    'QToolBarLayout(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QToolBarLayout.
  - Qt tells when it has removed the C++ QToolBarLayout. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QToolBarLayout that has no cute function yet,
    '__init__', 'createItem', 'insertAction', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QToolBarLayout'

  #  A C++ QToolBarLayout Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QToolBarLayout'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QToolBarLayout, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  expanded = Field()
  animating = Field()
  items = Field()
  hint = Field()
  minSize = Field()
  dirty = Field()
  expanding = Field()
  empty = Field()
  expandFlag = Field()
  geomArray = Field()
  handRect = Field()
  extension = Field()
  popupMenu = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expanded.GET
  def _getExpanded(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarLayout::expanded'.
    """
    #  reads the data member bool QToolBarLayout::expanded
    return self.uglySide.call('ritual_get_14QToolBarLayout8expanded')

  @animating.GET
  def _getAnimating(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarLayout::animating'.
    """
    #  reads the data member bool QToolBarLayout::animating
    return self.uglySide.call('ritual_get_14QToolBarLayout9animating')

  @items.GET
  def _getItems(self) -> QList[QToolBarItem]:
    """
    Reads Qt's data member 'QList<QToolBarItem *> QToolBarLayout::items' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QToolBarLayout. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QToolBarItem *> QToolBarLayout::items
    address = self.uglySide.call('ritual_get_14QToolBarLayout5items')
    from . import QToolBarItem
    return QList[QToolBarItem]._cuteInside(address, self)

  @hint.GET
  def _getHint(self) -> QSize:
    """
    Reads Qt's data member 'QSize QToolBarLayout::hint' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QToolBarLayout. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QToolBarLayout::hint
    address = self.uglySide.call('ritual_get_14QToolBarLayout4hint')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @minSize.GET
  def _getMinSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QToolBarLayout::minSize' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QToolBarLayout. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QToolBarLayout::minSize
    address = self.uglySide.call('ritual_get_14QToolBarLayout7minSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @dirty.GET
  def _getDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarLayout::dirty'.
    """
    #  reads the data member bool QToolBarLayout::dirty
    return self.uglySide.call('ritual_get_14QToolBarLayout5dirty')

  @expanding.GET
  def _getExpanding(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarLayout::expanding'.
    """
    #  reads the data member bool QToolBarLayout::expanding
    return self.uglySide.call('ritual_get_14QToolBarLayout9expanding')

  @empty.GET
  def _getEmpty(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarLayout::empty'.
    """
    #  reads the data member bool QToolBarLayout::empty
    return self.uglySide.call('ritual_get_14QToolBarLayout5empty')

  @expandFlag.GET
  def _getExpandFlag(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarLayout::expandFlag'.
    """
    #  reads the data member bool QToolBarLayout::expandFlag
    return self.uglySide.call('ritual_get_14QToolBarLayout10expandFlag')

  @geomArray.GET
  def _getGeomArray(self) -> QList[QLayoutStruct]:
    """
    Reads Qt's data member 'QList<QLayoutStruct> QToolBarLayout::geomArray'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QToolBarLayout. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QLayoutStruct> QToolBarLayout::geomArray
    address = self.uglySide.call('ritual_get_14QToolBarLayout9geomArray')
    from . import QLayoutStruct
    return QList[QLayoutStruct]._cuteInside(address, self)

  @handRect.GET
  def _getHandRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QToolBarLayout::handRect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QToolBarLayout. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QToolBarLayout::handRect
    address = self.uglySide.call('ritual_get_14QToolBarLayout8handRect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @extension.GET
  def _getExtension(self) -> Optional[QToolBarExtension]:
    """
    Reads Qt's data member 'QToolBarExtension * QToolBarLayout::extension'.
    """
    #  reads the data member QToolBarExtension * QToolBarLayout::extension
    address = self.uglySide.call('ritual_get_14QToolBarLayout9extension')
    from . import QToolBarExtension
    return QToolBarExtension._cuteAt(address)

  @popupMenu.GET
  def _getPopupMenu(self) -> Optional[QMenu]:
    """
    Reads Qt's data member 'QMenu * QToolBarLayout::popupMenu'.
    """
    #  reads the data member QMenu * QToolBarLayout::popupMenu
    address = self.uglySide.call('ritual_get_14QToolBarLayout9popupMenu')
    from . import QMenu
    return QMenu._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QToolBarLayout::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QToolBarLayout::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QToolBarLayout10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(int)
  def itemAt(self, index: int) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem *QToolBarLayout::itemAt(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#itemAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayoutItem *QToolBarLayout::itemAt(int index) const
    ritual = 'ritual_ZNK14QToolBarLayout6itemAtEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QToolBarLayout6itemAtEi'
    address = self.uglySide.call(ritual, index)
    return QLayoutItem._cuteAt(address)

  def count(self) -> int:
    """
    Calls Qt's 'int QToolBarLayout::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#count
    """
    #  int QToolBarLayout::count() const
    ritual = 'ritual_ZNK14QToolBarLayout5countEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QToolBarLayout5countEv'
    return self.uglySide.call(ritual)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QToolBarLayout::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#isEmpty
    """
    #  bool QToolBarLayout::isEmpty() const
    ritual = 'ritual_ZNK14QToolBarLayout7isEmptyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QToolBarLayout7isEmptyEv'
    return self.uglySide.call(ritual)

  def expandingDirections(self) -> Qt.Orientations:
    """
    Calls Qt's 'Qt::Orientations QToolBarLayout::expandingDirections()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbarlayout.html#expandingDirections

    Returns
    -------

    Qt.Orientations
      The value standing for the combination Qt gave back.
    """
    #  Qt::Orientations QToolBarLayout::expandingDirections() const
    ritual = 'ritual_ZNK14QToolBarLayout19expandingDirectionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QToolBarLayout19expandingDirectionsEv'
    return Qt.Orientations(self.uglySide.call(ritual))

  def minimumSize(self) -> QSize:
    """
    Calls Qt's 'QSize QToolBarLayout::minimumSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#minimumSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QToolBarLayout::minimumSize() const
    ritual = 'ritual_ZNK14QToolBarLayout11minimumSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QToolBarLayout11minimumSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QToolBarLayout::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QToolBarLayout::sizeHint() const
    ritual = 'ritual_ZNK14QToolBarLayout8sizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QToolBarLayout8sizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QAction)
  @overload(NoneType)
  def indexOf(self, action: Optional[QAction]) -> int:
    """
    Calls Qt's 'int QToolBarLayout::indexOf(const QAction *action) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#indexOf

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QToolBarLayout::indexOf(const QAction *action) const
    return self.uglySide.call(
        'ritual_ZNK14QToolBarLayout7indexOfEPK7QAction',
        self._addressOf(action),
    )

  @overload(QSize)
  def expandedSize(self, size: QSize) -> QSize:
    """
    Calls Qt's 'QSize QToolBarLayout::expandedSize(const QSize &size) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#expandedSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QToolBarLayout::expandedSize(const QSize &size) const
    address = self.uglySide.call(
        'ritual_ZNK14QToolBarLayout12expandedSizeERK5QSize',
        self._valueOf(size),
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def movable(self) -> bool:
    """
    Calls Qt's 'bool QToolBarLayout::movable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#movable
    """
    #  bool QToolBarLayout::movable() const
    return self.uglySide.call('ritual_ZNK14QToolBarLayout7movableEv')

  def hasExpandFlag(self) -> bool:
    """
    Calls Qt's 'bool QToolBarLayout::hasExpandFlag() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#hasExpandFlag
    """
    #  bool QToolBarLayout::hasExpandFlag() const
    return self.uglySide.call('ritual_ZNK14QToolBarLayout13hasExpandFlagEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expanded.SET
  def _setExpanded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarLayout::expanded'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('expanded', value, bool)
    #  writes the data member bool QToolBarLayout::expanded
    self.uglySide.call('ritual_set_14QToolBarLayout8expanded', value)

  @animating.SET
  def _setAnimating(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarLayout::animating'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('animating', value, bool)
    #  writes the data member bool QToolBarLayout::animating
    self.uglySide.call('ritual_set_14QToolBarLayout9animating', value)

  @items.SET
  def _setItems(self, value: QList[QToolBarItem]) -> None:
    """
    Writes Qt's data member 'QList<QToolBarItem *> QToolBarLayout::items'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QToolBarItem
    if isinstance(value, (list, tuple)):
      value = QList[QToolBarItem](value)
    if not isinstance(value, QList[QToolBarItem]):
      raise TypeException('items', value, QList[QToolBarItem])
    #  writes the data member QList<QToolBarItem *> QToolBarLayout::items
    self.uglySide.call(
        'ritual_set_14QToolBarLayout5items', self._valueOf(value),
    )

  @hint.SET
  def _setHint(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QToolBarLayout::hint'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('hint', value, QSize)
    #  writes the data member QSize QToolBarLayout::hint
    self.uglySide.call(
        'ritual_set_14QToolBarLayout4hint', self._valueOf(value),
    )

  @minSize.SET
  def _setMinSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QToolBarLayout::minSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('minSize', value, QSize)
    #  writes the data member QSize QToolBarLayout::minSize
    self.uglySide.call(
        'ritual_set_14QToolBarLayout7minSize', self._valueOf(value),
    )

  @dirty.SET
  def _setDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarLayout::dirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dirty', value, bool)
    #  writes the data member bool QToolBarLayout::dirty
    self.uglySide.call('ritual_set_14QToolBarLayout5dirty', value)

  @expanding.SET
  def _setExpanding(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarLayout::expanding'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('expanding', value, bool)
    #  writes the data member bool QToolBarLayout::expanding
    self.uglySide.call('ritual_set_14QToolBarLayout9expanding', value)

  @empty.SET
  def _setEmpty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarLayout::empty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('empty', value, bool)
    #  writes the data member bool QToolBarLayout::empty
    self.uglySide.call('ritual_set_14QToolBarLayout5empty', value)

  @expandFlag.SET
  def _setExpandFlag(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarLayout::expandFlag'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('expandFlag', value, bool)
    #  writes the data member bool QToolBarLayout::expandFlag
    self.uglySide.call('ritual_set_14QToolBarLayout10expandFlag', value)

  @geomArray.SET
  def _setGeomArray(self, value: QList[QLayoutStruct]) -> None:
    """
    Writes Qt's data member 'QList<QLayoutStruct> QToolBarLayout::geomArray'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLayoutStruct
    if isinstance(value, (list, tuple)):
      value = QList[QLayoutStruct](value)
    if not isinstance(value, QList[QLayoutStruct]):
      raise TypeException('geomArray', value, QList[QLayoutStruct])
    #  writes the data member QList<QLayoutStruct> QToolBarLayout::geomArray
    self.uglySide.call(
        'ritual_set_14QToolBarLayout9geomArray', self._valueOf(value),
    )

  @handRect.SET
  def _setHandRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QToolBarLayout::handRect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('handRect', value, QRect)
    #  writes the data member QRect QToolBarLayout::handRect
    self.uglySide.call(
        'ritual_set_14QToolBarLayout8handRect', self._valueOf(value),
    )

  @extension.SET
  def _setExtension(self, value: QToolBarExtension) -> None:
    """
    Writes Qt's data member 'QToolBarExtension * QToolBarLayout::extension'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QToolBarExtension
    if not isinstance(value, (QToolBarExtension, NoneType)):
      raise TypeException('extension', value, QToolBarExtension, NoneType)
    #  writes the data member QToolBarExtension * QToolBarLayout::extension
    self.uglySide.call(
        'ritual_set_14QToolBarLayout9extension', self._addressOf(value),
    )

  @popupMenu.SET
  def _setPopupMenu(self, value: QMenu) -> None:
    """
    Writes Qt's data member 'QMenu * QToolBarLayout::popupMenu'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QMenu
    if not isinstance(value, (QMenu, NoneType)):
      raise TypeException('popupMenu', value, QMenu, NoneType)
    #  writes the data member QMenu * QToolBarLayout::popupMenu
    self.uglySide.call(
        'ritual_set_14QToolBarLayout9popupMenu', self._addressOf(value),
    )

  @overload(QRect)
  def setGeometry(self, r: QRect) -> None:
    """
    Calls Qt's 'void QToolBarLayout::setGeometry(const QRect &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#setGeometry

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QToolBarLayout::setGeometry(const QRect &r)
    ritual = 'ritual_ZN14QToolBarLayout11setGeometryERK5QRect'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QToolBarLayout11setGeometryERK5QRect'
    self.uglySide.call(ritual, self._valueOf(r))

  @overload(bool)
  def setUsePopupMenu(self, set: bool) -> None:
    """
    Calls Qt's 'void QToolBarLayout::setUsePopupMenu(bool set)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbarlayout.html#setUsePopupMenu

    Parameters
    ----------

    set : bool
      Passed on as it is.
    """
    #  void QToolBarLayout::setUsePopupMenu(bool set)
    self.uglySide.call('ritual_ZN14QToolBarLayout15setUsePopupMenuEb', set)

  @overload(bool)
  def setExpanded(self, b: bool) -> None:
    """
    Calls Qt's 'void QToolBarLayout::setExpanded(bool b)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#setExpanded

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QToolBarLayout::setExpanded(bool b)
    self.uglySide.call('ritual_ZN14QToolBarLayout11setExpandedEb', b)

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
    Qt's 'QToolBarLayout::QToolBarLayout(QWidget *parent)': leans on
    'QToolBarLayout::qt_metacall(QMetaObject::Call, int, void**)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QToolBarLayout.__init__' has no cute function yet. Qt's "
        "'QToolBarLayout::QToolBarLayout(QWidget *parent)': leans on "
        "'QToolBarLayout::qt_metacall(QMetaObject::Call, int, void**)', "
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

  @overload(QLayoutItem)
  @overload(NoneType)
  def addItem(self, item: Optional[QLayoutItem]) -> None:
    """
    Calls Qt's 'void QToolBarLayout::addItem(QLayoutItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#addItem

    Parameters
    ----------

    item : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QToolBarLayout::addItem(QLayoutItem *item)
    ritual = 'ritual_ZN14QToolBarLayout7addItemEP11QLayoutItem'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QToolBarLayout7addItemEP11QLayoutItem'
    self.uglySide.call(ritual, self._addressOf(item, 'QLayoutItem'))

  @overload(int)
  def takeAt(self, index: int) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem *QToolBarLayout::takeAt(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#takeAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayoutItem *QToolBarLayout::takeAt(int index)
    ritual = 'ritual_ZN14QToolBarLayout6takeAtEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QToolBarLayout6takeAtEi'
    address = self.uglySide.call(ritual, index)
    return QLayoutItem._cuteAt(address)

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QToolBarLayout::invalidate()'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#invalidate
    """
    #  void QToolBarLayout::invalidate()
    ritual = 'ritual_ZN14QToolBarLayout10invalidateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QToolBarLayout10invalidateEv'
    self.uglySide.call(ritual)

  @overload(QSize)
  def layoutActions(self, size: QSize) -> bool:
    """
    Calls Qt's 'bool QToolBarLayout::layoutActions(const QSize &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarlayout.html#layoutActions

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  bool QToolBarLayout::layoutActions(const QSize &size)
    return self.uglySide.call(
        'ritual_ZN14QToolBarLayout13layoutActionsERK5QSize',
        self._valueOf(size),
    )

  def checkUsePopupMenu(self) -> None:
    """
    Calls Qt's 'void QToolBarLayout::checkUsePopupMenu()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbarlayout.html#checkUsePopupMenu
    """
    #  void QToolBarLayout::checkUsePopupMenu()
    self.uglySide.call('ritual_ZN14QToolBarLayout17checkUsePopupMenuEv')

  def updateMarginAndSpacing(self) -> None:
    """
    Calls Qt's 'void QToolBarLayout::updateMarginAndSpacing()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbarlayout.html#updateMarginAndSpacing
    """
    #  void QToolBarLayout::updateMarginAndSpacing()
    self.uglySide.call('ritual_ZN14QToolBarLayout22updateMarginAndSpacingEv')

  def updateMacBorderMetrics(self) -> None:
    """
    Calls Qt's 'void QToolBarLayout::updateMacBorderMetrics()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbarlayout.html#updateMacBorderMetrics
    """
    #  void QToolBarLayout::updateMacBorderMetrics()
    self.uglySide.call('ritual_ZN14QToolBarLayout22updateMacBorderMetricsEv')

  def updateGeomArray(self) -> None:
    """
    Calls Qt's 'void QToolBarLayout::updateGeomArray() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbarlayout.html#updateGeomArray
    """
    #  void QToolBarLayout::updateGeomArray() const
    self.uglySide.call('ritual_ZNK14QToolBarLayout15updateGeomArrayEv')

  @staticmethod
  def createItem(*__, **_) -> Never:
    """
    Qt's 'QToolBarItem *QToolBarLayout::createItem(QAction *action)': leans
    on 'vtable for QToolBarSeparator', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QToolBarLayout.createItem' has no cute function yet. Qt's "
        "'QToolBarItem *QToolBarLayout::createItem(QAction *action)': leans "
        "on 'vtable for QToolBarSeparator', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def insertAction(*__, **_) -> Never:
    """
    Qt's 'void QToolBarLayout::insertAction(int index, QAction *action)':
    leans on 'vtable for QToolBarSeparator', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QToolBarLayout.insertAction' has no cute function yet. Qt's 'void "
        "QToolBarLayout::insertAction(int index, QAction *action)': leans "
        "on 'vtable for QToolBarSeparator', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")
