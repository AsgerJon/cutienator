"""
QQuickStyleItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickStyleItem to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtQuick import QQuickItem
from ..QtWidgets import QStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QMetaObject, QRectF, QSize
  from ..QtGui import QFont, QPainter
  from ..QtQuick import QSGNode
  from . import QQuickStyleMargins, StyleItemGeometry
  from ..QtWidgets import QStyleOption
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QPainter = WAIT['QPainter']
  QRectF = WAIT['QRectF']
  QSGNode = WAIT['QSGNode']
  QStyleOption = WAIT['QStyleOption']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickStyleItem(QQuickItem):
  """
  The cute side of Qt's QQuickStyleItem: a plain Python object standing in
  front of one C++ QQuickStyleItem.

  It is built on the cute 'QQuickItem', as Qt's QQuickStyleItem is built on
  Qt's QQuickItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickStyleItem that has a ritual and that Python
  can call so far, 33 names in all: 'metaObject', 'contentWidth',
  'setContentWidth', 'contentHeight', 'setContentHeight', 'contentPadding',
  'layoutMargins', 'minimumSize', 'imageSize', 'focusFrameRadius',
  'styleFont', 'markGeometryDirty', 'markImageDirty', 'controlChanged',
  'contentPaddingChanged', 'layoutMarginsChanged', 'fontChanged',
  'minimumSizeChanged', 'componentComplete', 'updatePaintNode',
  'geometryChange', 'itemChange', 'updatePolish', 'connectToControl',
  'paintEvent', 'calculateGeometry', 'controlSize', 'initStyleOptionBase',
  'contentSize', 'event', 'paintControlToImage', 'dprAlignedSize',
  'addDebugInfo'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  QQuickStyleItem that Python can read are attributes, 10 in all:
  'm_debugFlags', 'm_overrideState', 'm_paintedImage', 'm_styleItemGeometry',
  'm_contentSize', 'm_dirty', 'm_useNinePatchImage', 'm_polishing',
  'm_connectedWindow', 'm_transitionDuration'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickStyleItem::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickStyleItem::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickStyleItem::qt_qmlMarker_uncreatable()': one of Qt's own
    inner workings.
  - Qt's 'QQuickStyleItem::~QQuickStyleItem()': the destructor: Python never
    removes a C++ QQuickStyleItem.

  What has no ritual
  ------------------

  7 of the 44 functions Qt declares: 3 leans on 'QQuickStyleItem; 2 not a
  gap; 1 a template; 1 leans on 'QQC2.

  What to expect
  --------------

  - The C++ QQuickStyleItem is created at the first use, not by
    'QQuickStyleItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickStyleItem.
  - Qt tells when it has removed the C++ QQuickStyleItem. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickStyleItem that has no cute function yet,
    '__init__', 'control', 'style', 'updateGeometry', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickStyleItem, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DebugFlag(CuteFlags):
    """
    The flags enum 'QQuickStyleItem::DebugFlag' of Qt, with the 11 names Qt
    gives in it. Qt names the type of its combinations
    'QQuickStyleItem::DebugFlags'.
    """

    NoDebug = 0x0
    Debug = 0x1
    Info = 0x2
    ImageRect = 0x4
    ContentRect = 0x8
    LayoutRect = 0x10
    Unscaled = 0x20
    InputContentSize = 0x40
    DontUseNinePatchImage = 0x80
    NinePatchMargins = 0x100
    SaveImage = 0x200

  DebugFlags = DebugFlag

  class DirtyFlag(CuteFlags):
    """
    The flags enum 'QQuickStyleItem::DirtyFlag' of Qt, with the 4 names Qt
    gives in it. Qt names the type of its combinations
    'QQuickStyleItem::DirtyFlags'.
    """

    Nothing = 0x0
    Geometry = 0x1
    Image = 0x2
    Everything = 0xff

  DirtyFlags = DirtyFlag

  class OverrideState(CuteNum):
    """
    The enum 'QQuickStyleItem::OverrideState' of Qt, with the 4 names Qt
    gives in it.
    """

    NULL = Kee[int](0)
    AlwaysHovered = Kee[int](1)
    NeverHovered = Kee[int](2)
    AlwaysSunken = Kee[int](3)

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQuickStyleItem::QmlIsUncreatable' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickItem)
  @overload(NoneType)
  def controlSize(item: Optional[QQuickItem]) -> QStyle.State:
    """
    Calls Qt's 'QStyle::State QQuickStyleItem::controlSize(QQuickItem
    *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#controlSize

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QStyle.State
      The value standing for the combination Qt gave back.
    """
    #  QStyle::State QQuickStyleItem::controlSize(QQuickItem *item)
    return QStyle.State(Rituals.call(
        'ritual_ZN15QQuickStyleItem11controlSizeEP10QQuickItem',
        CuteMixin._addressOf(item),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStyleItem'
  #  The signals Qt declares in QQuickStyleItem, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'controlChanged', 'contentPaddingChanged', 'layoutMarginsChanged',
      'fontChanged', 'minimumSizeChanged',
  )

  #  A C++ QQuickStyleItem Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickStyleItem'

  #  The functions Qt calls itself that QQuickStyleItem is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'styleFont': (
          ('_ZNK15QQuickStyleItem9styleFontEP10QQuickItem',
           ('address', 'value', 'QtGui:QFont'),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'connectToControl': (
          ('_ZNK15QQuickStyleItem16connectToControlEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'paintEvent': (
          ('_ZNK15QQuickStyleItem10paintEventEP8QPainter',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
           )),
      ),
      'calculateGeometry': (
          ('_ZN15QQuickStyleItem17calculateGeometryEv',
           ('address', 'value', 'QtQuickNativeStyle:StyleItemGeometry'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickStyleItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_debugFlags = Field()
  m_overrideState = Field()
  m_paintedImage = Field()
  m_styleItemGeometry = Field()
  m_contentSize = Field()
  m_dirty = Field()
  m_useNinePatchImage = Field()
  m_polishing = Field()
  m_connectedWindow = Field()
  m_transitionDuration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_debugFlags.GET
  def _getM_debugFlags(self) -> DebugFlags:
    """
    Reads Qt's data member 'QQuickStyleItem::DebugFlags
    QQuickStyleItem::m_debugFlags'.
    """
    #  reads the data member DebugFlags QQuickStyleItem::m_debugFlags
    return QQuickStyleItem.DebugFlags(self.uglySide.call(
        'ritual_get_15QQuickStyleItem12m_debugFlags',
    ))

  @m_overrideState.GET
  def _getM_overrideState(self) -> OverrideState:
    """
    Reads Qt's data member 'QQuickStyleItem::OverrideState
    QQuickStyleItem::m_overrideState'.
    """
    #  reads the data member OverrideState QQuickStyleItem::m_overrideState
    return QQuickStyleItem.OverrideState(self.uglySide.call(
        'ritual_get_15QQuickStyleItem15m_overrideState',
    ))

  @m_paintedImage.GET
  def _getM_paintedImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage QQuickStyleItem::m_paintedImage' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickStyleItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QImage QQuickStyleItem::m_paintedImage
    address = self.uglySide.call(
        'ritual_get_15QQuickStyleItem14m_paintedImage',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @m_styleItemGeometry.GET
  def _getM_styleItemGeometry(self) -> StyleItemGeometry:
    """
    Reads Qt's data member 'StyleItemGeometry
    QQuickStyleItem::m_styleItemGeometry' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickStyleItem. It keeps this object alive while it is held.
    """
    #  reads the data member StyleItemGeometry
    #      QQuickStyleItem::m_styleItemGeometry
    address = self.uglySide.call(
        'ritual_get_15QQuickStyleItem19m_styleItemGeometry',
    )
    from . import StyleItemGeometry
    return StyleItemGeometry._cuteInside(address, self)

  @m_contentSize.GET
  def _getM_contentSize(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QQuickStyleItem::m_contentSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickStyleItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSizeF QQuickStyleItem::m_contentSize
    address = self.uglySide.call(
        'ritual_get_15QQuickStyleItem13m_contentSize',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_dirty.GET
  def _getM_dirty(self) -> DirtyFlags:
    """
    Reads Qt's data member 'QQuickStyleItem::DirtyFlags
    QQuickStyleItem::m_dirty'.
    """
    #  reads the data member DirtyFlags QQuickStyleItem::m_dirty
    return QQuickStyleItem.DirtyFlags(self.uglySide.call(
        'ritual_get_15QQuickStyleItem7m_dirty',
    ))

  @m_useNinePatchImage.GET
  def _getM_useNinePatchImage(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStyleItem::m_useNinePatchImage'.
    """
    #  reads the data member bool QQuickStyleItem::m_useNinePatchImage
    return self.uglySide.call(
        'ritual_get_15QQuickStyleItem19m_useNinePatchImage',
    )

  @m_polishing.GET
  def _getM_polishing(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStyleItem::m_polishing'.
    """
    #  reads the data member bool QQuickStyleItem::m_polishing
    return self.uglySide.call('ritual_get_15QQuickStyleItem11m_polishing')

  @m_connectedWindow.GET
  def _getM_connectedWindow(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow *
    QQuickStyleItem::m_connectedWindow'.
    """
    #  reads the data member QQuickWindow *
    #      QQuickStyleItem::m_connectedWindow
    address = self.uglySide.call(
        'ritual_get_15QQuickStyleItem17m_connectedWindow',
    )
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @m_transitionDuration.GET
  def _getM_transitionDuration(self) -> int:
    """
    Reads Qt's data member 'int QQuickStyleItem::m_transitionDuration'.
    """
    #  reads the data member int QQuickStyleItem::m_transitionDuration
    return self.uglySide.call(
        'ritual_get_15QQuickStyleItem20m_transitionDuration',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickStyleItem::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickStyleItem::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QQuickStyleItem10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def contentPadding(self) -> QQuickStyleMargins:
    """
    Calls Qt's 'QQuickStyleMargins QQuickStyleItem::contentPadding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#contentPadding

    Returns
    -------

    QQuickStyleMargins
      A new cute QQuickStyleMargins around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickStyleMargins QQuickStyleItem::contentPadding() const
    address = self.uglySide.call(
        'ritual_ZNK15QQuickStyleItem14contentPaddingEv',
    )
    from . import QQuickStyleMargins
    return QQuickStyleMargins._cuteOwning(address)

  def layoutMargins(self) -> QQuickStyleMargins:
    """
    Calls Qt's 'QQuickStyleMargins QQuickStyleItem::layoutMargins() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#layoutMargins

    Returns
    -------

    QQuickStyleMargins
      A new cute QQuickStyleMargins around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickStyleMargins QQuickStyleItem::layoutMargins() const
    address = self.uglySide.call(
        'ritual_ZNK15QQuickStyleItem13layoutMarginsEv',
    )
    from . import QQuickStyleMargins
    return QQuickStyleMargins._cuteOwning(address)

  def minimumSize(self) -> QSize:
    """
    Calls Qt's 'QSize QQuickStyleItem::minimumSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#minimumSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QQuickStyleItem::minimumSize() const
    address = self.uglySide.call(
        'ritual_ZNK15QQuickStyleItem11minimumSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def imageSize(self) -> QSize:
    """
    Calls Qt's 'QSize QQuickStyleItem::imageSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#imageSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QQuickStyleItem::imageSize() const
    address = self.uglySide.call('ritual_ZNK15QQuickStyleItem9imageSizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def focusFrameRadius(self) -> float:
    """
    Calls Qt's 'qreal QQuickStyleItem::focusFrameRadius() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#focusFrameRadius
    """
    #  qreal QQuickStyleItem::focusFrameRadius() const
    return self.uglySide.call(
        'ritual_ZNK15QQuickStyleItem16focusFrameRadiusEv',
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def styleFont(self, control: Optional[QQuickItem]) -> QFont:
    """
    Calls Qt's 'QFont QQuickStyleItem::styleFont(QQuickItem *control) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#styleFont

    Parameters
    ----------

    control : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QQuickStyleItem::styleFont(QQuickItem *control) const
    ritual = 'ritual_ZNK15QQuickStyleItem9styleFontEP10QQuickItem'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QQuickStyleItem9styleFontEP10QQuickItem'
    address = self.uglySide.call(ritual, self._addressOf(control))
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  def contentSize(self) -> QSize:
    """
    Calls Qt's 'QSize QQuickStyleItem::contentSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#contentSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QQuickStyleItem::contentSize() const
    address = self.uglySide.call(
        'ritual_ZNK15QQuickStyleItem11contentSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(int)
  def dprAlignedSize(self, size: int) -> int:
    """
    Calls Qt's 'int QQuickStyleItem::dprAlignedSize(const int size) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#dprAlignedSize

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  int QQuickStyleItem::dprAlignedSize(const int size) const
    return self.uglySide.call(
        'ritual_ZNK15QQuickStyleItem14dprAlignedSizeEi', size,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_debugFlags.SET
  def _setM_debugFlags(self, value: DebugFlags) -> None:
    """
    Writes Qt's data member 'QQuickStyleItem::DebugFlags
    QQuickStyleItem::m_debugFlags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickStyleItem.DebugFlags):
      raise TypeException('m_debugFlags', value, QQuickStyleItem.DebugFlags)
    #  writes the data member DebugFlags QQuickStyleItem::m_debugFlags
    self.uglySide.call(
        'ritual_set_15QQuickStyleItem12m_debugFlags', value.value,
    )

  @m_overrideState.SET
  def _setM_overrideState(self, value: OverrideState) -> None:
    """
    Writes Qt's data member 'QQuickStyleItem::OverrideState
    QQuickStyleItem::m_overrideState'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickStyleItem.OverrideState):
      raise TypeException(
          'm_overrideState', value, QQuickStyleItem.OverrideState)
    #  writes the data member OverrideState QQuickStyleItem::m_overrideState
    self.uglySide.call(
        'ritual_set_15QQuickStyleItem15m_overrideState', value.value,
    )

  @m_paintedImage.SET
  def _setM_paintedImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QQuickStyleItem::m_paintedImage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_paintedImage', value, QImage)
    #  writes the data member QImage QQuickStyleItem::m_paintedImage
    self.uglySide.call(
        'ritual_set_15QQuickStyleItem14m_paintedImage', self._valueOf(value),
    )

  @m_styleItemGeometry.SET
  def _setM_styleItemGeometry(self, value: StyleItemGeometry) -> None:
    """
    Writes Qt's data member 'StyleItemGeometry
    QQuickStyleItem::m_styleItemGeometry'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import StyleItemGeometry
    if not isinstance(value, StyleItemGeometry):
      raise TypeException('m_styleItemGeometry', value, StyleItemGeometry)
    #  writes the data member StyleItemGeometry
    #      QQuickStyleItem::m_styleItemGeometry
    self.uglySide.call(
        'ritual_set_15QQuickStyleItem19m_styleItemGeometry',
        self._valueOf(value),
    )

  @m_contentSize.SET
  def _setM_contentSize(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QQuickStyleItem::m_contentSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_contentSize', value, QSizeF)
    #  writes the data member QSizeF QQuickStyleItem::m_contentSize
    self.uglySide.call(
        'ritual_set_15QQuickStyleItem13m_contentSize', self._valueOf(value),
    )

  @m_dirty.SET
  def _setM_dirty(self, value: DirtyFlags) -> None:
    """
    Writes Qt's data member 'QQuickStyleItem::DirtyFlags
    QQuickStyleItem::m_dirty'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QQuickStyleItem.DirtyFlags):
      raise TypeException('m_dirty', value, QQuickStyleItem.DirtyFlags)
    #  writes the data member DirtyFlags QQuickStyleItem::m_dirty
    self.uglySide.call('ritual_set_15QQuickStyleItem7m_dirty', value.value)

  @m_useNinePatchImage.SET
  def _setM_useNinePatchImage(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStyleItem::m_useNinePatchImage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useNinePatchImage', value, bool)
    #  writes the data member bool QQuickStyleItem::m_useNinePatchImage
    self.uglySide.call(
        'ritual_set_15QQuickStyleItem19m_useNinePatchImage', value,
    )

  @m_polishing.SET
  def _setM_polishing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStyleItem::m_polishing'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_polishing', value, bool)
    #  writes the data member bool QQuickStyleItem::m_polishing
    self.uglySide.call('ritual_set_15QQuickStyleItem11m_polishing', value)

  @m_connectedWindow.SET
  def _setM_connectedWindow(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow *
    QQuickStyleItem::m_connectedWindow'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('m_connectedWindow', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow *
    #      QQuickStyleItem::m_connectedWindow
    self.uglySide.call(
        'ritual_set_15QQuickStyleItem17m_connectedWindow',
        self._addressOf(value),
    )

  @m_transitionDuration.SET
  def _setM_transitionDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickStyleItem::m_transitionDuration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_transitionDuration', value, int)
    #  writes the data member int QQuickStyleItem::m_transitionDuration
    self.uglySide.call(
        'ritual_set_15QQuickStyleItem20m_transitionDuration', value,
    )

  @overload(float)
  def setContentWidth(self, contentWidth: float) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::setContentWidth(qreal contentWidth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#setContentWidth

    Parameters
    ----------

    contentWidth : float
      Passed on as it is.
    """
    #  void QQuickStyleItem::setContentWidth(qreal contentWidth)
    self.uglySide.call(
        'ritual_ZN15QQuickStyleItem15setContentWidthEd', contentWidth,
    )

  @overload(float)
  def setContentHeight(self, contentHeight: float) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::setContentHeight(qreal contentHeight)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#setContentHeight

    Parameters
    ----------

    contentHeight : float
      Passed on as it is.
    """
    #  void QQuickStyleItem::setContentHeight(qreal contentHeight)
    self.uglySide.call(
        'ritual_ZN15QQuickStyleItem16setContentHeightEd', contentHeight,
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
    Qt's 'QQuickStyleItem::QQuickStyleItem(QQuickItem *parent)': leans on
    'QQuickStyleItem::qt_metacall(QMetaObject::Call, int, void**)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQuickStyleItem.__init__' has no cute function yet. Qt's "
        "'QQuickStyleItem::QQuickStyleItem(QQuickItem *parent)': leans on "
        "'QQuickStyleItem::qt_metacall(QMetaObject::Call, int, void**)', "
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

  def contentWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickStyleItem::contentWidth()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#contentWidth
    """
    #  qreal QQuickStyleItem::contentWidth()
    return self.uglySide.call('ritual_ZN15QQuickStyleItem12contentWidthEv')

  def contentHeight(self) -> float:
    """
    Calls Qt's 'qreal QQuickStyleItem::contentHeight()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#contentHeight
    """
    #  qreal QQuickStyleItem::contentHeight()
    return self.uglySide.call('ritual_ZN15QQuickStyleItem13contentHeightEv')

  def markGeometryDirty(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::markGeometryDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#markGeometryDirty
    """
    #  void QQuickStyleItem::markGeometryDirty()
    self.uglySide.call('ritual_ZN15QQuickStyleItem17markGeometryDirtyEv')

  def markImageDirty(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::markImageDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#markImageDirty
    """
    #  void QQuickStyleItem::markImageDirty()
    self.uglySide.call('ritual_ZN15QQuickStyleItem14markImageDirtyEv')

  def controlChanged(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::controlChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#controlChanged
    """
    #  void QQuickStyleItem::controlChanged()
    self.uglySide.call('ritual_ZN15QQuickStyleItem14controlChangedEv')

  def contentPaddingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::contentPaddingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#contentPaddingChanged
    """
    #  void QQuickStyleItem::contentPaddingChanged()
    self.uglySide.call('ritual_ZN15QQuickStyleItem21contentPaddingChangedEv')

  def layoutMarginsChanged(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::layoutMarginsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#layoutMarginsChanged
    """
    #  void QQuickStyleItem::layoutMarginsChanged()
    self.uglySide.call('ritual_ZN15QQuickStyleItem20layoutMarginsChangedEv')

  def fontChanged(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::fontChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#fontChanged
    """
    #  void QQuickStyleItem::fontChanged()
    self.uglySide.call('ritual_ZN15QQuickStyleItem11fontChangedEv')

  def minimumSizeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::minimumSizeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#minimumSizeChanged
    """
    #  void QQuickStyleItem::minimumSizeChanged()
    self.uglySide.call('ritual_ZN15QQuickStyleItem18minimumSizeChangedEv')

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#componentComplete
    """
    #  void QQuickStyleItem::componentComplete()
    self.uglySide.call('ritual_ZN15QQuickStyleItem17componentCompleteEv')

  @overload(QSGNode, QQuickItem.UpdatePaintNodeData)
  @overload(QSGNode, NoneType)
  @overload(NoneType, QQuickItem.UpdatePaintNodeData)
  @overload(NoneType, NoneType)
  def updatePaintNode(
      self,
      oldNode: Optional[QSGNode],
      updatePaintNodeData: Optional[QQuickItem.UpdatePaintNodeData],
  ) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QQuickStyleItem::updatePaintNode(QSGNode *oldNode,
    QQuickItem::UpdatePaintNodeData *updatePaintNodeData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#updatePaintNode

    Parameters
    ----------

    oldNode : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    updatePaintNodeData : Optional[QQuickItem.UpdatePaintNodeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QQuickStyleItem::updatePaintNode(QSGNode *oldNode,
    #      QQuickItem::UpdatePaintNodeData *updatePaintNodeData)
    ritual = (
        'ritual_ZN15QQuickStyleItem15updatePaintNodeEP7QSGNodePN10QQuickIte'
        'm19UpdatePaintNodeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QQuickStyleItem15updatePaintNodeEP7QSGNodePN10QQu'
          'ickItem19UpdatePaintNodeDataE')
    address = self.uglySide.call(
        ritual,
        self._addressOf(oldNode, 'QSGNode'),
        self._addressOf(updatePaintNodeData),
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)

  @overload(QRectF, QRectF)
  def geometryChange(self, newGeometry: QRectF, oldGeometry: QRectF) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::geometryChange(const QRectF
    &newGeometry, const QRectF &oldGeometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#geometryChange

    Parameters
    ----------

    newGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    oldGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickStyleItem::geometryChange(const QRectF &newGeometry, const
    #      QRectF &oldGeometry)
    ritual = 'ritual_ZN15QQuickStyleItem14geometryChangeERK6QRectFS2_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QQuickStyleItem14geometryChangeERK6QRectFS2_'
    self.uglySide.call(
        ritual, self._valueOf(newGeometry), self._valueOf(oldGeometry),
    )

  @overload(QQuickItem.ItemChange, QQuickItem.ItemChangeData)
  def itemChange(
      self,
      change: QQuickItem.ItemChange,
      data: QQuickItem.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::itemChange(ItemChange change, const
    ItemChangeData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#itemChange

    Parameters
    ----------

    change : QQuickItem.ItemChange
      Passed on as its number.

    data : QQuickItem.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuickItem::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuickStyleItem::itemChange(ItemChange change, const
    #      ItemChangeData &data)
    ritual = (
        'ritual_ZN15QQuickStyleItem10itemChangeEN10QQuickItem10ItemChangeER'
        'KNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QQuickStyleItem10itemChangeEN10QQuickItem10ItemCh'
          'angeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(data))

  def updatePolish(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::updatePolish()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#updatePolish
    """
    #  void QQuickStyleItem::updatePolish()
    self.uglySide.call('ritual_ZN15QQuickStyleItem12updatePolishEv')

  def connectToControl(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::connectToControl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#connectToControl
    """
    #  void QQuickStyleItem::connectToControl() const
    ritual = 'ritual_ZNK15QQuickStyleItem16connectToControlEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QQuickStyleItem16connectToControlEv'
    self.uglySide.call(ritual)

  @overload(QPainter)
  @overload(NoneType)
  def paintEvent(self, painter: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::paintEvent(QPainter *painter) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#paintEvent

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStyleItem::paintEvent(QPainter *painter) const
    self.uglySide.call(
        'ritual_ZNK15QQuickStyleItem10paintEventEP8QPainter',
        self._addressOf(painter),
    )

  def calculateGeometry(self) -> StyleItemGeometry:
    """
    Calls Qt's 'StyleItemGeometry QQuickStyleItem::calculateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#calculateGeometry

    Returns
    -------

    StyleItemGeometry
      A new cute StyleItemGeometry around the copy Qt gave back. Python owns
      it.
    """
    #  StyleItemGeometry QQuickStyleItem::calculateGeometry()
    address = self.uglySide.call(
        'ritual_ZN15QQuickStyleItem17calculateGeometryEv',
    )
    from . import StyleItemGeometry
    return StyleItemGeometry._cuteOwning(address)

  @overload(QStyleOption)
  def initStyleOptionBase(self, styleOption: QStyleOption) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::initStyleOptionBase(QStyleOption
    &styleOption) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#initStyleOptionBase

    Parameters
    ----------

    styleOption : QStyleOption
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickStyleItem::initStyleOptionBase(QStyleOption &styleOption)
    #      const
    self.uglySide.call(
        'ritual_ZNK15QQuickStyleItem19initStyleOptionBaseERN4QQC212QStyleOp'
        'tionE',
        self._addressOf(styleOption),
    )

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickStyleItem::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickStyleItem::event(QEvent *event)
    return self.uglySide.call(
        'ritual_ZN15QQuickStyleItem5eventEP6QEvent', self._addressOf(event),
    )

  def paintControlToImage(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::paintControlToImage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitem.html#paintControlToImage
    """
    #  void QQuickStyleItem::paintControlToImage()
    self.uglySide.call('ritual_ZN15QQuickStyleItem19paintControlToImageEv')

  def addDebugInfo(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItem::addDebugInfo()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleitem.html#addDebugInfo
    """
    #  void QQuickStyleItem::addDebugInfo()
    self.uglySide.call('ritual_ZN15QQuickStyleItem12addDebugInfoEv')

  @staticmethod
  def control(*__, **_) -> Never:
    """
    Qt's 'QQuickStyleItem::control': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQuickStyleItem.control' has no cute function yet. Qt's "
        "'QQuickStyleItem::control': a template: a pattern and no single "
        "function.")

  @staticmethod
  def style(*__, **_) -> Never:
    """
    Qt's 'QStyle *QQuickStyleItem::style()': leans on 'QQC2::style()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQuickStyleItem.style' has no cute function yet. Qt's 'QStyle "
        "*QQuickStyleItem::style()': leans on 'QQC2::style()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def updateGeometry(*__, **_) -> Never:
    """
    Qt's 'void QQuickStyleItem::updateGeometry()': leans on
    'QQuickStyleItem::minimumSizeChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickStyleItem.updateGeometry' has no cute function yet. Qt's "
        "'void QQuickStyleItem::updateGeometry()': leans on "
        "'QQuickStyleItem::minimumSizeChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
