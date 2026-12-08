"""
QQuickTableViewSectionDragHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktableview_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTableViewSectionDragHandler to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import Qt
from . import QQuickTableViewPointerHandler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QEventPoint, QPointerEvent
  from . import QQuickDragEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEventPoint = WAIT['QEventPoint']
  QPointerEvent = WAIT['QPointerEvent']
  QQuickDragEvent = WAIT['QQuickDragEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTableViewSectionDragHandler(QQuickTableViewPointerHandler):
  """
  The cute side of Qt's QQuickTableViewSectionDragHandler: a plain Python
  object standing in front of one C++ QQuickTableViewSectionDragHandler.

  It is built on the cute 'QQuickTableViewPointerHandler', as Qt's
  QQuickTableViewSectionDragHandler is built on Qt's
  QQuickTableViewPointerHandler, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTableViewSectionDragHandler that has a ritual
  and that Python can call so far, 9 names in all: 'metaObject',
  'grabSection', 'handleDrag', 'handleDrop', 'handleDragDropAction',
  'setSectionOrientation', 'handleEventPoint', 'resetDragData',
  'resetSectionOverlay'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQuickTableViewSectionDragHandler that Python can read are attributes, 8 in
  all: 'm_grabResult', 'm_drag', 'm_source', 'm_destination', 'm_dropArea',
  'm_sectionOrientation', 'm_dragPoint', 'm_step'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickTableViewSectionDragHandler::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QQuickTableViewSectionDragHandler::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'QQuickTableViewSectionDragHandler::~QQuickTableViewSectionDragHandler(
    )': the destructor: Python never removes a C++
    QQuickTableViewSectionDragHandler.
  - Qt's 'writes the data member QSharedPointer<QQuickItemGrabResult>
    QQuickTableViewSectionDragHandler::m_grabResult': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QDrag>
    QQuickTableViewSectionDragHandler::m_drag': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickDropArea>
    QQuickTableViewSectionDragHandler::m_dropArea': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 16 functions Qt declares: 2 not a gap; 2 leans on
  'QQuickTableViewSectionDragHandler.

  What to expect
  --------------

  - The C++ QQuickTableViewSectionDragHandler is created at the first use,
    not by 'QQuickTableViewSectionDragHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTableViewSectionDragHandler.
  - Qt tells when it has removed the C++ QQuickTableViewSectionDragHandler.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickTableViewSectionDragHandler that has no cute
    function yet, '__init__', holds a function that raises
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
  __qt_class__ = 'QQuickTableViewSectionDragHandler'

  #  A C++ QQuickTableViewSectionDragHandler Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTableViewSectionDragHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTableViewSectionDragHandler, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_grabResult = Field()
  m_drag = Field()
  m_source = Field()
  m_destination = Field()
  m_dropArea = Field()
  m_sectionOrientation = Field()
  m_dragPoint = Field()
  m_step = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_grabResult.GET
  def _getM_grabResult(self) -> Optional[QQuickItemGrabResult]:
    """
    Reads Qt's data member 'QSharedPointer<QQuickItemGrabResult>
    QQuickTableViewSectionDragHandler::m_grabResult'.
    """
    #  reads the data member QSharedPointer<QQuickItemGrabResult>
    #      QQuickTableViewSectionDragHandler::m_grabResult
    address = self.uglySide.call(
        'ritual_get_33QQuickTableViewSectionDragHandler12m_grabResult',
    )
    from . import QQuickItemGrabResult
    return QQuickItemGrabResult._cuteShared(
        address,
        'QtQuick',
        'QQuickTableViewSectionDragHandler__qsp_QQuickItemGrabResult')

  @m_drag.GET
  def _getM_drag(self) -> Optional[QDrag]:
    """
    Reads Qt's data member 'QPointer<QDrag>
    QQuickTableViewSectionDragHandler::m_drag'.
    """
    #  reads the data member QPointer<QDrag>
    #      QQuickTableViewSectionDragHandler::m_drag
    address = self.uglySide.call(
        'ritual_get_33QQuickTableViewSectionDragHandler6m_drag',
    )
    from ..QtGui import QDrag
    return QDrag._cuteAt(address)

  @m_source.GET
  def _getM_source(self) -> int:
    """
    Reads Qt's data member 'int QQuickTableViewSectionDragHandler::m_source'.
    """
    #  reads the data member int QQuickTableViewSectionDragHandler::m_source
    return self.uglySide.call(
        'ritual_get_33QQuickTableViewSectionDragHandler8m_source',
    )

  @m_destination.GET
  def _getM_destination(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickTableViewSectionDragHandler::m_destination'.
    """
    #  reads the data member int
    #      QQuickTableViewSectionDragHandler::m_destination
    return self.uglySide.call(
        'ritual_get_33QQuickTableViewSectionDragHandler13m_destination',
    )

  @m_dropArea.GET
  def _getM_dropArea(self) -> Optional[QQuickDropArea]:
    """
    Reads Qt's data member 'QPointer<QQuickDropArea>
    QQuickTableViewSectionDragHandler::m_dropArea'.
    """
    #  reads the data member QPointer<QQuickDropArea>
    #      QQuickTableViewSectionDragHandler::m_dropArea
    address = self.uglySide.call(
        'ritual_get_33QQuickTableViewSectionDragHandler10m_dropArea',
    )
    from . import QQuickDropArea
    return QQuickDropArea._cuteAt(address)

  @m_sectionOrientation.GET
  def _getM_sectionOrientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation
    QQuickTableViewSectionDragHandler::m_sectionOrientation'.
    """
    #  reads the data member Qt::Orientation
    #      QQuickTableViewSectionDragHandler::m_sectionOrientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_33QQuickTableViewSectionDragHandler20m_sectionOrientati'
        'on',
    ))

  @m_dragPoint.GET
  def _getM_dragPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QQuickTableViewSectionDragHandler::m_dragPoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickTableViewSectionDragHandler. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF
    #      QQuickTableViewSectionDragHandler::m_dragPoint
    address = self.uglySide.call(
        'ritual_get_33QQuickTableViewSectionDragHandler11m_dragPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_step.GET
  def _getM_step(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QQuickTableViewSectionDragHandler::m_step'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTableViewSectionDragHandler. It keeps this
    object alive while it is held.
    """
    #  reads the data member QSizeF QQuickTableViewSectionDragHandler::m_step
    address = self.uglySide.call(
        'ritual_get_33QQuickTableViewSectionDragHandler6m_step',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQuickTableViewSectionDragHandler::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewsectiondraghandler.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickTableViewSectionDragHandler::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK33QQuickTableViewSectionDragHandler10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickTableViewSectionDragHandler::m_source'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_source', value, int)
    #  writes the data member int QQuickTableViewSectionDragHandler::m_source
    self.uglySide.call(
        'ritual_set_33QQuickTableViewSectionDragHandler8m_source', value,
    )

  @m_destination.SET
  def _setM_destination(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickTableViewSectionDragHandler::m_destination'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_destination', value, int)
    #  writes the data member int
    #      QQuickTableViewSectionDragHandler::m_destination
    self.uglySide.call(
        'ritual_set_33QQuickTableViewSectionDragHandler13m_destination',
        value,
    )

  @m_sectionOrientation.SET
  def _setM_sectionOrientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QQuickTableViewSectionDragHandler::m_sectionOrientation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('m_sectionOrientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation
    #      QQuickTableViewSectionDragHandler::m_sectionOrientation
    self.uglySide.call(
        'ritual_set_33QQuickTableViewSectionDragHandler20m_sectionOrientati'
        'on',
        value.value,
    )

  @m_dragPoint.SET
  def _setM_dragPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickTableViewSectionDragHandler::m_dragPoint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_dragPoint', value, QPointF)
    #  writes the data member QPointF
    #      QQuickTableViewSectionDragHandler::m_dragPoint
    self.uglySide.call(
        'ritual_set_33QQuickTableViewSectionDragHandler11m_dragPoint',
        self._valueOf(value, 'QPointF'),
    )

  @m_step.SET
  def _setM_step(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF
    QQuickTableViewSectionDragHandler::m_step'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_step', value, QSizeF)
    #  writes the data member QSizeF
    #      QQuickTableViewSectionDragHandler::m_step
    self.uglySide.call(
        'ritual_set_33QQuickTableViewSectionDragHandler6m_step',
        self._valueOf(value),
    )

  @overload(Qt.Orientation)
  def setSectionOrientation(self, orientation: Qt.Orientation) -> None:
    """
    Calls Qt's 'void
    QQuickTableViewSectionDragHandler::setSectionOrientation(Qt::Orientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewsectiondraghandler.html

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  void QQuickTableViewSectionDragHandler::setSectionOrientation(Qt::
    #      Orientation orientation)
    self.uglySide.call(
        'ritual_ZN33QQuickTableViewSectionDragHandler21setSectionOrientatio'
        'nEN2Qt11OrientationE',
        orientation.value,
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
    Qt's
    'QQuickTableViewSectionDragHandler::QQuickTableViewSectionDragHandler(
    QQuickTableView *view)': leans on
    'QQuickTableViewSectionDragHandler::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTableViewSectionDragHandler.__init__' has no cute function "
        "yet. Qt's "
        "'QQuickTableViewSectionDragHandler::QQuickTableViewSectionDragHandl"
        "er(QQuickTableView *view)': leans on "
        "'QQuickTableViewSectionDragHandler::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  def grabSection(self) -> None:
    """
    Calls Qt's 'void QQuickTableViewSectionDragHandler::grabSection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewsectiondraghandler.html#grabSection
    """
    #  void QQuickTableViewSectionDragHandler::grabSection()
    self.uglySide.call(
        'ritual_ZN33QQuickTableViewSectionDragHandler11grabSectionEv',
    )

  @overload(QQuickDragEvent)
  @overload(NoneType)
  def handleDrag(self, event: Optional[QQuickDragEvent]) -> None:
    """
    Calls Qt's 'void
    QQuickTableViewSectionDragHandler::handleDrag(QQuickDragEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewsectiondraghandler.html#handleDrag

    Parameters
    ----------

    event : Optional[QQuickDragEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTableViewSectionDragHandler::handleDrag(QQuickDragEvent
    #      *event)
    self.uglySide.call(
        'ritual_ZN33QQuickTableViewSectionDragHandler10handleDragEP15QQuick'
        'DragEvent',
        self._addressOf(event),
    )

  @overload(QQuickDragEvent)
  @overload(NoneType)
  def handleDrop(self, event: Optional[QQuickDragEvent]) -> None:
    """
    Calls Qt's 'void
    QQuickTableViewSectionDragHandler::handleDrop(QQuickDragEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewsectiondraghandler.html#handleDrop

    Parameters
    ----------

    event : Optional[QQuickDragEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTableViewSectionDragHandler::handleDrop(QQuickDragEvent
    #      *event)
    self.uglySide.call(
        'ritual_ZN33QQuickTableViewSectionDragHandler10handleDropEP15QQuick'
        'DragEvent',
        self._addressOf(event),
    )

  @overload(Qt.DropAction)
  def handleDragDropAction(self, action: Qt.DropAction) -> None:
    """
    Calls Qt's 'void
    QQuickTableViewSectionDragHandler::handleDragDropAction(Qt::DropAction
    action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewsectiondraghandler.html

    Parameters
    ----------

    action : Qt.DropAction
      Passed on as its number.
    """
    #  void QQuickTableViewSectionDragHandler::handleDragDropAction(Qt::
    #      DropAction action)
    self.uglySide.call(
        'ritual_ZN33QQuickTableViewSectionDragHandler20handleDragDropAction'
        'EN2Qt10DropActionE',
        action.value,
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
    QQuickTableViewSectionDragHandler::handleEventPoint(QPointerEvent *event,
    QEventPoint &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewsectiondraghandler.html

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickTableViewSectionDragHandler::handleEventPoint(QPointerEvent
    #      *event, QEventPoint &point)
    self.uglySide.call(
        'ritual_ZN33QQuickTableViewSectionDragHandler16handleEventPointEP13'
        'QPointerEventR11QEventPoint',
        self._addressOf(event), self._addressOf(point),
    )

  def resetDragData(self) -> None:
    """
    Calls Qt's 'void QQuickTableViewSectionDragHandler::resetDragData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewsectiondraghandler.html
    """
    #  void QQuickTableViewSectionDragHandler::resetDragData()
    self.uglySide.call(
        'ritual_ZN33QQuickTableViewSectionDragHandler13resetDragDataEv',
    )

  def resetSectionOverlay(self) -> None:
    """
    Calls Qt's 'void
    QQuickTableViewSectionDragHandler::resetSectionOverlay()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewsectiondraghandler.html
    """
    #  void QQuickTableViewSectionDragHandler::resetSectionOverlay()
    self.uglySide.call(
        'ritual_ZN33QQuickTableViewSectionDragHandler19resetSectionOverlayE'
        'v',
    )
