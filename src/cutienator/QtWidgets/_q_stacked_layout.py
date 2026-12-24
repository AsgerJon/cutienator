"""
QStackedLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstackedlayout.h, Qt 6.12.0. Changes made here are lost, save
#  'widget', written by hand on 2026-12-17, and 'itemAt', 'takeAt', written
#  by hand on 2026-12-23, and 'addItem', written by hand on 2026-12-23, and
#  '__init__', written by hand on 2026-12-23, and 'addWidget',
#  'insertWidget', written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QLayout, QLayoutItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QRect, QSize
  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStackedLayout(QLayout):
  """
  The cute side of Qt's QStackedLayout: a plain Python object standing in
  front of one C++ QStackedLayout.

  It is built on the cute 'QLayout', as Qt's QStackedLayout is built on Qt's
  QLayout, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QStackedLayout that has a ritual and that Python can
  call so far, 23 names in all: 'metaObject', 'tr', 'addWidget',
  'insertWidget', 'currentWidget', 'currentIndex', 'widget', 'count',
  'stackingMode', 'setStackingMode', 'addItem', 'sizeHint', 'minimumSize',
  'itemAt', 'takeAt', 'setGeometry', 'hasHeightForWidth', 'heightForWidth',
  'widgetRemoved', 'currentChanged', 'widgetAdded', 'setCurrentIndex',
  'setCurrentWidget'. It can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QStackedLayout::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QStackedLayout::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QStackedLayout::~QStackedLayout()': the destructor: Python never
    removes a C++ QStackedLayout.

  What has no ritual
  ------------------

  6 of the 35 functions Qt declares: 4 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QStackedLayout is created by 'QStackedLayout(...)' at once, as Qt
    watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QStackedLayout.
  - Qt tells when it has removed the C++ QStackedLayout. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QStackedLayout, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class StackingMode(CuteNum):
    """
    The enum 'QStackedLayout::StackingMode' of Qt, with the 2 names Qt gives
    in it.
    """

    StackOne = Kee[int](0)
    StackAll = Kee[int](1)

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
    Calls Qt's 'QString QStackedLayout::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#tr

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
    #  QString QStackedLayout::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN14QStackedLayout2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStackedLayout'
  #  The signals Qt declares in QStackedLayout, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('widgetRemoved', 'currentChanged', 'widgetAdded')

  #  A C++ QStackedLayout Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QStackedLayout'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QStackedLayout::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QStackedLayout::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QStackedLayout10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def currentWidget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QStackedLayout::currentWidget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#currentWidget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QStackedLayout::currentWidget() const
    address = self.uglySide.call(
        'ritual_ZNK14QStackedLayout13currentWidgetEv',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  def currentIndex(self) -> int:
    """
    Calls Qt's 'int QStackedLayout::currentIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#currentIndex
    """
    #  int QStackedLayout::currentIndex() const
    return self.uglySide.call('ritual_ZNK14QStackedLayout12currentIndexEv')

  @overload(int)
  def widget(self, index: int) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QStackedLayout::widget(int a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#widget

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QStackedLayout::widget(int a0) const
    address = self.uglySide.call(
        'ritual_ZNK14QStackedLayout6widgetEi', index,
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @overload()
  def widget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QLayoutItem::widget() const', which QStackedLayout
    takes on by 'using QLayoutItem::widget': the widget this layout stands
    for as an item of another one, which is None for a layout.
    """
    #  QWidget *QLayoutItem::widget() const
    return super().widget()

  def count(self) -> int:
    """
    Calls Qt's 'int QStackedLayout::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#count
    """
    #  int QStackedLayout::count() const
    ritual = 'ritual_ZNK14QStackedLayout5countEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QStackedLayout5countEv'
    return self.uglySide.call(ritual)

  def stackingMode(self) -> StackingMode:
    """
    Calls Qt's 'StackingMode QStackedLayout::stackingMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#stackingMode

    Returns
    -------

    StackingMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'StackingMode(number)'
      gives.
    """
    #  StackingMode QStackedLayout::stackingMode() const
    return QStackedLayout.StackingMode(self.uglySide.call(
        'ritual_ZNK14QStackedLayout12stackingModeEv',
    ))

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QStackedLayout::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QStackedLayout::sizeHint() const
    ritual = 'ritual_ZNK14QStackedLayout8sizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QStackedLayout8sizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def minimumSize(self) -> QSize:
    """
    Calls Qt's 'QSize QStackedLayout::minimumSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#minimumSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QStackedLayout::minimumSize() const
    ritual = 'ritual_ZNK14QStackedLayout11minimumSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QStackedLayout11minimumSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(int)
  def itemAt(self, index: int) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem *QStackedLayout::itemAt(int a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#itemAt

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
    #  QLayoutItem *QStackedLayout::itemAt(int a0) const
    ritual = 'ritual_ZNK14QStackedLayout6itemAtEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QStackedLayout6itemAtEi'
    address = self.uglySide.call(ritual, index)
    return self._foundItem(QLayoutItem._cuteAt(address))

  def hasHeightForWidth(self) -> bool:
    """
    Calls Qt's 'bool QStackedLayout::hasHeightForWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstackedlayout.html#hasHeightForWidth
    """
    #  bool QStackedLayout::hasHeightForWidth() const
    ritual = 'ritual_ZNK14QStackedLayout17hasHeightForWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QStackedLayout17hasHeightForWidthEv'
    return self.uglySide.call(ritual)

  @overload(int)
  def heightForWidth(self, width: int) -> int:
    """
    Calls Qt's 'int QStackedLayout::heightForWidth(int width) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#heightForWidth

    Parameters
    ----------

    width : int
      Passed on as it is.
    """
    #  int QStackedLayout::heightForWidth(int width) const
    ritual = 'ritual_ZNK14QStackedLayout14heightForWidthEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QStackedLayout14heightForWidthEi'
    return self.uglySide.call(ritual, width)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(StackingMode)
  def setStackingMode(self, stackingMode: StackingMode) -> None:
    """
    Calls Qt's 'void QStackedLayout::setStackingMode(StackingMode
    stackingMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstackedlayout.html#setStackingMode

    Parameters
    ----------

    stackingMode : StackingMode
      Passed on as its number.
    """
    #  void QStackedLayout::setStackingMode(StackingMode stackingMode)
    self.uglySide.call(
        'ritual_ZN14QStackedLayout15setStackingModeENS_12StackingModeE',
        stackingMode.value,
    )

  @overload(QRect)
  def setGeometry(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QStackedLayout::setGeometry(const QRect &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#setGeometry

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QStackedLayout::setGeometry(const QRect &rect)
    ritual = 'ritual_ZN14QStackedLayout11setGeometryERK5QRect'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QStackedLayout11setGeometryERK5QRect'
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(int)
  def setCurrentIndex(self, index: int) -> None:
    """
    Calls Qt's 'void QStackedLayout::setCurrentIndex(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstackedlayout.html#setCurrentIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QStackedLayout::setCurrentIndex(int index)
    self.uglySide.call('ritual_ZN14QStackedLayout15setCurrentIndexEi', index)

  @overload(QWidget)
  @overload(NoneType)
  def setCurrentWidget(self, w: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QStackedLayout::setCurrentWidget(QWidget *w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstackedlayout.html#setCurrentWidget

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QStackedLayout::setCurrentWidget(QWidget *w)
    self.uglySide.call(
        'ritual_ZN14QStackedLayout16setCurrentWidgetEP7QWidget',
        self._addressOf(w),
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

  @overload()
  def __init__(self) -> None:
    """
    Calls Qt's 'QStackedLayout::QStackedLayout()' at once: Qt watches the
    object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#QStackedLayout
    """
    #  QStackedLayout::QStackedLayout()
    self._noteCreation(QStackedLayout, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN14QStackedLayoutC1Ev',
    ))

  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, parent: Optional[QWidget]) -> None:
    """
    Calls Qt's 'QStackedLayout::QStackedLayout(QWidget *parent)' at once: Qt
    watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#QStackedLayout

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QStackedLayout::QStackedLayout(QWidget *parent)
    self._noteCreation(QStackedLayout, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN14QStackedLayoutC1EP7QWidget',
        self._addressOf(parent),
    ))

  @overload(QLayout)
  def __init__(self, parentLayout: Optional[QLayout]) -> None:
    """
    Calls Qt's 'QStackedLayout::QStackedLayout(QLayout *parentLayout)' at
    once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#QStackedLayout

    Parameters
    ----------

    parentLayout : Optional[QLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    ValueError
      'parentLayout' is a QStackedLayout, which takes no layouts.
    """
    #  QStackedLayout::QStackedLayout(QLayout *parentLayout)
    if isinstance(parentLayout, QStackedLayout):
      infoSpec = """A QStackedLayout holds widgets and no layouts: Qt removes
      a layout handed to one, here before it is made. Put the new layout into
      a QWidget, and that into 'parentLayout'."""
      raise ValueError(' '.join(infoSpec.split()))
    self._noteCreation(QStackedLayout, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN14QStackedLayoutC1EP7QLayout',
        self._addressOf(parentLayout),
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
  def addWidget(self, w: QWidget) -> int:
    """
    Calls Qt's 'int QStackedLayout::addWidget(QWidget *w)'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#addWidget

    Parameters
    ----------

    w : QWidget
      Passed on as the address of its C++ object.
    """
    self._refuseRoom(w)
    #  int QStackedLayout::addWidget(QWidget *w)
    return self.uglySide.call(
        'ritual_ZN14QStackedLayout9addWidgetEP7QWidget', self._addressOf(w),
    )

  @overload(int, QWidget)
  def insertWidget(self, index: int, w: QWidget) -> int:
    """
    Calls Qt's 'int QStackedLayout::insertWidget(int index, QWidget *w)'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#insertWidget

    Parameters
    ----------

    index : int
      Passed on as it is.

    w : QWidget
      Passed on as the address of its C++ object.
    """
    self._refuseRoom(w)
    #  int QStackedLayout::insertWidget(int index, QWidget *w)
    return self.uglySide.call(
        'ritual_ZN14QStackedLayout12insertWidgetEiP7QWidget',
        index, self._addressOf(w),
    )

  @overload(QLayoutItem)
  @overload(NoneType)
  def addItem(self, item: Optional[QLayoutItem]) -> None:
    """
    Calls Qt's 'void QStackedLayout::addItem(QLayoutItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#addItem

    Parameters
    ----------

    item : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. A widget it is for, or a layout that it is, becomes one of the
      parent of this layout, as with 'addWidget' and 'addLayout'.

    Raises
    ------

    ValueError
      The item is in a layout already, or it is a layout that has another
      parent: each would remove it.

    RuntimeError
      The item, or the widget it is for, is gone.
    """
    #  void QStackedLayout::addItem(QLayoutItem *item)
    ritual = 'ritual_ZN14QStackedLayout7addItemEP11QLayoutItem'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QStackedLayout7addItemEP11QLayoutItem'
    self.uglySide.call(ritual, self._newItem(item))

  @overload(int)
  def takeAt(self, index: int) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem *QStackedLayout::takeAt(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#takeAt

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
    #  QLayoutItem *QStackedLayout::takeAt(int a0)
    ritual = 'ritual_ZN14QStackedLayout6takeAtEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QStackedLayout6takeAtEi'
    address = self.uglySide.call(ritual, index)
    return self._takenItem(QLayoutItem._cuteAt(address))

  @overload(int)
  def widgetRemoved(self, index: int) -> None:
    """
    Calls Qt's 'void QStackedLayout::widgetRemoved(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#widgetRemoved

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QStackedLayout::widgetRemoved(int index)
    self.uglySide.call('ritual_ZN14QStackedLayout13widgetRemovedEi', index)

  @overload(int)
  def currentChanged(self, index: int) -> None:
    """
    Calls Qt's 'void QStackedLayout::currentChanged(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#currentChanged

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QStackedLayout::currentChanged(int index)
    self.uglySide.call('ritual_ZN14QStackedLayout14currentChangedEi', index)

  @overload(int)
  def widgetAdded(self, index: int) -> None:
    """
    Calls Qt's 'void QStackedLayout::widgetAdded(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qstackedlayout.html#widgetAdded

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QStackedLayout::widgetAdded(int index)
    self.uglySide.call('ritual_ZN14QStackedLayout11widgetAddedEi', index)
