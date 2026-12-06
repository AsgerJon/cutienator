"""
QGraphicsProxyWidgetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsproxywidget_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGraphicsProxyWidgetPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QGraphicsWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPointF
  from ..QtGui import QKeyEvent
  from . import QGraphicsProxyWidget, QGraphicsSceneHoverEvent
  from . import QGraphicsSceneMouseEvent, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsSceneHoverEvent = WAIT['QGraphicsSceneHoverEvent']
  QGraphicsSceneMouseEvent = WAIT['QGraphicsSceneMouseEvent']
  QKeyEvent = WAIT['QKeyEvent']
  QPointF = WAIT['QPointF']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsProxyWidgetPrivate(QGraphicsWidgetPrivate):
  """
  The cute side of Qt's QGraphicsProxyWidgetPrivate: a plain Python object
  standing in front of one C++ QGraphicsProxyWidgetPrivate.

  It is built on the cute 'QGraphicsWidgetPrivate', as Qt's
  QGraphicsProxyWidgetPrivate is built on Qt's QGraphicsWidgetPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsProxyWidgetPrivate that has a ritual and
  that Python can call so far, 14 names in all: 'q_func', 'init',
  'sendWidgetMouseEvent', 'sendWidgetKeyEvent', 'setWidget_helper',
  'removeSubFocusHelper', '_q_removeWidgetSlot', 'embedSubWindow',
  'unembedSubWindow', 'isProxyWidget', 'updateWidgetGeometryFromProxy',
  'updateProxyGeometryFromWidget',
  'updateProxyInputMethodAcceptanceFromWidget', 'mapToReceiver'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QGraphicsProxyWidgetPrivate that Python can read are attributes, 14 in all:
  'widget', 'lastWidgetUnderMouse', 'embeddedMouseGrabber', 'dragDropWidget',
  'lastDropAction', 'posChangeMode', 'sizeChangeMode', 'visibleChangeMode',
  'enabledChangeMode', 'styleChangeMode', 'paletteChangeMode',
  'tooltipChangeMode', 'focusFromWidgetToProxy', 'proxyIsGivingFocus'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsProxyWidget *QGraphicsProxyWidgetPrivate::q_func()
    const': takes in Python what 'QGraphicsProxyWidget
    *QGraphicsProxyWidgetPrivate::q_func()' takes.
  - Qt's 'QGraphicsProxyWidgetPrivate::~QGraphicsProxyWidgetPrivate()': the
    destructor: Python never removes a C++ QGraphicsProxyWidgetPrivate.
  - Qt's 'writes the data member QPointer<QWidget>
    QGraphicsProxyWidgetPrivate::widget': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    QGraphicsProxyWidgetPrivate::lastWidgetUnderMouse': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    QGraphicsProxyWidgetPrivate::embeddedMouseGrabber': a data member of a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 19 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QGraphicsProxyWidgetPrivate is created at the first use, not by
    'QGraphicsProxyWidgetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsProxyWidgetPrivate.
  - Each name of Qt's QGraphicsProxyWidgetPrivate that has no cute function
    yet, 'findFocusChild', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QGraphicsProxyWidgetPrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class ChangeMode(CuteNum):
    """
    The enum 'QGraphicsProxyWidgetPrivate::ChangeMode' of Qt, with the 3
    names Qt gives in it.
    """

    NoMode = Kee[int](0)
    ProxyToWidgetMode = Kee[int](1)
    WidgetToProxyMode = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsProxyWidgetPrivate'

  #  A C++ QGraphicsProxyWidgetPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsProxyWidgetPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsProxyWidgetPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  widget = Field()
  lastWidgetUnderMouse = Field()
  embeddedMouseGrabber = Field()
  dragDropWidget = Field()
  lastDropAction = Field()
  posChangeMode = Field()
  sizeChangeMode = Field()
  visibleChangeMode = Field()
  enabledChangeMode = Field()
  styleChangeMode = Field()
  paletteChangeMode = Field()
  tooltipChangeMode = Field()
  focusFromWidgetToProxy = Field()
  proxyIsGivingFocus = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @widget.GET
  def _getWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    QGraphicsProxyWidgetPrivate::widget'.
    """
    #  reads the data member QPointer<QWidget>
    #      QGraphicsProxyWidgetPrivate::widget
    address = self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate6widget',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @lastWidgetUnderMouse.GET
  def _getLastWidgetUnderMouse(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    QGraphicsProxyWidgetPrivate::lastWidgetUnderMouse'.
    """
    #  reads the data member QPointer<QWidget>
    #      QGraphicsProxyWidgetPrivate::lastWidgetUnderMouse
    address = self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate20lastWidgetUnderMouse',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @embeddedMouseGrabber.GET
  def _getEmbeddedMouseGrabber(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    QGraphicsProxyWidgetPrivate::embeddedMouseGrabber'.
    """
    #  reads the data member QPointer<QWidget>
    #      QGraphicsProxyWidgetPrivate::embeddedMouseGrabber
    address = self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate20embeddedMouseGrabber',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @dragDropWidget.GET
  def _getDragDropWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget *
    QGraphicsProxyWidgetPrivate::dragDropWidget'.
    """
    #  reads the data member QWidget *
    #      QGraphicsProxyWidgetPrivate::dragDropWidget
    address = self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate14dragDropWidget',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @lastDropAction.GET
  def _getLastDropAction(self) -> Qt.DropAction:
    """
    Reads Qt's data member 'Qt::DropAction
    QGraphicsProxyWidgetPrivate::lastDropAction'.
    """
    #  reads the data member Qt::DropAction
    #      QGraphicsProxyWidgetPrivate::lastDropAction
    return Qt.DropAction(self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate14lastDropAction',
    ))

  @posChangeMode.GET
  def _getPosChangeMode(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::posChangeMode'.
    """
    #  reads the data member quint32
    #      QGraphicsProxyWidgetPrivate::posChangeMode
    return self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate13posChangeMode',
    )

  @sizeChangeMode.GET
  def _getSizeChangeMode(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::sizeChangeMode'.
    """
    #  reads the data member quint32
    #      QGraphicsProxyWidgetPrivate::sizeChangeMode
    return self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate14sizeChangeMode',
    )

  @visibleChangeMode.GET
  def _getVisibleChangeMode(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::visibleChangeMode'.
    """
    #  reads the data member quint32
    #      QGraphicsProxyWidgetPrivate::visibleChangeMode
    return self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate17visibleChangeMode',
    )

  @enabledChangeMode.GET
  def _getEnabledChangeMode(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::enabledChangeMode'.
    """
    #  reads the data member quint32
    #      QGraphicsProxyWidgetPrivate::enabledChangeMode
    return self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate17enabledChangeMode',
    )

  @styleChangeMode.GET
  def _getStyleChangeMode(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::styleChangeMode'.
    """
    #  reads the data member quint32
    #      QGraphicsProxyWidgetPrivate::styleChangeMode
    return self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate15styleChangeMode',
    )

  @paletteChangeMode.GET
  def _getPaletteChangeMode(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::paletteChangeMode'.
    """
    #  reads the data member quint32
    #      QGraphicsProxyWidgetPrivate::paletteChangeMode
    return self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate17paletteChangeMode',
    )

  @tooltipChangeMode.GET
  def _getTooltipChangeMode(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::tooltipChangeMode'.
    """
    #  reads the data member quint32
    #      QGraphicsProxyWidgetPrivate::tooltipChangeMode
    return self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate17tooltipChangeMode',
    )

  @focusFromWidgetToProxy.GET
  def _getFocusFromWidgetToProxy(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::focusFromWidgetToProxy'.
    """
    #  reads the data member quint32
    #      QGraphicsProxyWidgetPrivate::focusFromWidgetToProxy
    return self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate22focusFromWidgetToProxy',
    )

  @proxyIsGivingFocus.GET
  def _getProxyIsGivingFocus(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::proxyIsGivingFocus'.
    """
    #  reads the data member quint32
    #      QGraphicsProxyWidgetPrivate::proxyIsGivingFocus
    return self.uglySide.call(
        'ritual_get_27QGraphicsProxyWidgetPrivate18proxyIsGivingFocus',
    )

  def isProxyWidget(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsProxyWidgetPrivate::isProxyWidget() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html#isProxyWidget
    """
    #  bool QGraphicsProxyWidgetPrivate::isProxyWidget() const
    ritual = 'ritual_ZNK27QGraphicsProxyWidgetPrivate13isProxyWidgetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK27QGraphicsProxyWidgetPrivate13isProxyWidgetEv'
    return self.uglySide.call(ritual)

  @overload(QPointF, QWidget)
  @overload(QPointF, NoneType)
  def mapToReceiver(
      self,
      pos: QPointF,
      receiver: Optional[QWidget],
  ) -> QPointF:
    """
    Calls Qt's 'QPointF QGraphicsProxyWidgetPrivate::mapToReceiver(const
    QPointF &pos, const QWidget *receiver) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html#mapToReceiver

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    receiver : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QGraphicsProxyWidgetPrivate::mapToReceiver(const QPointF &pos,
    #      const QWidget *receiver) const
    address = self.uglySide.call(
        'ritual_ZNK27QGraphicsProxyWidgetPrivate13mapToReceiverERK7QPointFP'
        'K7QWidget',
        self._valueOf(pos, 'QPointF'), self._addressOf(receiver),
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dragDropWidget.SET
  def _setDragDropWidget(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget *
    QGraphicsProxyWidgetPrivate::dragDropWidget'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('dragDropWidget', value, QWidget, NoneType)
    #  writes the data member QWidget *
    #      QGraphicsProxyWidgetPrivate::dragDropWidget
    self.uglySide.call(
        'ritual_set_27QGraphicsProxyWidgetPrivate14dragDropWidget',
        self._addressOf(value),
    )

  @lastDropAction.SET
  def _setLastDropAction(self, value: Qt.DropAction) -> None:
    """
    Writes Qt's data member 'Qt::DropAction
    QGraphicsProxyWidgetPrivate::lastDropAction'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.DropAction):
      raise TypeException('lastDropAction', value, Qt.DropAction)
    #  writes the data member Qt::DropAction
    #      QGraphicsProxyWidgetPrivate::lastDropAction
    self.uglySide.call(
        'ritual_set_27QGraphicsProxyWidgetPrivate14lastDropAction',
        value.value,
    )

  @posChangeMode.SET
  def _setPosChangeMode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::posChangeMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('posChangeMode', value, int)
    #  writes the data member quint32
    #      QGraphicsProxyWidgetPrivate::posChangeMode
    self.uglySide.call(
        'ritual_set_27QGraphicsProxyWidgetPrivate13posChangeMode', value,
    )

  @sizeChangeMode.SET
  def _setSizeChangeMode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::sizeChangeMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sizeChangeMode', value, int)
    #  writes the data member quint32
    #      QGraphicsProxyWidgetPrivate::sizeChangeMode
    self.uglySide.call(
        'ritual_set_27QGraphicsProxyWidgetPrivate14sizeChangeMode', value,
    )

  @visibleChangeMode.SET
  def _setVisibleChangeMode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::visibleChangeMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('visibleChangeMode', value, int)
    #  writes the data member quint32
    #      QGraphicsProxyWidgetPrivate::visibleChangeMode
    self.uglySide.call(
        'ritual_set_27QGraphicsProxyWidgetPrivate17visibleChangeMode', value,
    )

  @enabledChangeMode.SET
  def _setEnabledChangeMode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::enabledChangeMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('enabledChangeMode', value, int)
    #  writes the data member quint32
    #      QGraphicsProxyWidgetPrivate::enabledChangeMode
    self.uglySide.call(
        'ritual_set_27QGraphicsProxyWidgetPrivate17enabledChangeMode', value,
    )

  @styleChangeMode.SET
  def _setStyleChangeMode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::styleChangeMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('styleChangeMode', value, int)
    #  writes the data member quint32
    #      QGraphicsProxyWidgetPrivate::styleChangeMode
    self.uglySide.call(
        'ritual_set_27QGraphicsProxyWidgetPrivate15styleChangeMode', value,
    )

  @paletteChangeMode.SET
  def _setPaletteChangeMode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::paletteChangeMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('paletteChangeMode', value, int)
    #  writes the data member quint32
    #      QGraphicsProxyWidgetPrivate::paletteChangeMode
    self.uglySide.call(
        'ritual_set_27QGraphicsProxyWidgetPrivate17paletteChangeMode', value,
    )

  @tooltipChangeMode.SET
  def _setTooltipChangeMode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::tooltipChangeMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tooltipChangeMode', value, int)
    #  writes the data member quint32
    #      QGraphicsProxyWidgetPrivate::tooltipChangeMode
    self.uglySide.call(
        'ritual_set_27QGraphicsProxyWidgetPrivate17tooltipChangeMode', value,
    )

  @focusFromWidgetToProxy.SET
  def _setFocusFromWidgetToProxy(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::focusFromWidgetToProxy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('focusFromWidgetToProxy', value, int)
    #  writes the data member quint32
    #      QGraphicsProxyWidgetPrivate::focusFromWidgetToProxy
    self.uglySide.call(
        'ritual_set_27QGraphicsProxyWidgetPrivate22focusFromWidgetToProxy',
        value,
    )

  @proxyIsGivingFocus.SET
  def _setProxyIsGivingFocus(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsProxyWidgetPrivate::proxyIsGivingFocus'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('proxyIsGivingFocus', value, int)
    #  writes the data member quint32
    #      QGraphicsProxyWidgetPrivate::proxyIsGivingFocus
    self.uglySide.call(
        'ritual_set_27QGraphicsProxyWidgetPrivate18proxyIsGivingFocus',
        value,
    )

  @overload(QWidget, bool)
  @overload(NoneType, bool)
  def setWidget_helper(
      self,
      widget: Optional[QWidget],
      autoShow: bool,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsProxyWidgetPrivate::setWidget_helper(QWidget
    *widget, bool autoShow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html#setWidget_helper

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    autoShow : bool
      Passed on as it is.
    """
    #  void QGraphicsProxyWidgetPrivate::setWidget_helper(QWidget *widget,
    #      bool autoShow)
    self.uglySide.call(
        'ritual_ZN27QGraphicsProxyWidgetPrivate16setWidget_helperEP7QWidget'
        'b',
        self._addressOf(widget), autoShow,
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
    Notes what was given, for Qt's
    'QGraphicsProxyWidgetPrivate::QGraphicsProxyWidgetPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html
    """
    #  QGraphicsProxyWidgetPrivate::QGraphicsProxyWidgetPrivate()
    self._noteCreation(QGraphicsProxyWidgetPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN27QGraphicsProxyWidgetPrivateC1Ev',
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

  def q_func(self) -> Optional[QGraphicsProxyWidget]:
    """
    Calls Qt's 'QGraphicsProxyWidget *QGraphicsProxyWidgetPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsProxyWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsProxyWidget *QGraphicsProxyWidgetPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QGraphicsProxyWidgetPrivate6q_funcEv',
    )
    from . import QGraphicsProxyWidget
    return QGraphicsProxyWidget._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QGraphicsProxyWidgetPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html#init
    """
    #  void QGraphicsProxyWidgetPrivate::init()
    self.uglySide.call('ritual_ZN27QGraphicsProxyWidgetPrivate4initEv')

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def sendWidgetMouseEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsProxyWidgetPrivate::sendWidgetMouseEvent(
    QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsProxyWidgetPrivate::sendWidgetMouseEvent(
    #      QGraphicsSceneMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN27QGraphicsProxyWidgetPrivate20sendWidgetMouseEventEP24QG'
        'raphicsSceneMouseEvent',
        self._addressOf(event),
    )

  @overload(QGraphicsSceneHoverEvent)
  def sendWidgetMouseEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsProxyWidgetPrivate::sendWidgetMouseEvent(
    QGraphicsSceneHoverEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsProxyWidgetPrivate::sendWidgetMouseEvent(
    #      QGraphicsSceneHoverEvent *event)
    self.uglySide.call(
        'ritual_ZN27QGraphicsProxyWidgetPrivate20sendWidgetMouseEventEP24QG'
        'raphicsSceneHoverEvent',
        self._addressOf(event),
    )

  @overload(QKeyEvent)
  @overload(NoneType)
  def sendWidgetKeyEvent(self, event: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void
    QGraphicsProxyWidgetPrivate::sendWidgetKeyEvent(QKeyEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html

    Parameters
    ----------

    event : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsProxyWidgetPrivate::sendWidgetKeyEvent(QKeyEvent *event)
    self.uglySide.call(
        'ritual_ZN27QGraphicsProxyWidgetPrivate18sendWidgetKeyEventEP9QKeyE'
        'vent',
        self._addressOf(event),
    )

  @overload(QWidget, Qt.FocusReason)
  @overload(NoneType, Qt.FocusReason)
  def removeSubFocusHelper(
      self,
      widget: Optional[QWidget],
      reason: Qt.FocusReason,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsProxyWidgetPrivate::removeSubFocusHelper(QWidget *widget,
    Qt::FocusReason reason)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    reason : Qt.FocusReason
      Passed on as its number.
    """
    #  void QGraphicsProxyWidgetPrivate::removeSubFocusHelper(QWidget
    #      *widget, Qt::FocusReason reason)
    self.uglySide.call(
        'ritual_ZN27QGraphicsProxyWidgetPrivate20removeSubFocusHelperEP7QWi'
        'dgetN2Qt11FocusReasonE',
        self._addressOf(widget), reason.value,
    )

  def _q_removeWidgetSlot(self) -> None:
    """
    Calls Qt's 'void QGraphicsProxyWidgetPrivate::_q_removeWidgetSlot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html
    """
    #  void QGraphicsProxyWidgetPrivate::_q_removeWidgetSlot()
    self.uglySide.call(
        'ritual_ZN27QGraphicsProxyWidgetPrivate19_q_removeWidgetSlotEv',
    )

  @overload(QWidget)
  @overload(NoneType)
  def embedSubWindow(self, subWin: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QGraphicsProxyWidgetPrivate::embedSubWindow(QWidget
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html#embedSubWindow

    Parameters
    ----------

    subWin : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsProxyWidgetPrivate::embedSubWindow(QWidget *a0)
    self.uglySide.call(
        'ritual_ZN27QGraphicsProxyWidgetPrivate14embedSubWindowEP7QWidget',
        self._addressOf(subWin),
    )

  @overload(QWidget)
  @overload(NoneType)
  def unembedSubWindow(self, subWin: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QGraphicsProxyWidgetPrivate::unembedSubWindow(QWidget
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html#unembedSubWindow

    Parameters
    ----------

    subWin : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsProxyWidgetPrivate::unembedSubWindow(QWidget *a0)
    self.uglySide.call(
        'ritual_ZN27QGraphicsProxyWidgetPrivate16unembedSubWindowEP7QWidget',
        self._addressOf(subWin),
    )

  def updateWidgetGeometryFromProxy(self) -> None:
    """
    Calls Qt's 'void
    QGraphicsProxyWidgetPrivate::updateWidgetGeometryFromProxy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html
    """
    #  void QGraphicsProxyWidgetPrivate::updateWidgetGeometryFromProxy()
    self.uglySide.call(
        'ritual_ZN27QGraphicsProxyWidgetPrivate29updateWidgetGeometryFromPr'
        'oxyEv',
    )

  def updateProxyGeometryFromWidget(self) -> None:
    """
    Calls Qt's 'void
    QGraphicsProxyWidgetPrivate::updateProxyGeometryFromWidget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html
    """
    #  void QGraphicsProxyWidgetPrivate::updateProxyGeometryFromWidget()
    self.uglySide.call(
        'ritual_ZN27QGraphicsProxyWidgetPrivate29updateProxyGeometryFromWid'
        'getEv',
    )

  def updateProxyInputMethodAcceptanceFromWidget(self) -> None:
    """
    Calls Qt's 'void
    QGraphicsProxyWidgetPrivate::updateProxyInputMethodAcceptanceFromWidget(
    )'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsproxywidgetprivate.html
    """
    #  void QGraphicsProxyWidgetPrivate::
    #      updateProxyInputMethodAcceptanceFromWidget()
    self.uglySide.call(
        'ritual_ZN27QGraphicsProxyWidgetPrivate42updateProxyInputMethodAcce'
        'ptanceFromWidgetEv',
    )

  @staticmethod
  def findFocusChild(*__, **_) -> Never:
    """
    Qt's 'QWidget *QGraphicsProxyWidgetPrivate::findFocusChild(QWidget
    *child, bool next) const': Qt's library has no name for it, and its code
    in Qt's source does not compile apart from its file: use of undeclared
    identifier 'qt_tab_all_widgets'.
    """
    raise NotImplementedError(
        "'QGraphicsProxyWidgetPrivate.findFocusChild' has no cute function "
        "yet. Qt's 'QWidget "
        "*QGraphicsProxyWidgetPrivate::findFocusChild(QWidget *child, bool "
        "next) const': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'qt_tab_all_widgets'.")
