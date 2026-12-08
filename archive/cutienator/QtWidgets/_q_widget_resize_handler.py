"""
QWidgetResizeHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qwidgetresizehandler_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QWidgetResizeHandler to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QMetaObject
  from ..QtGui import QMouseEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QMouseEvent = WAIT['QMouseEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWidgetResizeHandler(QObject):
  """
  The cute side of Qt's QWidgetResizeHandler: a plain Python object standing
  in front of one C++ QWidgetResizeHandler.

  It is built on the cute 'QObject', as Qt's QWidgetResizeHandler is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWidgetResizeHandler that has a ritual and that
  Python can call so far, 11 names in all: 'metaObject', 'setEnabled',
  'isEnabled', 'isButtonDown', 'setExtraHeight', 'setFrameWidth', 'activate',
  'eventFilter', 'mouseMoveEvent', 'setMouseCursor', 'isResizing'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QWidgetResizeHandler that Python
  can read are attributes, 11 in all: 'widget', 'childWidget', 'moveOffset',
  'invertedMoveOffset', 'mode', 'fw', 'extrahei', 'range', 'buttonDown',
  'active', 'enabled'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWidgetResizeHandler::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QWidgetResizeHandler::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  10 of the 23 functions Qt declares: 4 forbidden; 2 not a gap; 2 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file; 1 leans on 'QWidgetResizeHandler; 1 leans on 'vtable
  for QWidgetResizeHandler', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QWidgetResizeHandler is created at the first use, not by
    'QWidgetResizeHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWidgetResizeHandler.
  - Qt tells when it has removed the C++ QWidgetResizeHandler. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QWidgetResizeHandler that has no cute function yet,
    '__init__', 'doResize', 'keyPressEvent', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QWidgetResizeHandler, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class MousePosition(CuteNum):
    """
    The enum 'QWidgetResizeHandler::MousePosition' of Qt, with the 10 names
    Qt gives in it.
    """

    Nowhere = Kee[int](0)
    TopLeft = Kee[int](1)
    BottomRight = Kee[int](2)
    BottomLeft = Kee[int](3)
    TopRight = Kee[int](4)
    Top = Kee[int](5)
    Bottom = Kee[int](6)
    Left = Kee[int](7)
    Right = Kee[int](8)
    Center = Kee[int](9)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWidgetResizeHandler'
  #  The signals Qt declares in QWidgetResizeHandler, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('activate',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWidgetResizeHandler, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  widget = Field()
  childWidget = Field()
  moveOffset = Field()
  invertedMoveOffset = Field()
  mode = Field()
  fw = Field()
  extrahei = Field()
  range = Field()
  buttonDown = Field()
  active = Field()
  enabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @widget.GET
  def _getWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget * QWidgetResizeHandler::widget'.
    """
    #  reads the data member QWidget * QWidgetResizeHandler::widget
    address = self.uglySide.call('ritual_get_20QWidgetResizeHandler6widget')
    from . import QWidget
    return QWidget._cuteAt(address)

  @childWidget.GET
  def _getChildWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget * QWidgetResizeHandler::childWidget'.
    """
    #  reads the data member QWidget * QWidgetResizeHandler::childWidget
    address = self.uglySide.call(
        'ritual_get_20QWidgetResizeHandler11childWidget',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @moveOffset.GET
  def _getMoveOffset(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QWidgetResizeHandler::moveOffset' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWidgetResizeHandler. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint QWidgetResizeHandler::moveOffset
    address = self.uglySide.call(
        'ritual_get_20QWidgetResizeHandler10moveOffset',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @invertedMoveOffset.GET
  def _getInvertedMoveOffset(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QWidgetResizeHandler::invertedMoveOffset'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QWidgetResizeHandler. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint QWidgetResizeHandler::invertedMoveOffset
    address = self.uglySide.call(
        'ritual_get_20QWidgetResizeHandler18invertedMoveOffset',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @mode.GET
  def _getMode(self) -> MousePosition:
    """
    Reads Qt's data member 'QWidgetResizeHandler::MousePosition
    QWidgetResizeHandler::mode'.
    """
    #  reads the data member MousePosition QWidgetResizeHandler::mode
    return QWidgetResizeHandler.MousePosition(self.uglySide.call(
        'ritual_get_20QWidgetResizeHandler4mode',
    ))

  @fw.GET
  def _getFw(self) -> int:
    """
    Reads Qt's data member 'int QWidgetResizeHandler::fw'.
    """
    #  reads the data member int QWidgetResizeHandler::fw
    return self.uglySide.call('ritual_get_20QWidgetResizeHandler2fw')

  @extrahei.GET
  def _getExtrahei(self) -> int:
    """
    Reads Qt's data member 'int QWidgetResizeHandler::extrahei'.
    """
    #  reads the data member int QWidgetResizeHandler::extrahei
    return self.uglySide.call('ritual_get_20QWidgetResizeHandler8extrahei')

  @range.GET
  def _getRange(self) -> int:
    """
    Reads Qt's data member 'int QWidgetResizeHandler::range'.
    """
    #  reads the data member int QWidgetResizeHandler::range
    return self.uglySide.call('ritual_get_20QWidgetResizeHandler5range')

  @buttonDown.GET
  def _getButtonDown(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetResizeHandler::buttonDown'.
    """
    #  reads the data member uint QWidgetResizeHandler::buttonDown
    return self.uglySide.call(
        'ritual_get_20QWidgetResizeHandler10buttonDown',
    )

  @active.GET
  def _getActive(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetResizeHandler::active'.
    """
    #  reads the data member uint QWidgetResizeHandler::active
    return self.uglySide.call('ritual_get_20QWidgetResizeHandler6active')

  @enabled.GET
  def _getEnabled(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetResizeHandler::enabled'.
    """
    #  reads the data member uint QWidgetResizeHandler::enabled
    return self.uglySide.call('ritual_get_20QWidgetResizeHandler7enabled')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWidgetResizeHandler::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetresizehandler.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWidgetResizeHandler::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QWidgetResizeHandler10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QWidgetResizeHandler::isEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetresizehandler.html#isEnabled
    """
    #  bool QWidgetResizeHandler::isEnabled() const
    return self.uglySide.call('ritual_ZNK20QWidgetResizeHandler9isEnabledEv')

  def isButtonDown(self) -> bool:
    """
    Calls Qt's 'bool QWidgetResizeHandler::isButtonDown() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetresizehandler.html#isButtonDown
    """
    #  bool QWidgetResizeHandler::isButtonDown() const
    return self.uglySide.call(
        'ritual_ZNK20QWidgetResizeHandler12isButtonDownEv',
    )

  def isResizing(self) -> bool:
    """
    Calls Qt's 'bool QWidgetResizeHandler::isResizing() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetresizehandler.html#isResizing
    """
    #  bool QWidgetResizeHandler::isResizing() const
    return self.uglySide.call(
        'ritual_ZNK20QWidgetResizeHandler10isResizingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @widget.SET
  def _setWidget(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget * QWidgetResizeHandler::widget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('widget', value, QWidget, NoneType)
    #  writes the data member QWidget * QWidgetResizeHandler::widget
    self.uglySide.call(
        'ritual_set_20QWidgetResizeHandler6widget', self._addressOf(value),
    )

  @childWidget.SET
  def _setChildWidget(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget * QWidgetResizeHandler::childWidget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('childWidget', value, QWidget, NoneType)
    #  writes the data member QWidget * QWidgetResizeHandler::childWidget
    self.uglySide.call(
        'ritual_set_20QWidgetResizeHandler11childWidget',
        self._addressOf(value),
    )

  @moveOffset.SET
  def _setMoveOffset(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QWidgetResizeHandler::moveOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('moveOffset', value, QPoint)
    #  writes the data member QPoint QWidgetResizeHandler::moveOffset
    self.uglySide.call(
        'ritual_set_20QWidgetResizeHandler10moveOffset',
        self._valueOf(value),
    )

  @invertedMoveOffset.SET
  def _setInvertedMoveOffset(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QWidgetResizeHandler::invertedMoveOffset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('invertedMoveOffset', value, QPoint)
    #  writes the data member QPoint QWidgetResizeHandler::invertedMoveOffset
    self.uglySide.call(
        'ritual_set_20QWidgetResizeHandler18invertedMoveOffset',
        self._valueOf(value),
    )

  @mode.SET
  def _setMode(self, value: MousePosition) -> None:
    """
    Writes Qt's data member 'QWidgetResizeHandler::MousePosition
    QWidgetResizeHandler::mode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QWidgetResizeHandler.MousePosition):
      raise TypeException('mode', value, QWidgetResizeHandler.MousePosition)
    #  writes the data member MousePosition QWidgetResizeHandler::mode
    self.uglySide.call('ritual_set_20QWidgetResizeHandler4mode', value.value)

  @fw.SET
  def _setFw(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWidgetResizeHandler::fw'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fw', value, int)
    #  writes the data member int QWidgetResizeHandler::fw
    self.uglySide.call('ritual_set_20QWidgetResizeHandler2fw', value)

  @extrahei.SET
  def _setExtrahei(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWidgetResizeHandler::extrahei'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('extrahei', value, int)
    #  writes the data member int QWidgetResizeHandler::extrahei
    self.uglySide.call('ritual_set_20QWidgetResizeHandler8extrahei', value)

  @range.SET
  def _setRange(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWidgetResizeHandler::range'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('range', value, int)
    #  writes the data member int QWidgetResizeHandler::range
    self.uglySide.call('ritual_set_20QWidgetResizeHandler5range', value)

  @buttonDown.SET
  def _setButtonDown(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetResizeHandler::buttonDown'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('buttonDown', value, int)
    #  writes the data member uint QWidgetResizeHandler::buttonDown
    self.uglySide.call(
        'ritual_set_20QWidgetResizeHandler10buttonDown', value,
    )

  @active.SET
  def _setActive(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetResizeHandler::active'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('active', value, int)
    #  writes the data member uint QWidgetResizeHandler::active
    self.uglySide.call('ritual_set_20QWidgetResizeHandler6active', value)

  @enabled.SET
  def _setEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetResizeHandler::enabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('enabled', value, int)
    #  writes the data member uint QWidgetResizeHandler::enabled
    self.uglySide.call('ritual_set_20QWidgetResizeHandler7enabled', value)

  @overload(bool)
  def setEnabled(self, b: bool) -> None:
    """
    Calls Qt's 'void QWidgetResizeHandler::setEnabled(bool b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetresizehandler.html#setEnabled

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QWidgetResizeHandler::setEnabled(bool b)
    self.uglySide.call('ritual_ZN20QWidgetResizeHandler10setEnabledEb', b)

  @overload(int)
  def setExtraHeight(self, h: int) -> None:
    """
    Calls Qt's 'void QWidgetResizeHandler::setExtraHeight(int h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetresizehandler.html#setExtraHeight

    Parameters
    ----------

    h : int
      Passed on as it is.
    """
    #  void QWidgetResizeHandler::setExtraHeight(int h)
    self.uglySide.call(
        'ritual_ZN20QWidgetResizeHandler14setExtraHeightEi', h,
    )

  @overload(int)
  def setFrameWidth(self, w: int) -> None:
    """
    Calls Qt's 'void QWidgetResizeHandler::setFrameWidth(int w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetresizehandler.html#setFrameWidth

    Parameters
    ----------

    w : int
      Passed on as it is.
    """
    #  void QWidgetResizeHandler::setFrameWidth(int w)
    self.uglySide.call('ritual_ZN20QWidgetResizeHandler13setFrameWidthEi', w)

  @overload(MousePosition)
  def setMouseCursor(self, m: MousePosition) -> None:
    """
    Calls Qt's 'void QWidgetResizeHandler::setMouseCursor(MousePosition m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetresizehandler.html#setMouseCursor

    Parameters
    ----------

    m : MousePosition
      Passed on as its number.
    """
    #  void QWidgetResizeHandler::setMouseCursor(MousePosition m)
    self.uglySide.call(
        'ritual_ZN20QWidgetResizeHandler14setMouseCursorENS_13MousePosition'
        'E',
        m.value,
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
    Qt's 'QWidgetResizeHandler::QWidgetResizeHandler(QWidget *parent, QWidget
    *cw)': leans on 'vtable for QWidgetResizeHandler', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QWidgetResizeHandler.__init__' has no cute function yet. Qt's "
        "'QWidgetResizeHandler::QWidgetResizeHandler(QWidget *parent, "
        "QWidget *cw)': leans on 'vtable for QWidgetResizeHandler', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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

  def activate(self) -> None:
    """
    Calls Qt's 'void QWidgetResizeHandler::activate()'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetresizehandler.html#activate
    """
    #  void QWidgetResizeHandler::activate()
    self.uglySide.call('ritual_ZN20QWidgetResizeHandler8activateEv')

  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def eventFilter(self, o: Optional[QObject], e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QWidgetResizeHandler::eventFilter(QObject *o, QEvent
    *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetresizehandler.html#eventFilter

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QWidgetResizeHandler::eventFilter(QObject *o, QEvent *e)
    return self.uglySide.call(
        'ritual_ZN20QWidgetResizeHandler11eventFilterEP7QObjectP6QEvent',
        self._addressOf(o, 'QObject'), self._addressOf(e),
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseMoveEvent(self, e: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QWidgetResizeHandler::mouseMoveEvent(QMouseEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetresizehandler.html#mouseMoveEvent

    Parameters
    ----------

    e : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetResizeHandler::mouseMoveEvent(QMouseEvent *e)
    self.uglySide.call(
        'ritual_ZN20QWidgetResizeHandler14mouseMoveEventEP11QMouseEvent',
        self._addressOf(e),
    )

  @staticmethod
  def doResize(*__, **_) -> Never:
    """
    Qt's 'void QWidgetResizeHandler::doResize()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'resizeHorizontalDirectionFixed'.
    """
    raise NotImplementedError(
        "'QWidgetResizeHandler.doResize' has no cute function yet. Qt's "
        "'void QWidgetResizeHandler::doResize()': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier "
        "'resizeHorizontalDirectionFixed'.")

  @staticmethod
  def keyPressEvent(*__, **_) -> Never:
    """
    Qt's 'void QWidgetResizeHandler::keyPressEvent(QKeyEvent *e)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'resizeHorizontalDirectionFixed'.
    """
    raise NotImplementedError(
        "'QWidgetResizeHandler.keyPressEvent' has no cute function yet. "
        "Qt's 'void QWidgetResizeHandler::keyPressEvent(QKeyEvent *e)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'resizeHorizontalDirectionFixed'.")
