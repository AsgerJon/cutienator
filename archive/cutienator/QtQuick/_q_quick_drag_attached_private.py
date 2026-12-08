"""
QQuickDragAttachedPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickdrag_p_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickDragAttachedPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QMap, QObjectPrivate, QStringList
from . import QQuickDrag

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QMimeData, QRectF
  from ..QtGui import QPixmap
  from . import QQuickDragAttached, QQuickGeometryChange, QQuickItem
  from . import QQuickWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QPixmap = WAIT['QPixmap']
  QQuickDragAttached = WAIT['QQuickDragAttached']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QQuickWindow = WAIT['QQuickWindow']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickDragAttachedPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickDragAttachedPrivate: a plain Python object
  standing in front of one C++ QQuickDragAttachedPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQuickDragAttachedPrivate
  is built on Qt's QObjectPrivate, and has everything that class has. Qt's
  QQuickDragAttachedPrivate is built on Qt's
  QSafeQuickItemChangeListener<QQuickDragAttachedPrivate> as well, which is
  not reflected.

  What exists
  -----------

  Every function of Qt's QQuickDragAttachedPrivate that has a ritual and that
  Python can call so far, 13 names in all: 'q_func', 'get',
  'itemGeometryChanged', 'itemParentChanged', 'updatePosition',
  'restartDrag', 'deliverEnterEvent', 'deliverMoveEvent',
  'deliverLeaveEvent', 'deliverEvent', 'startDrag', 'createMimeData',
  'loadPixmap'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QQuickDragAttachedPrivate that Python can read are
  attributes, 22 in all: 'dragGrabber', 'source', 'target', 'window',
  'attachedItem', 'mimeData', 'proposedAction', 'supportedActions', 'active',
  'listening', 'inEvent', 'executingNativeDrag', 'dragRestarted',
  'itemMoved', 'eventQueued', 'overrideActions', 'hotSpot', 'imageSource',
  'imageSourceSize', 'keys', 'externalMimeData', 'dragType'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickDragAttached *QQuickDragAttachedPrivate::q_func()
    const': takes in Python what 'QQuickDragAttached
    *QQuickDragAttachedPrivate::q_func()' takes.
  - Qt's 'void QQuickDragAttachedPrivate::qt_qmlMarker_anonymous()': one of
    Qt's own inner workings.
  - Qt's 'writes the data member QPointer<QObject>
    QQuickDragAttachedPrivate::source': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QPointer<QObject>
    QQuickDragAttachedPrivate::target': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickWindow>
    QQuickDragAttachedPrivate::window': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 18 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied; 1 leans on 'vtable for
  QQuickDragMimeData', which Qt's source does not mark for use from outside
  Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QQuickDragAttachedPrivate is created at the first use, not by
    'QQuickDragAttachedPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickDragAttachedPrivate.
  - Each name of Qt's QQuickDragAttachedPrivate that has no cute function
    yet, 'setTarget', 'start', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickDragAttachedPrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickDragAttachedPrivate::QmlIsAnonymous' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickDragAttached)
  @overload(NoneType)
  def get(
      attached: Optional[QQuickDragAttached],
  ) -> Optional[QQuickDragAttachedPrivate]:
    """
    Calls Qt's 'QQuickDragAttachedPrivate
    *QQuickDragAttachedPrivate::get(QQuickDragAttached *attached)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickdragattachedprivate.html#get

    Parameters
    ----------

    attached : Optional[QQuickDragAttached]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickDragAttachedPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickDragAttachedPrivate
    #      *QQuickDragAttachedPrivate::get(QQuickDragAttached *attached)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN25QQuickDragAttachedPrivate3getEP18QQuickDragAttached',
        CuteMixin._addressOf(attached),
    )
    return QQuickDragAttachedPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickDragAttachedPrivate'

  #  A C++ QQuickDragAttachedPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickDragAttachedPrivate'

  #  The functions Qt calls itself that QQuickDragAttachedPrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'itemGeometryChanged': (
          ('_ZN25QQuickDragAttachedPrivate19itemGeometryChangedEP10QQuickIt'
           'em20QQuickGeometryChangeRK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtQuick:QQuickGeometryChange'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'itemParentChanged': (
          ('_ZN25QQuickDragAttachedPrivate17itemParentChangedEP10QQuickItem'
           'S1_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickDragAttachedPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  dragGrabber = Field()
  source = Field()
  target = Field()
  window = Field()
  attachedItem = Field()
  mimeData = Field()
  proposedAction = Field()
  supportedActions = Field()
  active = Field()
  listening = Field()
  inEvent = Field()
  executingNativeDrag = Field()
  dragRestarted = Field()
  itemMoved = Field()
  eventQueued = Field()
  overrideActions = Field()
  hotSpot = Field()
  imageSource = Field()
  imageSourceSize = Field()
  keys = Field()
  externalMimeData = Field()
  dragType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dragGrabber.GET
  def _getDragGrabber(self) -> QQuickDragGrabber:
    """
    Reads Qt's data member 'QQuickDragGrabber
    QQuickDragAttachedPrivate::dragGrabber' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickDragAttachedPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickDragGrabber
    #      QQuickDragAttachedPrivate::dragGrabber
    address = self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate11dragGrabber',
    )
    from . import QQuickDragGrabber
    return QQuickDragGrabber._cuteInside(address, self)

  @source.GET
  def _getSource(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QQuickDragAttachedPrivate::source'.
    """
    #  reads the data member QPointer<QObject>
    #      QQuickDragAttachedPrivate::source
    address = self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate6source',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @target.GET
  def _getTarget(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QQuickDragAttachedPrivate::target'.
    """
    #  reads the data member QPointer<QObject>
    #      QQuickDragAttachedPrivate::target
    address = self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate6target',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @window.GET
  def _getWindow(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QPointer<QQuickWindow>
    QQuickDragAttachedPrivate::window'.
    """
    #  reads the data member QPointer<QQuickWindow>
    #      QQuickDragAttachedPrivate::window
    address = self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate6window',
    )
    from . import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @attachedItem.GET
  def _getAttachedItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickDragAttachedPrivate::attachedItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickDragAttachedPrivate::attachedItem
    address = self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate12attachedItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @mimeData.GET
  def _getMimeData(self) -> Optional[QQuickDragMimeData]:
    """
    Reads Qt's data member 'QQuickDragMimeData *
    QQuickDragAttachedPrivate::mimeData'.
    """
    #  reads the data member QQuickDragMimeData *
    #      QQuickDragAttachedPrivate::mimeData
    address = self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate8mimeData',
    )
    from . import QQuickDragMimeData
    return QQuickDragMimeData._cuteAt(address)

  @proposedAction.GET
  def _getProposedAction(self) -> Qt.DropAction:
    """
    Reads Qt's data member 'Qt::DropAction
    QQuickDragAttachedPrivate::proposedAction'.
    """
    #  reads the data member Qt::DropAction
    #      QQuickDragAttachedPrivate::proposedAction
    return Qt.DropAction(self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate14proposedAction',
    ))

  @supportedActions.GET
  def _getSupportedActions(self) -> Qt.DropActions:
    """
    Reads Qt's data member 'Qt::DropActions
    QQuickDragAttachedPrivate::supportedActions'.
    """
    #  reads the data member Qt::DropActions
    #      QQuickDragAttachedPrivate::supportedActions
    return Qt.DropActions(self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate16supportedActions',
    ))

  @active.GET
  def _getActive(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickDragAttachedPrivate::active'.
    """
    #  reads the data member bool QQuickDragAttachedPrivate::active
    return self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate6active',
    )

  @listening.GET
  def _getListening(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickDragAttachedPrivate::listening'.
    """
    #  reads the data member bool QQuickDragAttachedPrivate::listening
    return self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate9listening',
    )

  @inEvent.GET
  def _getInEvent(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickDragAttachedPrivate::inEvent'.
    """
    #  reads the data member bool QQuickDragAttachedPrivate::inEvent
    return self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate7inEvent',
    )

  @executingNativeDrag.GET
  def _getExecutingNativeDrag(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickDragAttachedPrivate::executingNativeDrag'.
    """
    #  reads the data member bool
    #      QQuickDragAttachedPrivate::executingNativeDrag
    return self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate19executingNativeDrag',
    )

  @dragRestarted.GET
  def _getDragRestarted(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickDragAttachedPrivate::dragRestarted'.
    """
    #  reads the data member bool QQuickDragAttachedPrivate::dragRestarted
    return self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate13dragRestarted',
    )

  @itemMoved.GET
  def _getItemMoved(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickDragAttachedPrivate::itemMoved'.
    """
    #  reads the data member bool QQuickDragAttachedPrivate::itemMoved
    return self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate9itemMoved',
    )

  @eventQueued.GET
  def _getEventQueued(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickDragAttachedPrivate::eventQueued'.
    """
    #  reads the data member bool QQuickDragAttachedPrivate::eventQueued
    return self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate11eventQueued',
    )

  @overrideActions.GET
  def _getOverrideActions(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickDragAttachedPrivate::overrideActions'.
    """
    #  reads the data member bool QQuickDragAttachedPrivate::overrideActions
    return self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate15overrideActions',
    )

  @hotSpot.GET
  def _getHotSpot(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickDragAttachedPrivate::hotSpot' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickDragAttachedPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickDragAttachedPrivate::hotSpot
    address = self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate7hotSpot',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @imageSource.GET
  def _getImageSource(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickDragAttachedPrivate::imageSource' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickDragAttachedPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl QQuickDragAttachedPrivate::imageSource
    address = self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate11imageSource',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @imageSourceSize.GET
  def _getImageSourceSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickDragAttachedPrivate::imageSourceSize'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickDragAttachedPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QQuickDragAttachedPrivate::imageSourceSize
    address = self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate15imageSourceSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @keys.GET
  def _getKeys(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQuickDragAttachedPrivate::keys' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickDragAttachedPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QStringList QQuickDragAttachedPrivate::keys
    address = self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate4keys',
    )
    return QStringList._cuteInside(address, self)

  @externalMimeData.GET
  def _getExternalMimeData(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap
    QQuickDragAttachedPrivate::externalMimeData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickDragAttachedPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariantMap
    #      QQuickDragAttachedPrivate::externalMimeData
    address = self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate16externalMimeData',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  @dragType.GET
  def _getDragType(self) -> QQuickDrag.DragType:
    """
    Reads Qt's data member 'QQuickDrag::DragType
    QQuickDragAttachedPrivate::dragType'.
    """
    #  reads the data member QQuickDrag::DragType
    #      QQuickDragAttachedPrivate::dragType
    return QQuickDrag.DragType(self.uglySide.call(
        'ritual_get_25QQuickDragAttachedPrivate8dragType',
    ))

  def createMimeData(self) -> Optional[QMimeData]:
    """
    Calls Qt's 'QMimeData *QQuickDragAttachedPrivate::createMimeData()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdragattachedprivate.html#createMimeData

    Returns
    -------

    Optional[QMimeData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMimeData *QQuickDragAttachedPrivate::createMimeData() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickDragAttachedPrivate14createMimeDataEv',
    )
    from ..QtCore import QMimeData
    return QMimeData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dragGrabber.SET
  def _setDragGrabber(self, value: QQuickDragGrabber) -> None:
    """
    Writes Qt's data member 'QQuickDragGrabber
    QQuickDragAttachedPrivate::dragGrabber'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickDragGrabber
    if not isinstance(value, QQuickDragGrabber):
      raise TypeException('dragGrabber', value, QQuickDragGrabber)
    #  writes the data member QQuickDragGrabber
    #      QQuickDragAttachedPrivate::dragGrabber
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate11dragGrabber',
        self._valueOf(value),
    )

  @attachedItem.SET
  def _setAttachedItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickDragAttachedPrivate::attachedItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('attachedItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickDragAttachedPrivate::attachedItem
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate12attachedItem',
        self._addressOf(value),
    )

  @mimeData.SET
  def _setMimeData(self, value: QQuickDragMimeData) -> None:
    """
    Writes Qt's data member 'QQuickDragMimeData *
    QQuickDragAttachedPrivate::mimeData'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickDragMimeData
    if not isinstance(value, (QQuickDragMimeData, NoneType)):
      raise TypeException('mimeData', value, QQuickDragMimeData, NoneType)
    #  writes the data member QQuickDragMimeData *
    #      QQuickDragAttachedPrivate::mimeData
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate8mimeData',
        self._addressOf(value),
    )

  @proposedAction.SET
  def _setProposedAction(self, value: Qt.DropAction) -> None:
    """
    Writes Qt's data member 'Qt::DropAction
    QQuickDragAttachedPrivate::proposedAction'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.DropAction):
      raise TypeException('proposedAction', value, Qt.DropAction)
    #  writes the data member Qt::DropAction
    #      QQuickDragAttachedPrivate::proposedAction
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate14proposedAction',
        value.value,
    )

  @supportedActions.SET
  def _setSupportedActions(self, value: Qt.DropActions) -> None:
    """
    Writes Qt's data member 'Qt::DropActions
    QQuickDragAttachedPrivate::supportedActions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.DropActions):
      raise TypeException('supportedActions', value, Qt.DropActions)
    #  writes the data member Qt::DropActions
    #      QQuickDragAttachedPrivate::supportedActions
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate16supportedActions',
        value.value,
    )

  @active.SET
  def _setActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickDragAttachedPrivate::active'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('active', value, bool)
    #  writes the data member bool QQuickDragAttachedPrivate::active
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate6active', value,
    )

  @listening.SET
  def _setListening(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickDragAttachedPrivate::listening'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('listening', value, bool)
    #  writes the data member bool QQuickDragAttachedPrivate::listening
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate9listening', value,
    )

  @inEvent.SET
  def _setInEvent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickDragAttachedPrivate::inEvent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inEvent', value, bool)
    #  writes the data member bool QQuickDragAttachedPrivate::inEvent
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate7inEvent', value,
    )

  @executingNativeDrag.SET
  def _setExecutingNativeDrag(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickDragAttachedPrivate::executingNativeDrag'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('executingNativeDrag', value, bool)
    #  writes the data member bool
    #      QQuickDragAttachedPrivate::executingNativeDrag
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate19executingNativeDrag', value,
    )

  @dragRestarted.SET
  def _setDragRestarted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickDragAttachedPrivate::dragRestarted'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dragRestarted', value, bool)
    #  writes the data member bool QQuickDragAttachedPrivate::dragRestarted
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate13dragRestarted', value,
    )

  @itemMoved.SET
  def _setItemMoved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickDragAttachedPrivate::itemMoved'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('itemMoved', value, bool)
    #  writes the data member bool QQuickDragAttachedPrivate::itemMoved
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate9itemMoved', value,
    )

  @eventQueued.SET
  def _setEventQueued(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickDragAttachedPrivate::eventQueued'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('eventQueued', value, bool)
    #  writes the data member bool QQuickDragAttachedPrivate::eventQueued
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate11eventQueued', value,
    )

  @overrideActions.SET
  def _setOverrideActions(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickDragAttachedPrivate::overrideActions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('overrideActions', value, bool)
    #  writes the data member bool QQuickDragAttachedPrivate::overrideActions
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate15overrideActions', value,
    )

  @hotSpot.SET
  def _setHotSpot(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickDragAttachedPrivate::hotSpot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('hotSpot', value, QPointF)
    #  writes the data member QPointF QQuickDragAttachedPrivate::hotSpot
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate7hotSpot',
        self._valueOf(value, 'QPointF'),
    )

  @imageSource.SET
  def _setImageSource(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickDragAttachedPrivate::imageSource'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('imageSource', value, QUrl)
    #  writes the data member QUrl QQuickDragAttachedPrivate::imageSource
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate11imageSource',
        self._valueOf(value),
    )

  @imageSourceSize.SET
  def _setImageSourceSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QQuickDragAttachedPrivate::imageSourceSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('imageSourceSize', value, QSize)
    #  writes the data member QSize
    #      QQuickDragAttachedPrivate::imageSourceSize
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate15imageSourceSize',
        self._valueOf(value),
    )

  @keys.SET
  def _setKeys(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQuickDragAttachedPrivate::keys'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('keys', value, QStringList)
    #  writes the data member QStringList QQuickDragAttachedPrivate::keys
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate4keys', self._valueOf(value),
    )

  @externalMimeData.SET
  def _setExternalMimeData(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap
    QQuickDragAttachedPrivate::externalMimeData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('externalMimeData', value, QMap[str, QVariant])
    #  writes the data member QVariantMap
    #      QQuickDragAttachedPrivate::externalMimeData
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate16externalMimeData',
        self._valueOf(value),
    )

  @dragType.SET
  def _setDragType(self, value: QQuickDrag.DragType) -> None:
    """
    Writes Qt's data member 'QQuickDrag::DragType
    QQuickDragAttachedPrivate::dragType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickDrag.DragType):
      raise TypeException('dragType', value, QQuickDrag.DragType)
    #  writes the data member QQuickDrag::DragType
    #      QQuickDragAttachedPrivate::dragType
    self.uglySide.call(
        'ritual_set_25QQuickDragAttachedPrivate8dragType', value.value,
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
    'QQuickDragAttachedPrivate::QQuickDragAttachedPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdragattachedprivate.html
    """
    #  QQuickDragAttachedPrivate::QQuickDragAttachedPrivate()
    self._noteCreation(QQuickDragAttachedPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QQuickDragAttachedPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickDragAttached]:
    """
    Calls Qt's 'QQuickDragAttached *QQuickDragAttachedPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdragattachedprivate.html#q_func

    Returns
    -------

    Optional[QQuickDragAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickDragAttached *QQuickDragAttachedPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QQuickDragAttachedPrivate6q_funcEv',
    )
    from . import QQuickDragAttached
    return QQuickDragAttached._cuteAt(address)

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      a0: Optional[QQuickItem],
      change: QQuickGeometryChange,
      a2: QRectF,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickDragAttachedPrivate::itemGeometryChanged(QQuickItem *a0,
    QQuickGeometryChange a1, const QRectF &a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdragattachedprivate.html#itemGeometryChanged

    Parameters
    ----------

    a0 : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    a2 : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickDragAttachedPrivate::itemGeometryChanged(QQuickItem *a0,
    #      QQuickGeometryChange a1, const QRectF &a2)
    ritual = (
        'ritual_ZN25QQuickDragAttachedPrivate19itemGeometryChangedEP10QQuic'
        'kItem20QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQuickDragAttachedPrivate19itemGeometryChangedEP1'
          '0QQuickItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(a0), self._valueOf(change), self._valueOf(a2),
    )

  @overload(QQuickItem, QQuickItem)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QQuickItem)
  @overload(NoneType, NoneType)
  def itemParentChanged(
      self,
      a0: Optional[QQuickItem],
      parent: Optional[QQuickItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickDragAttachedPrivate::itemParentChanged(QQuickItem
    *a0, QQuickItem *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdragattachedprivate.html#itemParentChanged

    Parameters
    ----------

    a0 : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDragAttachedPrivate::itemParentChanged(QQuickItem *a0,
    #      QQuickItem *parent)
    ritual = (
        'ritual_ZN25QQuickDragAttachedPrivate17itemParentChangedEP10QQuickI'
        'temS1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQuickDragAttachedPrivate17itemParentChangedEP10Q'
          'QuickItemS1_')
    self.uglySide.call(ritual, self._addressOf(a0), self._addressOf(parent))

  def updatePosition(self) -> None:
    """
    Calls Qt's 'void QQuickDragAttachedPrivate::updatePosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdragattachedprivate.html#updatePosition
    """
    #  void QQuickDragAttachedPrivate::updatePosition()
    self.uglySide.call(
        'ritual_ZN25QQuickDragAttachedPrivate14updatePositionEv',
    )

  def restartDrag(self) -> None:
    """
    Calls Qt's 'void QQuickDragAttachedPrivate::restartDrag()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdragattachedprivate.html#restartDrag
    """
    #  void QQuickDragAttachedPrivate::restartDrag()
    self.uglySide.call('ritual_ZN25QQuickDragAttachedPrivate11restartDragEv')

  def deliverEnterEvent(self) -> None:
    """
    Calls Qt's 'void QQuickDragAttachedPrivate::deliverEnterEvent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdragattachedprivate.html#deliverEnterEvent
    """
    #  void QQuickDragAttachedPrivate::deliverEnterEvent()
    self.uglySide.call(
        'ritual_ZN25QQuickDragAttachedPrivate17deliverEnterEventEv',
    )

  def deliverMoveEvent(self) -> None:
    """
    Calls Qt's 'void QQuickDragAttachedPrivate::deliverMoveEvent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdragattachedprivate.html#deliverMoveEvent
    """
    #  void QQuickDragAttachedPrivate::deliverMoveEvent()
    self.uglySide.call(
        'ritual_ZN25QQuickDragAttachedPrivate16deliverMoveEventEv',
    )

  def deliverLeaveEvent(self) -> None:
    """
    Calls Qt's 'void QQuickDragAttachedPrivate::deliverLeaveEvent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdragattachedprivate.html#deliverLeaveEvent
    """
    #  void QQuickDragAttachedPrivate::deliverLeaveEvent()
    self.uglySide.call(
        'ritual_ZN25QQuickDragAttachedPrivate17deliverLeaveEventEv',
    )

  @overload(QQuickWindow, QEvent)
  @overload(QQuickWindow, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def deliverEvent(
      self,
      window: Optional[QQuickWindow],
      event: Optional[QEvent],
  ) -> None:
    """
    Calls Qt's 'void QQuickDragAttachedPrivate::deliverEvent(QQuickWindow
    *window, QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdragattachedprivate.html#deliverEvent

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDragAttachedPrivate::deliverEvent(QQuickWindow *window,
    #      QEvent *event)
    self.uglySide.call(
        'ritual_ZN25QQuickDragAttachedPrivate12deliverEventEP12QQuickWindow'
        'P6QEvent',
        self._addressOf(window), self._addressOf(event),
    )

  @overload(Qt.DropActions)
  @overload(Qt.DropActions, QPixmap)
  def startDrag(
      self,
      supportedActions: Qt.DropActions,
      pixmap: Optional[QPixmap] = None,
  ) -> Qt.DropAction:
    """
    Calls Qt's 'Qt::DropAction
    QQuickDragAttachedPrivate::startDrag(Qt::DropActions supportedActions,
    QPixmap pixmap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdragattachedprivate.html#startDrag

    Parameters
    ----------

    supportedActions : Qt.DropActions
      Passed on as its number.

    pixmap : Optional[QPixmap]
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own. May be left out, as in Qt: a new 'QPixmap()' is then passed on.

    Returns
    -------

    Qt.DropAction
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.DropAction(number)'
      gives.
    """
    #  Qt::DropAction QQuickDragAttachedPrivate::startDrag(Qt::DropActions
    #      supportedActions, QPixmap pixmap)
    if pixmap is None:
      from ..QtGui import QPixmap
      pixmap = QPixmap()
    return Qt.DropAction(self.uglySide.call(
        'ritual_ZN25QQuickDragAttachedPrivate9startDragE6QFlagsIN2Qt10DropA'
        'ctionEE7QPixmap',
        supportedActions.value, self._valueOf(pixmap),
    ))

  def loadPixmap(self) -> None:
    """
    Calls Qt's 'void QQuickDragAttachedPrivate::loadPixmap()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdragattachedprivate.html#loadPixmap
    """
    #  void QQuickDragAttachedPrivate::loadPixmap()
    self.uglySide.call('ritual_ZN25QQuickDragAttachedPrivate10loadPixmapEv')

  @staticmethod
  def setTarget(*__, **_) -> Never:
    """
    Qt's 'void QQuickDragAttachedPrivate::setTarget(QQuickItem *item)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QQuickDragAttachedPrivate.setTarget' has no cute function yet. "
        "Qt's 'void QQuickDragAttachedPrivate::setTarget(QQuickItem "
        "*item)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def start(*__, **_) -> Never:
    """
    Qt's 'void QQuickDragAttachedPrivate::start(Qt::DropActions
    supportedActions)': leans on 'vtable for QQuickDragMimeData', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickDragAttachedPrivate.start' has no cute function yet. Qt's "
        "'void QQuickDragAttachedPrivate::start(Qt::DropActions "
        "supportedActions)': leans on 'vtable for QQuickDragMimeData', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")
