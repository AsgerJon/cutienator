"""
QWidgetRepaintManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qwidgetrepaintmanager_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QWidgetRepaintManager to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPoint, QRect
  from ..QtGui import QBackingStore, QPlatformTextureList, QRegion
  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBackingStore = WAIT['QBackingStore']
  QPlatformTextureList = WAIT['QPlatformTextureList']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QRegion = WAIT['QRegion']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWidgetRepaintManager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWidgetRepaintManager: a plain Python object standing
  in front of one C++ QWidgetRepaintManager.

  What exists
  -----------

  Every function of Qt's QWidgetRepaintManager that has a ritual and that
  Python can call so far, 23 names in all: 'backingStore', 'setBackingStore',
  'removeDirtyWidget', 'sync', 'markNeedsFlush', 'addStaticWidget',
  'moveStaticWidgets', 'removeStaticWidget', 'staticContents', 'dirtyRegion',
  'dirtyWidgetList', 'isDirty', 'bltRect', 'updateLists', 'addDirtyWidget',
  'resetWidget', 'addDirtyRenderToTextureWidget', 'sendUpdateRequest',
  'syncAllowed', 'paintAndFlush', 'flush', 'hasStaticContents',
  'updateStaticContentsSize'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QWidgetRepaintManager that Python can
  read are attributes, 12 in all: 'tlw', 'store', 'dirty', 'dirtyWidgets',
  'dirtyRenderToTextureWidgets', 'topLevelNeedsFlush', 'needsFlushWidgets',
  'staticWidgets', 'textureListWatcher', 'updateRequestSent', 'perfTime',
  'perfFrames'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWidgetRepaintManager::~QWidgetRepaintManager()': the destructor:
    Python never removes a C++ QWidgetRepaintManager.
  - Qt's 'writes the data member QPlatformTextureListWatcher *
    QWidgetRepaintManager::textureListWatcher': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  8 of the 36 functions Qt declares: 4 forbidden; 3 not a gap; 1 a template.

  What to expect
  --------------

  - The C++ QWidgetRepaintManager is created at the first use, not by
    'QWidgetRepaintManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWidgetRepaintManager.
  - Each name of Qt's QWidgetRepaintManager that has no cute function yet,
    'markDirty', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QWidgetRepaintManager, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class BufferState(CuteNum):
    """
    The enum 'QWidgetRepaintManager::BufferState' of Qt, with the 2 names Qt
    gives in it.
    """

    BufferValid = Kee[int](0)
    BufferInvalid = Kee[int](1)

  class UpdateTime(CuteNum):
    """
    The enum 'QWidgetRepaintManager::UpdateTime' of Qt, with the 2 names Qt
    gives in it.
    """

    UpdateNow = Kee[int](0)
    UpdateLater = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWidgetRepaintManager'

  #  What C++ makes a QWidgetRepaintManager of, unasked, where a
  #  QWidgetRepaintManager is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QWidgetRepaintManager is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QWidget',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWidgetRepaintManager, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  tlw = Field()
  store = Field()
  dirty = Field()
  dirtyWidgets = Field()
  dirtyRenderToTextureWidgets = Field()
  topLevelNeedsFlush = Field()
  needsFlushWidgets = Field()
  staticWidgets = Field()
  textureListWatcher = Field()
  updateRequestSent = Field()
  perfTime = Field()
  perfFrames = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tlw.GET
  def _getTlw(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget * QWidgetRepaintManager::tlw'.
    """
    #  reads the data member QWidget * QWidgetRepaintManager::tlw
    address = self.uglySide.call('ritual_get_21QWidgetRepaintManager3tlw')
    from . import QWidget
    return QWidget._cuteAt(address)

  @store.GET
  def _getStore(self) -> Optional[QBackingStore]:
    """
    Reads Qt's data member 'QBackingStore * QWidgetRepaintManager::store'.
    """
    #  reads the data member QBackingStore * QWidgetRepaintManager::store
    address = self.uglySide.call('ritual_get_21QWidgetRepaintManager5store')
    from ..QtGui import QBackingStore
    return QBackingStore._cuteAt(address)

  @dirty.GET
  def _getDirty(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QWidgetRepaintManager::dirty' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QWidgetRepaintManager. It keeps this object alive while it
    is held.
    """
    #  reads the data member QRegion QWidgetRepaintManager::dirty
    address = self.uglySide.call('ritual_get_21QWidgetRepaintManager5dirty')
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @dirtyWidgets.GET
  def _getDirtyWidgets(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QList<QWidget *>
    QWidgetRepaintManager::dirtyWidgets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QWidgetRepaintManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QWidget *>
    #      QWidgetRepaintManager::dirtyWidgets
    address = self.uglySide.call(
        'ritual_get_21QWidgetRepaintManager12dirtyWidgets',
    )
    from . import QWidget
    return QList[QWidget]._cuteInside(address, self)

  @dirtyRenderToTextureWidgets.GET
  def _getDirtyRenderToTextureWidgets(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QList<QWidget *>
    QWidgetRepaintManager::dirtyRenderToTextureWidgets' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWidgetRepaintManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QWidget *>
    #      QWidgetRepaintManager::dirtyRenderToTextureWidgets
    address = self.uglySide.call(
        'ritual_get_21QWidgetRepaintManager27dirtyRenderToTextureWidgets',
    )
    from . import QWidget
    return QList[QWidget]._cuteInside(address, self)

  @topLevelNeedsFlush.GET
  def _getTopLevelNeedsFlush(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion
    QWidgetRepaintManager::topLevelNeedsFlush' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QWidgetRepaintManager. It keeps this object alive while it is held.
    """
    #  reads the data member QRegion
    #      QWidgetRepaintManager::topLevelNeedsFlush
    address = self.uglySide.call(
        'ritual_get_21QWidgetRepaintManager18topLevelNeedsFlush',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @needsFlushWidgets.GET
  def _getNeedsFlushWidgets(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QList<QWidget *>
    QWidgetRepaintManager::needsFlushWidgets' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QWidgetRepaintManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QWidget *>
    #      QWidgetRepaintManager::needsFlushWidgets
    address = self.uglySide.call(
        'ritual_get_21QWidgetRepaintManager17needsFlushWidgets',
    )
    from . import QWidget
    return QList[QWidget]._cuteInside(address, self)

  @staticWidgets.GET
  def _getStaticWidgets(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QList<QWidget *>
    QWidgetRepaintManager::staticWidgets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QWidgetRepaintManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QWidget *>
    #      QWidgetRepaintManager::staticWidgets
    address = self.uglySide.call(
        'ritual_get_21QWidgetRepaintManager13staticWidgets',
    )
    from . import QWidget
    return QList[QWidget]._cuteInside(address, self)

  @textureListWatcher.GET
  def _getTextureListWatcher(self) -> Optional[int]:
    """
    Reads Qt's data member 'QPlatformTextureListWatcher *
    QWidgetRepaintManager::textureListWatcher'.
    """
    #  reads the data member QPlatformTextureListWatcher *
    #      QWidgetRepaintManager::textureListWatcher
    return self.uglySide.call(
        'ritual_get_21QWidgetRepaintManager18textureListWatcher',
    )

  @updateRequestSent.GET
  def _getUpdateRequestSent(self) -> bool:
    """
    Reads Qt's data member 'bool QWidgetRepaintManager::updateRequestSent'.
    """
    #  reads the data member bool QWidgetRepaintManager::updateRequestSent
    return self.uglySide.call(
        'ritual_get_21QWidgetRepaintManager17updateRequestSent',
    )

  @perfTime.GET
  def _getPerfTime(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer QWidgetRepaintManager::perfTime' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWidgetRepaintManager. It keeps this object alive
    while it is held.
    """
    #  reads the data member QElapsedTimer QWidgetRepaintManager::perfTime
    address = self.uglySide.call(
        'ritual_get_21QWidgetRepaintManager8perfTime',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @perfFrames.GET
  def _getPerfFrames(self) -> int:
    """
    Reads Qt's data member 'int QWidgetRepaintManager::perfFrames'.
    """
    #  reads the data member int QWidgetRepaintManager::perfFrames
    return self.uglySide.call(
        'ritual_get_21QWidgetRepaintManager10perfFrames',
    )

  def backingStore(self) -> Optional[QBackingStore]:
    """
    Calls Qt's 'QBackingStore *QWidgetRepaintManager::backingStore() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#backingStore

    Returns
    -------

    Optional[QBackingStore]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBackingStore *QWidgetRepaintManager::backingStore() const
    address = self.uglySide.call(
        'ritual_ZNK21QWidgetRepaintManager12backingStoreEv',
    )
    from ..QtGui import QBackingStore
    return QBackingStore._cuteAt(address)

  @overload()
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, QRect)
  @overload(NoneType, QRect)
  def staticContents(
      self,
      widget: Optional[QWidget] = None,
      withinClipRect: Optional[QRect] = None,
  ) -> QRegion:
    """
    Calls Qt's 'QRegion QWidgetRepaintManager::staticContents(QWidget
    *widget, const QRect &withinClipRect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#staticContents

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    withinClipRect : Optional[QRect]
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
      May be left out, as in Qt: a new 'QRect()' is then passed on.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QWidgetRepaintManager::staticContents(QWidget *widget, const
    #      QRect &withinClipRect) const
    if withinClipRect is None:
      from ..QtCore import QRect
      withinClipRect = QRect()
    address = self.uglySide.call(
        'ritual_ZNK21QWidgetRepaintManager14staticContentsEP7QWidgetRK5QRec'
        't',
        self._addressOf(widget), self._valueOf(withinClipRect),
    )
    from ..QtGui import QRegion
    return QRegion._cuteOwning(address)

  def dirtyRegion(self) -> QRegion:
    """
    Calls Qt's 'QRegion QWidgetRepaintManager::dirtyRegion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#dirtyRegion

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QWidgetRepaintManager::dirtyRegion() const
    address = self.uglySide.call(
        'ritual_ZNK21QWidgetRepaintManager11dirtyRegionEv',
    )
    from ..QtGui import QRegion
    return QRegion._cuteOwning(address)

  def dirtyWidgetList(self) -> QList[QWidget]:
    """
    Calls Qt's 'QList<QWidget *> QWidgetRepaintManager::dirtyWidgetList()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#dirtyWidgetList

    Returns
    -------

    QList[QWidget]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QWidget *> QWidgetRepaintManager::dirtyWidgetList() const
    address = self.uglySide.call(
        'ritual_ZNK21QWidgetRepaintManager15dirtyWidgetListEv',
    )
    from . import QWidget
    return QList[QWidget]._cuteOwning(address)

  def isDirty(self) -> bool:
    """
    Calls Qt's 'bool QWidgetRepaintManager::isDirty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#isDirty
    """
    #  bool QWidgetRepaintManager::isDirty() const
    return self.uglySide.call('ritual_ZNK21QWidgetRepaintManager7isDirtyEv')

  def hasStaticContents(self) -> bool:
    """
    Calls Qt's 'bool QWidgetRepaintManager::hasStaticContents() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#hasStaticContents
    """
    #  bool QWidgetRepaintManager::hasStaticContents() const
    return self.uglySide.call(
        'ritual_ZNK21QWidgetRepaintManager17hasStaticContentsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tlw.SET
  def _setTlw(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget * QWidgetRepaintManager::tlw'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('tlw', value, QWidget, NoneType)
    #  writes the data member QWidget * QWidgetRepaintManager::tlw
    self.uglySide.call(
        'ritual_set_21QWidgetRepaintManager3tlw', self._addressOf(value),
    )

  @store.SET
  def _setStore(self, value: QBackingStore) -> None:
    """
    Writes Qt's data member 'QBackingStore * QWidgetRepaintManager::store'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBackingStore
    if not isinstance(value, (QBackingStore, NoneType)):
      raise TypeException('store', value, QBackingStore, NoneType)
    #  writes the data member QBackingStore * QWidgetRepaintManager::store
    self.uglySide.call(
        'ritual_set_21QWidgetRepaintManager5store', self._addressOf(value),
    )

  @dirty.SET
  def _setDirty(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QWidgetRepaintManager::dirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('dirty', value, QRegion)
    #  writes the data member QRegion QWidgetRepaintManager::dirty
    self.uglySide.call(
        'ritual_set_21QWidgetRepaintManager5dirty', self._valueOf(value),
    )

  @dirtyWidgets.SET
  def _setDirtyWidgets(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QList<QWidget *>
    QWidgetRepaintManager::dirtyWidgets'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('dirtyWidgets', value, QList[QWidget])
    #  writes the data member QList<QWidget *>
    #      QWidgetRepaintManager::dirtyWidgets
    self.uglySide.call(
        'ritual_set_21QWidgetRepaintManager12dirtyWidgets',
        self._valueOf(value),
    )

  @dirtyRenderToTextureWidgets.SET
  def _setDirtyRenderToTextureWidgets(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QList<QWidget *>
    QWidgetRepaintManager::dirtyRenderToTextureWidgets'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException(
          'dirtyRenderToTextureWidgets', value, QList[QWidget])
    #  writes the data member QList<QWidget *>
    #      QWidgetRepaintManager::dirtyRenderToTextureWidgets
    self.uglySide.call(
        'ritual_set_21QWidgetRepaintManager27dirtyRenderToTextureWidgets',
        self._valueOf(value),
    )

  @topLevelNeedsFlush.SET
  def _setTopLevelNeedsFlush(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion
    QWidgetRepaintManager::topLevelNeedsFlush'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('topLevelNeedsFlush', value, QRegion)
    #  writes the data member QRegion
    #      QWidgetRepaintManager::topLevelNeedsFlush
    self.uglySide.call(
        'ritual_set_21QWidgetRepaintManager18topLevelNeedsFlush',
        self._valueOf(value),
    )

  @needsFlushWidgets.SET
  def _setNeedsFlushWidgets(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QList<QWidget *>
    QWidgetRepaintManager::needsFlushWidgets'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('needsFlushWidgets', value, QList[QWidget])
    #  writes the data member QList<QWidget *>
    #      QWidgetRepaintManager::needsFlushWidgets
    self.uglySide.call(
        'ritual_set_21QWidgetRepaintManager17needsFlushWidgets',
        self._valueOf(value),
    )

  @staticWidgets.SET
  def _setStaticWidgets(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QList<QWidget *>
    QWidgetRepaintManager::staticWidgets'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('staticWidgets', value, QList[QWidget])
    #  writes the data member QList<QWidget *>
    #      QWidgetRepaintManager::staticWidgets
    self.uglySide.call(
        'ritual_set_21QWidgetRepaintManager13staticWidgets',
        self._valueOf(value),
    )

  @updateRequestSent.SET
  def _setUpdateRequestSent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWidgetRepaintManager::updateRequestSent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updateRequestSent', value, bool)
    #  writes the data member bool QWidgetRepaintManager::updateRequestSent
    self.uglySide.call(
        'ritual_set_21QWidgetRepaintManager17updateRequestSent', value,
    )

  @perfTime.SET
  def _setPerfTime(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer QWidgetRepaintManager::perfTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('perfTime', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QWidgetRepaintManager::perfTime
    self.uglySide.call(
        'ritual_set_21QWidgetRepaintManager8perfTime', self._valueOf(value),
    )

  @perfFrames.SET
  def _setPerfFrames(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWidgetRepaintManager::perfFrames'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('perfFrames', value, int)
    #  writes the data member int QWidgetRepaintManager::perfFrames
    self.uglySide.call(
        'ritual_set_21QWidgetRepaintManager10perfFrames', value,
    )

  @overload(QBackingStore)
  @overload(NoneType)
  def setBackingStore(self, backingStore: Optional[QBackingStore]) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::setBackingStore(QBackingStore
    *backingStore)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#setBackingStore

    Parameters
    ----------

    backingStore : Optional[QBackingStore]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetRepaintManager::setBackingStore(QBackingStore
    #      *backingStore)
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager15setBackingStoreEP13QBackingStore',
        self._addressOf(backingStore),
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

  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, t: Optional[QWidget]) -> None:
    """
    Notes what was given, for Qt's
    'QWidgetRepaintManager::QWidgetRepaintManager(QWidget *t)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#QWidgetRepaintManager

    Parameters
    ----------

    t : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QWidgetRepaintManager::QWidgetRepaintManager(QWidget *t)
    self._noteCreation(QWidgetRepaintManager, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN21QWidgetRepaintManagerC1EP7QWidget',
        self._addressOf(t),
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

  @overload(QWidget)
  @overload(NoneType)
  def removeDirtyWidget(self, w: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::removeDirtyWidget(QWidget *w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#removeDirtyWidget

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetRepaintManager::removeDirtyWidget(QWidget *w)
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager17removeDirtyWidgetEP7QWidget',
        self._addressOf(w),
    )

  @overload(QWidget, QRegion)
  @overload(NoneType, QRegion)
  def sync(
      self,
      exposedWidget: Optional[QWidget],
      exposedRegion: QRegion,
  ) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::sync(QWidget *exposedWidget,
    const QRegion &exposedRegion)'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#sync

    Parameters
    ----------

    exposedWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    exposedRegion : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  void QWidgetRepaintManager::sync(QWidget *exposedWidget, const QRegion
    #      &exposedRegion)
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager4syncEP7QWidgetRK7QRegion',
        self._addressOf(exposedWidget), self._valueOf(exposedRegion),
    )

  @overload()
  def sync(self) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::sync()'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#sync
    """
    #  void QWidgetRepaintManager::sync()
    self.uglySide.call('ritual_ZN21QWidgetRepaintManager4syncEv')

  @overload(QWidget, QRegion, QPoint)
  @overload(NoneType, QRegion, QPoint)
  def markNeedsFlush(
      self,
      widget: Optional[QWidget],
      region: QRegion,
      topLevelOffset: QPoint,
  ) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::markNeedsFlush(QWidget *widget,
    const QRegion &region, const QPoint &topLevelOffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#markNeedsFlush

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    topLevelOffset : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QWidgetRepaintManager::markNeedsFlush(QWidget *widget, const
    #      QRegion &region, const QPoint &topLevelOffset)
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager14markNeedsFlushEP7QWidgetRK7QRegi'
        'onRK6QPoint',
        self._addressOf(widget), self._valueOf(region),
        self._valueOf(topLevelOffset),
    )

  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, QRegion)
  @overload(NoneType, QRegion)
  def markNeedsFlush(
      self,
      widget: Optional[QWidget],
      region: Optional[QRegion] = None,
  ) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::markNeedsFlush(QWidget *widget,
    const QRegion &region)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#markNeedsFlush

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    region : Optional[QRegion]
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own. May be left out, as in Qt: a new 'QRegion()' is then passed on.
    """
    #  void QWidgetRepaintManager::markNeedsFlush(QWidget *widget, const
    #      QRegion &region)
    if region is None:
      from ..QtGui import QRegion
      region = QRegion()
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager14markNeedsFlushEP7QWidgetRK7QRegi'
        'on',
        self._addressOf(widget), self._valueOf(region),
    )

  @overload(QWidget)
  @overload(NoneType)
  def addStaticWidget(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::addStaticWidget(QWidget
    *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#addStaticWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetRepaintManager::addStaticWidget(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager15addStaticWidgetEP7QWidget',
        self._addressOf(widget),
    )

  @overload(QWidget)
  @overload(NoneType)
  def moveStaticWidgets(self, reparented: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::moveStaticWidgets(QWidget
    *reparented)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#moveStaticWidgets

    Parameters
    ----------

    reparented : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetRepaintManager::moveStaticWidgets(QWidget *reparented)
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager17moveStaticWidgetsEP7QWidget',
        self._addressOf(reparented),
    )

  @overload(QWidget)
  @overload(NoneType)
  def removeStaticWidget(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::removeStaticWidget(QWidget
    *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#removeStaticWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetRepaintManager::removeStaticWidget(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager18removeStaticWidgetEP7QWidget',
        self._addressOf(widget),
    )

  @overload(QRect, int, int, QWidget)
  @overload(QRect, int, int, NoneType)
  def bltRect(
      self,
      rect: QRect,
      dx: int,
      dy: int,
      widget: Optional[QWidget],
  ) -> bool:
    """
    Calls Qt's 'bool QWidgetRepaintManager::bltRect(const QRect &rect, int
    dx, int dy, QWidget *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#bltRect

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    dx : int
      Passed on as it is.

    dy : int
      Passed on as it is.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QWidgetRepaintManager::bltRect(const QRect &rect, int dx, int dy,
    #      QWidget *widget)
    return self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager7bltRectERK5QRectiiP7QWidget',
        self._valueOf(rect), dx, dy, self._addressOf(widget),
    )

  @overload(QWidget)
  @overload(NoneType)
  def updateLists(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::updateLists(QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#updateLists

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetRepaintManager::updateLists(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager11updateListsEP7QWidget',
        self._addressOf(widget),
    )

  @overload(QWidget, QRegion)
  @overload(NoneType, QRegion)
  def addDirtyWidget(self, widget: Optional[QWidget], rgn: QRegion) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::addDirtyWidget(QWidget *widget,
    const QRegion &rgn)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#addDirtyWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rgn : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  void QWidgetRepaintManager::addDirtyWidget(QWidget *widget, const
    #      QRegion &rgn)
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager14addDirtyWidgetEP7QWidgetRK7QRegi'
        'on',
        self._addressOf(widget), self._valueOf(rgn),
    )

  @overload(QWidget)
  @overload(NoneType)
  def resetWidget(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::resetWidget(QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#resetWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetRepaintManager::resetWidget(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager11resetWidgetEP7QWidget',
        self._addressOf(widget),
    )

  @overload(QWidget)
  @overload(NoneType)
  def addDirtyRenderToTextureWidget(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void
    QWidgetRepaintManager::addDirtyRenderToTextureWidget(QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetRepaintManager::addDirtyRenderToTextureWidget(QWidget
    #      *widget)
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager29addDirtyRenderToTextureWidgetEP7'
        'QWidget',
        self._addressOf(widget),
    )

  @overload(QWidget, UpdateTime)
  @overload(NoneType, UpdateTime)
  def sendUpdateRequest(
      self,
      widget: Optional[QWidget],
      updateTime: UpdateTime,
  ) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::sendUpdateRequest(QWidget
    *widget, UpdateTime updateTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#sendUpdateRequest

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    updateTime : UpdateTime
      Passed on as its number.
    """
    #  void QWidgetRepaintManager::sendUpdateRequest(QWidget *widget,
    #      UpdateTime updateTime)
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager17sendUpdateRequestEP7QWidgetNS_10'
        'UpdateTimeE',
        self._addressOf(widget), updateTime.value,
    )

  def syncAllowed(self) -> bool:
    """
    Calls Qt's 'bool QWidgetRepaintManager::syncAllowed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#syncAllowed
    """
    #  bool QWidgetRepaintManager::syncAllowed()
    return self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager11syncAllowedEv',
    )

  def paintAndFlush(self) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::paintAndFlush()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#paintAndFlush
    """
    #  void QWidgetRepaintManager::paintAndFlush()
    self.uglySide.call('ritual_ZN21QWidgetRepaintManager13paintAndFlushEv')

  @overload()
  def flush(self) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::flush()'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#flush
    """
    #  void QWidgetRepaintManager::flush()
    self.uglySide.call('ritual_ZN21QWidgetRepaintManager5flushEv')

  @overload(QWidget, QRegion, QPlatformTextureList)
  @overload(QWidget, QRegion, NoneType)
  @overload(NoneType, QRegion, QPlatformTextureList)
  @overload(NoneType, QRegion, NoneType)
  def flush(
      self,
      widget: Optional[QWidget],
      region: QRegion,
      widgetTextures: Optional[QPlatformTextureList],
  ) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::flush(QWidget *widget, const
    QRegion &region, QPlatformTextureList *widgetTextures)'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetrepaintmanager.html#flush

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    widgetTextures : Optional[QPlatformTextureList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetRepaintManager::flush(QWidget *widget, const QRegion
    #      &region, QPlatformTextureList *widgetTextures)
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager5flushEP7QWidgetRK7QRegionP20QPlat'
        'formTextureList',
        self._addressOf(widget), self._valueOf(region),
        self._addressOf(widgetTextures),
    )

  def updateStaticContentsSize(self) -> None:
    """
    Calls Qt's 'void QWidgetRepaintManager::updateStaticContentsSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetrepaintmanager.html
    """
    #  void QWidgetRepaintManager::updateStaticContentsSize()
    self.uglySide.call(
        'ritual_ZN21QWidgetRepaintManager24updateStaticContentsSizeEv',
    )

  @staticmethod
  def markDirty(*__, **_) -> Never:
    """
    Qt's 'QWidgetRepaintManager::markDirty': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QWidgetRepaintManager.markDirty' has no cute function yet. Qt's "
        "'QWidgetRepaintManager::markDirty': a template: a pattern and no "
        "single function.")
