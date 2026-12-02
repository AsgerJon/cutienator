"""
QQuickTableViewResizeHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktableview_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTableViewResizeHandler to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtGui import QPointingDevice
from . import QQuickPointerHandler, QQuickTableViewPointerHandler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QEventPoint, QPointerEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEventPoint = WAIT['QEventPoint']
  QPointerEvent = WAIT['QPointerEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTableViewResizeHandler(QQuickTableViewPointerHandler):
  """
  The cute side of Qt's QQuickTableViewResizeHandler: a plain Python object
  standing in front of one C++ QQuickTableViewResizeHandler.

  It is built on the cute 'QQuickTableViewPointerHandler', as Qt's
  QQuickTableViewResizeHandler is built on Qt's
  QQuickTableViewPointerHandler, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTableViewResizeHandler that has a ritual and
  that Python can call so far, 5 names in all: 'metaObject', 'updateState',
  'updateDrag', 'handleEventPoint', 'onGrabChanged'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QQuickTableViewResizeHandler that Python can read
  are attributes, 6 in all: 'm_row', 'm_rowStartY', 'm_rowStartHeight',
  'm_column', 'm_columnStartX', 'm_columnStartWidth'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickTableViewResizeHandler::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QQuickTableViewResizeHandler::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 2 not a gap; 2 leans on
  'QQuickTableViewResizeHandler.

  What to expect
  --------------

  - The C++ QQuickTableViewResizeHandler is created at the first use, not by
    'QQuickTableViewResizeHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTableViewResizeHandler.
  - Qt tells when it has removed the C++ QQuickTableViewResizeHandler. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickTableViewResizeHandler that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTableViewResizeHandler'

  #  A C++ QQuickTableViewResizeHandler Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTableViewResizeHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTableViewResizeHandler, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_row = Field()
  m_rowStartY = Field()
  m_rowStartHeight = Field()
  m_column = Field()
  m_columnStartX = Field()
  m_columnStartWidth = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_row.GET
  def _getM_row(self) -> int:
    """
    Reads Qt's data member 'int QQuickTableViewResizeHandler::m_row'.
    """
    #  reads the data member int QQuickTableViewResizeHandler::m_row
    return self.uglySide.call(
        'ritual_get_28QQuickTableViewResizeHandler5m_row',
    )

  @m_rowStartY.GET
  def _getM_rowStartY(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickTableViewResizeHandler::m_rowStartY'.
    """
    #  reads the data member qreal QQuickTableViewResizeHandler::m_rowStartY
    return self.uglySide.call(
        'ritual_get_28QQuickTableViewResizeHandler11m_rowStartY',
    )

  @m_rowStartHeight.GET
  def _getM_rowStartHeight(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickTableViewResizeHandler::m_rowStartHeight'.
    """
    #  reads the data member qreal
    #      QQuickTableViewResizeHandler::m_rowStartHeight
    return self.uglySide.call(
        'ritual_get_28QQuickTableViewResizeHandler16m_rowStartHeight',
    )

  @m_column.GET
  def _getM_column(self) -> int:
    """
    Reads Qt's data member 'int QQuickTableViewResizeHandler::m_column'.
    """
    #  reads the data member int QQuickTableViewResizeHandler::m_column
    return self.uglySide.call(
        'ritual_get_28QQuickTableViewResizeHandler8m_column',
    )

  @m_columnStartX.GET
  def _getM_columnStartX(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickTableViewResizeHandler::m_columnStartX'.
    """
    #  reads the data member qreal
    #      QQuickTableViewResizeHandler::m_columnStartX
    return self.uglySide.call(
        'ritual_get_28QQuickTableViewResizeHandler14m_columnStartX',
    )

  @m_columnStartWidth.GET
  def _getM_columnStartWidth(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickTableViewResizeHandler::m_columnStartWidth'.
    """
    #  reads the data member qreal
    #      QQuickTableViewResizeHandler::m_columnStartWidth
    return self.uglySide.call(
        'ritual_get_28QQuickTableViewResizeHandler18m_columnStartWidth',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickTableViewResizeHandler::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewresizehandler.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickTableViewResizeHandler::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK28QQuickTableViewResizeHandler10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_row.SET
  def _setM_row(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTableViewResizeHandler::m_row'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_row', value, int)
    #  writes the data member int QQuickTableViewResizeHandler::m_row
    self.uglySide.call(
        'ritual_set_28QQuickTableViewResizeHandler5m_row', value,
    )

  @m_rowStartY.SET
  def _setM_rowStartY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickTableViewResizeHandler::m_rowStartY'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rowStartY', value, int, float)
    #  writes the data member qreal QQuickTableViewResizeHandler::m_rowStartY
    self.uglySide.call(
        'ritual_set_28QQuickTableViewResizeHandler11m_rowStartY', value,
    )

  @m_rowStartHeight.SET
  def _setM_rowStartHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickTableViewResizeHandler::m_rowStartHeight'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rowStartHeight', value, int, float)
    #  writes the data member qreal
    #      QQuickTableViewResizeHandler::m_rowStartHeight
    self.uglySide.call(
        'ritual_set_28QQuickTableViewResizeHandler16m_rowStartHeight', value,
    )

  @m_column.SET
  def _setM_column(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTableViewResizeHandler::m_column'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_column', value, int)
    #  writes the data member int QQuickTableViewResizeHandler::m_column
    self.uglySide.call(
        'ritual_set_28QQuickTableViewResizeHandler8m_column', value,
    )

  @m_columnStartX.SET
  def _setM_columnStartX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickTableViewResizeHandler::m_columnStartX'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_columnStartX', value, int, float)
    #  writes the data member qreal
    #      QQuickTableViewResizeHandler::m_columnStartX
    self.uglySide.call(
        'ritual_set_28QQuickTableViewResizeHandler14m_columnStartX', value,
    )

  @m_columnStartWidth.SET
  def _setM_columnStartWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickTableViewResizeHandler::m_columnStartWidth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_columnStartWidth', value, int, float)
    #  writes the data member qreal
    #      QQuickTableViewResizeHandler::m_columnStartWidth
    self.uglySide.call(
        'ritual_set_28QQuickTableViewResizeHandler18m_columnStartWidth',
        value,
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
    Qt's 'QQuickTableViewResizeHandler::QQuickTableViewResizeHandler(
    QQuickTableView *view)': leans on
    'QQuickTableViewResizeHandler::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTableViewResizeHandler.__init__' has no cute function yet. "
        "Qt's "
        "'QQuickTableViewResizeHandler::QQuickTableViewResizeHandler(QQuickT"
        "ableView *view)': leans on "
        "'QQuickTableViewResizeHandler::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  @overload(QEventPoint)
  def updateState(self, point: QEventPoint) -> None:
    """
    Calls Qt's 'void QQuickTableViewResizeHandler::updateState(QEventPoint
    &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewresizehandler.html#updateState

    Parameters
    ----------

    point : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickTableViewResizeHandler::updateState(QEventPoint &point)
    self.uglySide.call(
        'ritual_ZN28QQuickTableViewResizeHandler11updateStateER11QEventPoin'
        't',
        self._addressOf(point),
    )

  @overload(QPointerEvent, QEventPoint)
  @overload(NoneType, QEventPoint)
  def updateDrag(
      self,
      event: Optional[QPointerEvent],
      point: QEventPoint,
  ) -> None:
    """
    Calls Qt's 'void QQuickTableViewResizeHandler::updateDrag(QPointerEvent
    *event, QEventPoint &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewresizehandler.html#updateDrag

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickTableViewResizeHandler::updateDrag(QPointerEvent *event,
    #      QEventPoint &point)
    self.uglySide.call(
        'ritual_ZN28QQuickTableViewResizeHandler10updateDragEP13QPointerEve'
        'ntR11QEventPoint',
        self._addressOf(event), self._addressOf(point),
    )

  @overload(QPointerEvent, QEventPoint)
  @overload(NoneType, QEventPoint)
  def handleEventPoint(
      self,
      event: Optional[QPointerEvent],
      point: QEventPoint,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickTableViewResizeHandler::handleEventPoint(QPointerEvent *event,
    QEventPoint &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewresizehandler.html#handleEventPoint

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickTableViewResizeHandler::handleEventPoint(QPointerEvent
    #      *event, QEventPoint &point)
    self.uglySide.call(
        'ritual_ZN28QQuickTableViewResizeHandler16handleEventPointEP13QPoin'
        'terEventR11QEventPoint',
        self._addressOf(event), self._addressOf(point),
    )

  @overload(
      QQuickPointerHandler, QPointingDevice.GrabTransition, QPointerEvent,
      QEventPoint,
  )
  @overload(
      QQuickPointerHandler, QPointingDevice.GrabTransition, NoneType,
      QEventPoint,
  )
  @overload(
      NoneType, QPointingDevice.GrabTransition, QPointerEvent, QEventPoint,
  )
  @overload(NoneType, QPointingDevice.GrabTransition, NoneType, QEventPoint)
  def onGrabChanged(
      self,
      grabber: Optional[QQuickPointerHandler],
      transition: QPointingDevice.GrabTransition,
      ev: Optional[QPointerEvent],
      point: QEventPoint,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickTableViewResizeHandler::onGrabChanged(QQuickPointerHandler
    *grabber, QPointingDevice::GrabTransition transition, QPointerEvent *ev,
    QEventPoint &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewresizehandler.html#onGrabChanged

    Parameters
    ----------

    grabber : Optional[QQuickPointerHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    transition : QPointingDevice.GrabTransition
      Passed on as its number.

    ev : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickTableViewResizeHandler::onGrabChanged(QQuickPointerHandler
    #      *grabber, QPointingDevice::GrabTransition transition,
    #      QPointerEvent *ev, QEventPoint &point)
    ritual = (
        'ritual_ZN28QQuickTableViewResizeHandler13onGrabChangedEP20QQuickPo'
        'interHandlerN15QPointingDevice14GrabTransitionEP13QPointerEventR11'
        'QEventPoint')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QQuickTableViewResizeHandler13onGrabChangedEP20QQ'
          'uickPointerHandlerN15QPointingDevice14GrabTransitionEP13QPointer'
          'EventR11QEventPoint')
    self.uglySide.call(
        ritual,
        self._addressOf(grabber), transition.value, self._addressOf(ev),
        self._addressOf(point),
    )
