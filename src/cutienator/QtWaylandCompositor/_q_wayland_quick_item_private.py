"""
QWaylandQuickItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandquickitem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWaylandQuickItemPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMetaObject
from . import QWaylandSurface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from . import QWaylandQuickItem, QWaylandSeat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QWaylandQuickItem = WAIT['QWaylandQuickItem']
  QWaylandSeat = WAIT['QWaylandSeat']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandQuickItemPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWaylandQuickItemPrivate: a plain Python object
  standing in front of one C++ QWaylandQuickItemPrivate.

  What exists
  -----------

  Every function of Qt's QWaylandQuickItemPrivate that has a ritual and that
  Python can call so far, 14 names in all: 'q_func', 'get',
  'setInputEventsEnabled', 'handleDragEnded', 'handleDragUpdate',
  'shouldSendInputEvents', 'scaleFactor', 'findSibling', 'placeAboveSibling',
  'placeBelowSibling', 'placeAboveParent', 'placeBelowParent', 'raise_',
  'lower'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QWaylandQuickItemPrivate that Python can read are
  attributes, 18 in all: 'oldSurface', 'provider', 'texProviderConnection',
  'paintEnabled', 'touchEventsEnabled', 'inputEventsEnabled', 'isDragging',
  'newTexture', 'focusOnClick', 'belowParent', 'paintByProvider', 'hoverPos',
  'lastMatrix', 'connectedWindow', 'connectedOutput', 'origin',
  'subsurfaceHandler', 'touchingSeats'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QWaylandQuickItem *QWaylandQuickItemPrivate::q_func() const':
    takes in Python what 'QWaylandQuickItem
    *QWaylandQuickItemPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QWaylandSurface>
    QWaylandQuickItemPrivate::oldSurface': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QWaylandSurfaceTextureProvider *
    QWaylandQuickItemPrivate::provider': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QPointer<QObject>
    QWaylandQuickItemPrivate::subsurfaceHandler': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 17 functions Qt declares: 1 leans on 'QWaylandQuickItemPrivate.

  What to expect
  --------------

  - The C++ QWaylandQuickItemPrivate is created at the first use, not by
    'QWaylandQuickItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandQuickItemPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QWaylandQuickItem)
  @overload(NoneType)
  def get(
      item: Optional[QWaylandQuickItem],
  ) -> Optional[QWaylandQuickItemPrivate]:
    """
    Calls Qt's 'const QWaylandQuickItemPrivate
    *QWaylandQuickItemPrivate::get(const QWaylandQuickItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandquickitemprivate.html#get

    Parameters
    ----------

    item : Optional[QWaylandQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWaylandQuickItemPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QWaylandQuickItemPrivate *QWaylandQuickItemPrivate::get(const
    #      QWaylandQuickItem *item)
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN24QWaylandQuickItemPrivate3getEPK17QWaylandQuickItem',
        CuteMixin._addressOf(item),
    )
    return QWaylandQuickItemPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandQuickItemPrivate'

  #  A C++ QWaylandQuickItemPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandQuickItemPrivate'

  #  The functions Qt calls itself that QWaylandQuickItemPrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'raise': (
          ('_ZN24QWaylandQuickItemPrivate5raiseEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'lower': (
          ('_ZN24QWaylandQuickItemPrivate5lowerEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWaylandQuickItemPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  oldSurface = Field()
  provider = Field()
  texProviderConnection = Field()
  paintEnabled = Field()
  touchEventsEnabled = Field()
  inputEventsEnabled = Field()
  isDragging = Field()
  newTexture = Field()
  focusOnClick = Field()
  belowParent = Field()
  paintByProvider = Field()
  hoverPos = Field()
  lastMatrix = Field()
  connectedWindow = Field()
  connectedOutput = Field()
  origin = Field()
  subsurfaceHandler = Field()
  touchingSeats = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @oldSurface.GET
  def _getOldSurface(self) -> Optional[QWaylandSurface]:
    """
    Reads Qt's data member 'QPointer<QWaylandSurface>
    QWaylandQuickItemPrivate::oldSurface'.
    """
    #  reads the data member QPointer<QWaylandSurface>
    #      QWaylandQuickItemPrivate::oldSurface
    address = self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate10oldSurface',
    )
    return QWaylandSurface._cuteAt(address)

  @provider.GET
  def _getProvider(self) -> Optional[int]:
    """
    Reads Qt's data member 'QWaylandSurfaceTextureProvider *
    QWaylandQuickItemPrivate::provider'.
    """
    #  reads the data member QWaylandSurfaceTextureProvider *
    #      QWaylandQuickItemPrivate::provider
    return self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate8provider',
    )

  @texProviderConnection.GET
  def _getTexProviderConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QWaylandQuickItemPrivate::texProviderConnection' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWaylandQuickItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QWaylandQuickItemPrivate::texProviderConnection
    address = self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate21texProviderConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @paintEnabled.GET
  def _getPaintEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QWaylandQuickItemPrivate::paintEnabled'.
    """
    #  reads the data member bool QWaylandQuickItemPrivate::paintEnabled
    return self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate12paintEnabled',
    )

  @touchEventsEnabled.GET
  def _getTouchEventsEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWaylandQuickItemPrivate::touchEventsEnabled'.
    """
    #  reads the data member bool
    #      QWaylandQuickItemPrivate::touchEventsEnabled
    return self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate18touchEventsEnabled',
    )

  @inputEventsEnabled.GET
  def _getInputEventsEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWaylandQuickItemPrivate::inputEventsEnabled'.
    """
    #  reads the data member bool
    #      QWaylandQuickItemPrivate::inputEventsEnabled
    return self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate18inputEventsEnabled',
    )

  @isDragging.GET
  def _getIsDragging(self) -> bool:
    """
    Reads Qt's data member 'bool QWaylandQuickItemPrivate::isDragging'.
    """
    #  reads the data member bool QWaylandQuickItemPrivate::isDragging
    return self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate10isDragging',
    )

  @newTexture.GET
  def _getNewTexture(self) -> bool:
    """
    Reads Qt's data member 'bool QWaylandQuickItemPrivate::newTexture'.
    """
    #  reads the data member bool QWaylandQuickItemPrivate::newTexture
    return self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate10newTexture',
    )

  @focusOnClick.GET
  def _getFocusOnClick(self) -> bool:
    """
    Reads Qt's data member 'bool QWaylandQuickItemPrivate::focusOnClick'.
    """
    #  reads the data member bool QWaylandQuickItemPrivate::focusOnClick
    return self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate12focusOnClick',
    )

  @belowParent.GET
  def _getBelowParent(self) -> bool:
    """
    Reads Qt's data member 'bool QWaylandQuickItemPrivate::belowParent'.
    """
    #  reads the data member bool QWaylandQuickItemPrivate::belowParent
    return self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate11belowParent',
    )

  @paintByProvider.GET
  def _getPaintByProvider(self) -> bool:
    """
    Reads Qt's data member 'bool QWaylandQuickItemPrivate::paintByProvider'.
    """
    #  reads the data member bool QWaylandQuickItemPrivate::paintByProvider
    return self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate15paintByProvider',
    )

  @hoverPos.GET
  def _getHoverPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QWaylandQuickItemPrivate::hoverPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWaylandQuickItemPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QWaylandQuickItemPrivate::hoverPos
    address = self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate8hoverPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @lastMatrix.GET
  def _getLastMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QWaylandQuickItemPrivate::lastMatrix'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QWaylandQuickItemPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMatrix4x4 QWaylandQuickItemPrivate::lastMatrix
    address = self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate10lastMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @connectedWindow.GET
  def _getConnectedWindow(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow *
    QWaylandQuickItemPrivate::connectedWindow'.
    """
    #  reads the data member QQuickWindow *
    #      QWaylandQuickItemPrivate::connectedWindow
    address = self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate15connectedWindow',
    )
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @connectedOutput.GET
  def _getConnectedOutput(self) -> Optional[QWaylandOutput]:
    """
    Reads Qt's data member 'QWaylandOutput *
    QWaylandQuickItemPrivate::connectedOutput'.
    """
    #  reads the data member QWaylandOutput *
    #      QWaylandQuickItemPrivate::connectedOutput
    address = self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate15connectedOutput',
    )
    from . import QWaylandOutput
    return QWaylandOutput._cuteAt(address)

  @origin.GET
  def _getOrigin(self) -> QWaylandSurface.Origin:
    """
    Reads Qt's data member 'QWaylandSurface::Origin
    QWaylandQuickItemPrivate::origin'.
    """
    #  reads the data member QWaylandSurface::Origin
    #      QWaylandQuickItemPrivate::origin
    return QWaylandSurface.Origin(self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate6origin',
    ))

  @subsurfaceHandler.GET
  def _getSubsurfaceHandler(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QWaylandQuickItemPrivate::subsurfaceHandler'.
    """
    #  reads the data member QPointer<QObject>
    #      QWaylandQuickItemPrivate::subsurfaceHandler
    address = self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate17subsurfaceHandler',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @touchingSeats.GET
  def _getTouchingSeats(self) -> QList[QWaylandSeat]:
    """
    Reads Qt's data member 'QList<QWaylandSeat *>
    QWaylandQuickItemPrivate::touchingSeats' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QWaylandQuickItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QWaylandSeat *>
    #      QWaylandQuickItemPrivate::touchingSeats
    address = self.uglySide.call(
        'ritual_get_24QWaylandQuickItemPrivate13touchingSeats',
    )
    from . import QWaylandSeat
    return QList[QWaylandSeat]._cuteInside(address, self)

  def shouldSendInputEvents(self) -> bool:
    """
    Calls Qt's 'bool QWaylandQuickItemPrivate::shouldSendInputEvents()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html
    """
    #  bool QWaylandQuickItemPrivate::shouldSendInputEvents() const
    return self.uglySide.call(
        'ritual_ZNK24QWaylandQuickItemPrivate21shouldSendInputEventsEv',
    )

  def scaleFactor(self) -> float:
    """
    Calls Qt's 'qreal QWaylandQuickItemPrivate::scaleFactor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html#scaleFactor
    """
    #  qreal QWaylandQuickItemPrivate::scaleFactor() const
    return self.uglySide.call(
        'ritual_ZNK24QWaylandQuickItemPrivate11scaleFactorEv',
    )

  @overload(QWaylandSurface)
  @overload(NoneType)
  def findSibling(
      self,
      surface: Optional[QWaylandSurface],
  ) -> Optional[QWaylandQuickItem]:
    """
    Calls Qt's 'QWaylandQuickItem
    *QWaylandQuickItemPrivate::findSibling(QWaylandSurface *surface) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html#findSibling

    Parameters
    ----------

    surface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWaylandQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandQuickItem
    #      *QWaylandQuickItemPrivate::findSibling(QWaylandSurface *surface)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK24QWaylandQuickItemPrivate11findSiblingEP15QWaylandSurfa'
        'ce',
        self._addressOf(surface),
    )
    from . import QWaylandQuickItem
    return QWaylandQuickItem._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @texProviderConnection.SET
  def _setTexProviderConnection(self, value: QMetaObject.Connection) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QWaylandQuickItemPrivate::texProviderConnection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'texProviderConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QWaylandQuickItemPrivate::texProviderConnection
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate21texProviderConnection',
        self._valueOf(value),
    )

  @paintEnabled.SET
  def _setPaintEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWaylandQuickItemPrivate::paintEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('paintEnabled', value, bool)
    #  writes the data member bool QWaylandQuickItemPrivate::paintEnabled
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate12paintEnabled', value,
    )

  @touchEventsEnabled.SET
  def _setTouchEventsEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWaylandQuickItemPrivate::touchEventsEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('touchEventsEnabled', value, bool)
    #  writes the data member bool
    #      QWaylandQuickItemPrivate::touchEventsEnabled
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate18touchEventsEnabled', value,
    )

  @inputEventsEnabled.SET
  def _setInputEventsEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWaylandQuickItemPrivate::inputEventsEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inputEventsEnabled', value, bool)
    #  writes the data member bool
    #      QWaylandQuickItemPrivate::inputEventsEnabled
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate18inputEventsEnabled', value,
    )

  @isDragging.SET
  def _setIsDragging(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWaylandQuickItemPrivate::isDragging'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isDragging', value, bool)
    #  writes the data member bool QWaylandQuickItemPrivate::isDragging
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate10isDragging', value,
    )

  @newTexture.SET
  def _setNewTexture(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWaylandQuickItemPrivate::newTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('newTexture', value, bool)
    #  writes the data member bool QWaylandQuickItemPrivate::newTexture
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate10newTexture', value,
    )

  @focusOnClick.SET
  def _setFocusOnClick(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWaylandQuickItemPrivate::focusOnClick'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('focusOnClick', value, bool)
    #  writes the data member bool QWaylandQuickItemPrivate::focusOnClick
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate12focusOnClick', value,
    )

  @belowParent.SET
  def _setBelowParent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWaylandQuickItemPrivate::belowParent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('belowParent', value, bool)
    #  writes the data member bool QWaylandQuickItemPrivate::belowParent
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate11belowParent', value,
    )

  @paintByProvider.SET
  def _setPaintByProvider(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWaylandQuickItemPrivate::paintByProvider'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('paintByProvider', value, bool)
    #  writes the data member bool QWaylandQuickItemPrivate::paintByProvider
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate15paintByProvider', value,
    )

  @hoverPos.SET
  def _setHoverPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QWaylandQuickItemPrivate::hoverPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('hoverPos', value, QPointF)
    #  writes the data member QPointF QWaylandQuickItemPrivate::hoverPos
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate8hoverPos',
        self._valueOf(value, 'QPointF'),
    )

  @lastMatrix.SET
  def _setLastMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    QWaylandQuickItemPrivate::lastMatrix'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('lastMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 QWaylandQuickItemPrivate::lastMatrix
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate10lastMatrix',
        self._valueOf(value),
    )

  @connectedWindow.SET
  def _setConnectedWindow(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow *
    QWaylandQuickItemPrivate::connectedWindow'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('connectedWindow', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow *
    #      QWaylandQuickItemPrivate::connectedWindow
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate15connectedWindow',
        self._addressOf(value),
    )

  @connectedOutput.SET
  def _setConnectedOutput(self, value: QWaylandOutput) -> None:
    """
    Writes Qt's data member 'QWaylandOutput *
    QWaylandQuickItemPrivate::connectedOutput'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QWaylandOutput
    if not isinstance(value, (QWaylandOutput, NoneType)):
      raise TypeException('connectedOutput', value, QWaylandOutput, NoneType)
    #  writes the data member QWaylandOutput *
    #      QWaylandQuickItemPrivate::connectedOutput
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate15connectedOutput',
        self._addressOf(value),
    )

  @origin.SET
  def _setOrigin(self, value: QWaylandSurface.Origin) -> None:
    """
    Writes Qt's data member 'QWaylandSurface::Origin
    QWaylandQuickItemPrivate::origin'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QWaylandSurface.Origin):
      raise TypeException('origin', value, QWaylandSurface.Origin)
    #  writes the data member QWaylandSurface::Origin
    #      QWaylandQuickItemPrivate::origin
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate6origin', value.value,
    )

  @touchingSeats.SET
  def _setTouchingSeats(self, value: QList[QWaylandSeat]) -> None:
    """
    Writes Qt's data member 'QList<QWaylandSeat *>
    QWaylandQuickItemPrivate::touchingSeats'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QWaylandSeat
    if isinstance(value, (list, tuple)):
      value = QList[QWaylandSeat](value)
    if not isinstance(value, QList[QWaylandSeat]):
      raise TypeException('touchingSeats', value, QList[QWaylandSeat])
    #  writes the data member QList<QWaylandSeat *>
    #      QWaylandQuickItemPrivate::touchingSeats
    self.uglySide.call(
        'ritual_set_24QWaylandQuickItemPrivate13touchingSeats',
        self._valueOf(value),
    )

  @overload(bool)
  def setInputEventsEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QWaylandQuickItemPrivate::setInputEventsEnabled(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QWaylandQuickItemPrivate::setInputEventsEnabled(bool enable)
    self.uglySide.call(
        'ritual_ZN24QWaylandQuickItemPrivate21setInputEventsEnabledEb',
        enable,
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
    'QWaylandQuickItemPrivate::QWaylandQuickItemPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html
    """
    #  QWaylandQuickItemPrivate::QWaylandQuickItemPrivate()
    self._noteCreation(QWaylandQuickItemPrivate, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN24QWaylandQuickItemPrivateC1Ev',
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

  def q_func(self) -> Optional[QWaylandQuickItem]:
    """
    Calls Qt's 'QWaylandQuickItem *QWaylandQuickItemPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html#q_func

    Returns
    -------

    Optional[QWaylandQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandQuickItem *QWaylandQuickItemPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QWaylandQuickItemPrivate6q_funcEv',
    )
    from . import QWaylandQuickItem
    return QWaylandQuickItem._cuteAt(address)

  @overload(QWaylandSeat)
  @overload(NoneType)
  def handleDragEnded(self, seat: Optional[QWaylandSeat]) -> None:
    """
    Calls Qt's 'void QWaylandQuickItemPrivate::handleDragEnded(QWaylandSeat
    *seat)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html#handleDragEnded

    Parameters
    ----------

    seat : Optional[QWaylandSeat]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQuickItemPrivate::handleDragEnded(QWaylandSeat *seat)
    self.uglySide.call(
        'ritual_ZN24QWaylandQuickItemPrivate15handleDragEndedEP12QWaylandSe'
        'at',
        self._addressOf(seat),
    )

  @overload(QWaylandSeat, QPointF)
  @overload(NoneType, QPointF)
  def handleDragUpdate(
      self,
      seat: Optional[QWaylandSeat],
      globalPosition: QPointF,
  ) -> None:
    """
    Calls Qt's 'void QWaylandQuickItemPrivate::handleDragUpdate(QWaylandSeat
    *seat, const QPointF &globalPosition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html#handleDragUpdate

    Parameters
    ----------

    seat : Optional[QWaylandSeat]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    globalPosition : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QWaylandQuickItemPrivate::handleDragUpdate(QWaylandSeat *seat,
    #      const QPointF &globalPosition)
    self.uglySide.call(
        'ritual_ZN24QWaylandQuickItemPrivate16handleDragUpdateEP12QWaylandS'
        'eatRK7QPointF',
        self._addressOf(seat), self._valueOf(globalPosition, 'QPointF'),
    )

  @overload(QWaylandQuickItem)
  @overload(NoneType)
  def placeAboveSibling(self, sibling: Optional[QWaylandQuickItem]) -> None:
    """
    Calls Qt's 'void
    QWaylandQuickItemPrivate::placeAboveSibling(QWaylandQuickItem *sibling)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html#placeAboveSibling

    Parameters
    ----------

    sibling : Optional[QWaylandQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQuickItemPrivate::placeAboveSibling(QWaylandQuickItem
    #      *sibling)
    self.uglySide.call(
        'ritual_ZN24QWaylandQuickItemPrivate17placeAboveSiblingEP17QWayland'
        'QuickItem',
        self._addressOf(sibling),
    )

  @overload(QWaylandQuickItem)
  @overload(NoneType)
  def placeBelowSibling(self, sibling: Optional[QWaylandQuickItem]) -> None:
    """
    Calls Qt's 'void
    QWaylandQuickItemPrivate::placeBelowSibling(QWaylandQuickItem *sibling)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html#placeBelowSibling

    Parameters
    ----------

    sibling : Optional[QWaylandQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQuickItemPrivate::placeBelowSibling(QWaylandQuickItem
    #      *sibling)
    self.uglySide.call(
        'ritual_ZN24QWaylandQuickItemPrivate17placeBelowSiblingEP17QWayland'
        'QuickItem',
        self._addressOf(sibling),
    )

  def placeAboveParent(self) -> None:
    """
    Calls Qt's 'void QWaylandQuickItemPrivate::placeAboveParent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html#placeAboveParent
    """
    #  void QWaylandQuickItemPrivate::placeAboveParent()
    self.uglySide.call(
        'ritual_ZN24QWaylandQuickItemPrivate16placeAboveParentEv',
    )

  def placeBelowParent(self) -> None:
    """
    Calls Qt's 'void QWaylandQuickItemPrivate::placeBelowParent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html#placeBelowParent
    """
    #  void QWaylandQuickItemPrivate::placeBelowParent()
    self.uglySide.call(
        'ritual_ZN24QWaylandQuickItemPrivate16placeBelowParentEv',
    )

  def raise_(self) -> None:
    """
    Calls Qt's 'void QWaylandQuickItemPrivate::raise()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html#raise
    """
    #  void QWaylandQuickItemPrivate::raise()
    ritual = 'ritual_ZN24QWaylandQuickItemPrivate5raiseEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QWaylandQuickItemPrivate5raiseEv'
    self.uglySide.call(ritual)

  def lower(self) -> None:
    """
    Calls Qt's 'void QWaylandQuickItemPrivate::lower()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickitemprivate.html#lower
    """
    #  void QWaylandQuickItemPrivate::lower()
    ritual = 'ritual_ZN24QWaylandQuickItemPrivate5lowerEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QWaylandQuickItemPrivate5lowerEv'
    self.uglySide.call(ritual)
