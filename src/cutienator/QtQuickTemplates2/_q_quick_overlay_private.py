"""
QQuickOverlayPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickoverlay_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickOverlayPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick import QQuickItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QPointF, QRectF
  from ..QtGui import QHoverEvent, QMouseEvent, QPointerEvent, QTouchEvent
  from ..QtQuick import QQuickGeometryChange, QQuickItem
  from . import QQuickOverlay, QQuickPopup
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QHoverEvent = WAIT['QHoverEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QPointF = WAIT['QPointF']
  QPointerEvent = WAIT['QPointerEvent']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QQuickOverlay = WAIT['QQuickOverlay']
  QQuickPopup = WAIT['QQuickPopup']
  QRectF = WAIT['QRectF']
  QTouchEvent = WAIT['QTouchEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickOverlayPrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickOverlayPrivate: a plain Python object standing
  in front of one C++ QQuickOverlayPrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's QQuickOverlayPrivate
  is built on Qt's QQuickItemPrivate, and has everything that class has. Qt's
  QQuickOverlayPrivate is built on Qt's
  QSafeQuickItemChangeListener<QQuickOverlayPrivate> as well, which is not
  reflected.

  What exists
  -----------

  Every function of Qt's QQuickOverlayPrivate that has a ritual and that
  Python can call so far, 18 names in all: 'q_func', 'get',
  'eatEventIfBlockedByModal', 'startDrag', 'handlePress', 'handleMove',
  'handleRelease', 'handleMouseEvent', 'handleHoverEvent',
  'handleTouchEvent', 'addPopup', 'removePopup', 'setMouseGrabberPopup',
  'stackingOrderPopups', 'stackingOrderDrawers', 'itemGeometryChanged',
  'itemRotationChanged', 'updateGeometry'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuickOverlayPrivate that
  Python can read are attributes, 8 in all: 'modal', 'modeless', 'allPopups',
  'allDrawers', 'mouseGrabberPopup', 'lastActiveFocusItem',
  'lastActiveFocusItemPopup', 'closeCascadeStopped'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickOverlay *QQuickOverlayPrivate::q_func() const': takes
    in Python what 'QQuickOverlay *QQuickOverlayPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QQuickPopup>
    QQuickOverlayPrivate::mouseGrabberPopup': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickOverlayPrivate::lastActiveFocusItem': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickPopup>
    QQuickOverlayPrivate::lastActiveFocusItemPopup': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickOverlayPrivate is created at the first use, not by
    'QQuickOverlayPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickOverlayPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickOverlay)
  @overload(NoneType)
  def get(
      overlay: Optional[QQuickOverlay],
  ) -> Optional[QQuickOverlayPrivate]:
    """
    Calls Qt's 'QQuickOverlayPrivate *QQuickOverlayPrivate::get(QQuickOverlay
    *overlay)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickoverlayprivate.html#get

    Parameters
    ----------

    overlay : Optional[QQuickOverlay]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickOverlayPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickOverlayPrivate *QQuickOverlayPrivate::get(QQuickOverlay
    #      *overlay)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN20QQuickOverlayPrivate3getEP13QQuickOverlay',
        CuteMixin._addressOf(overlay),
    )
    return QQuickOverlayPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickOverlayPrivate'

  #  A C++ QQuickOverlayPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickOverlayPrivate'

  #  The functions Qt calls itself that QQuickOverlayPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'itemGeometryChanged': (
          ('_ZN20QQuickOverlayPrivate19itemGeometryChangedEP10QQuickItem20Q'
           'QuickGeometryChangeRK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtQuick:QQuickGeometryChange'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'itemRotationChanged': (
          ('_ZN20QQuickOverlayPrivate19itemRotationChangedEP10QQuickItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickOverlayPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  modal = Field()
  modeless = Field()
  allPopups = Field()
  allDrawers = Field()
  mouseGrabberPopup = Field()
  lastActiveFocusItem = Field()
  lastActiveFocusItemPopup = Field()
  closeCascadeStopped = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @modal.GET
  def _getModal(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent * QQuickOverlayPrivate::modal'.
    """
    #  reads the data member QQmlComponent * QQuickOverlayPrivate::modal
    address = self.uglySide.call('ritual_get_20QQuickOverlayPrivate5modal')
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @modeless.GET
  def _getModeless(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent * QQuickOverlayPrivate::modeless'.
    """
    #  reads the data member QQmlComponent * QQuickOverlayPrivate::modeless
    address = self.uglySide.call(
        'ritual_get_20QQuickOverlayPrivate8modeless',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @allPopups.GET
  def _getAllPopups(self) -> QList[QQuickPopup]:
    """
    Reads Qt's data member 'QList<QQuickPopup *>
    QQuickOverlayPrivate::allPopups' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickOverlayPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickPopup *>
    #      QQuickOverlayPrivate::allPopups
    address = self.uglySide.call(
        'ritual_get_20QQuickOverlayPrivate9allPopups',
    )
    from . import QQuickPopup
    return QList[QQuickPopup]._cuteInside(address, self)

  @allDrawers.GET
  def _getAllDrawers(self) -> QList[QQuickPopup]:
    """
    Reads Qt's data member 'QList<QQuickPopup *>
    QQuickOverlayPrivate::allDrawers' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickOverlayPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickPopup *>
    #      QQuickOverlayPrivate::allDrawers
    address = self.uglySide.call(
        'ritual_get_20QQuickOverlayPrivate10allDrawers',
    )
    from . import QQuickPopup
    return QList[QQuickPopup]._cuteInside(address, self)

  @mouseGrabberPopup.GET
  def _getMouseGrabberPopup(self) -> Optional[QQuickPopup]:
    """
    Reads Qt's data member 'QPointer<QQuickPopup>
    QQuickOverlayPrivate::mouseGrabberPopup'.
    """
    #  reads the data member QPointer<QQuickPopup>
    #      QQuickOverlayPrivate::mouseGrabberPopup
    address = self.uglySide.call(
        'ritual_get_20QQuickOverlayPrivate17mouseGrabberPopup',
    )
    from . import QQuickPopup
    return QQuickPopup._cuteAt(address)

  @lastActiveFocusItem.GET
  def _getLastActiveFocusItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickOverlayPrivate::lastActiveFocusItem'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickOverlayPrivate::lastActiveFocusItem
    address = self.uglySide.call(
        'ritual_get_20QQuickOverlayPrivate19lastActiveFocusItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @lastActiveFocusItemPopup.GET
  def _getLastActiveFocusItemPopup(self) -> Optional[QQuickPopup]:
    """
    Reads Qt's data member 'QPointer<QQuickPopup>
    QQuickOverlayPrivate::lastActiveFocusItemPopup'.
    """
    #  reads the data member QPointer<QQuickPopup>
    #      QQuickOverlayPrivate::lastActiveFocusItemPopup
    address = self.uglySide.call(
        'ritual_get_20QQuickOverlayPrivate24lastActiveFocusItemPopup',
    )
    from . import QQuickPopup
    return QQuickPopup._cuteAt(address)

  @closeCascadeStopped.GET
  def _getCloseCascadeStopped(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickOverlayPrivate::closeCascadeStopped'.
    """
    #  reads the data member bool QQuickOverlayPrivate::closeCascadeStopped
    return self.uglySide.call(
        'ritual_get_20QQuickOverlayPrivate19closeCascadeStopped',
    )

  def stackingOrderPopups(self) -> QList[QQuickPopup]:
    """
    Calls Qt's 'QList<QQuickPopup *>
    QQuickOverlayPrivate::stackingOrderPopups() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#stackingOrderPopups

    Returns
    -------

    QList[QQuickPopup]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuickPopup *> QQuickOverlayPrivate::stackingOrderPopups() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickOverlayPrivate19stackingOrderPopupsEv',
    )
    from . import QQuickPopup
    return QList[QQuickPopup]._cuteOwning(address)

  def stackingOrderDrawers(self) -> QList[QQuickPopup]:
    """
    Calls Qt's 'QList<QQuickPopup *>
    QQuickOverlayPrivate::stackingOrderDrawers() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#stackingOrderDrawers

    Returns
    -------

    QList[QQuickPopup]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuickPopup *> QQuickOverlayPrivate::stackingOrderDrawers()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickOverlayPrivate20stackingOrderDrawersEv',
    )
    from . import QQuickPopup
    return QList[QQuickPopup]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @modal.SET
  def _setModal(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent * QQuickOverlayPrivate::modal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('modal', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent * QQuickOverlayPrivate::modal
    self.uglySide.call(
        'ritual_set_20QQuickOverlayPrivate5modal', self._addressOf(value),
    )

  @modeless.SET
  def _setModeless(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent * QQuickOverlayPrivate::modeless'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('modeless', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent * QQuickOverlayPrivate::modeless
    self.uglySide.call(
        'ritual_set_20QQuickOverlayPrivate8modeless', self._addressOf(value),
    )

  @allPopups.SET
  def _setAllPopups(self, value: QList[QQuickPopup]) -> None:
    """
    Writes Qt's data member 'QList<QQuickPopup *>
    QQuickOverlayPrivate::allPopups'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickPopup
    if isinstance(value, (list, tuple)):
      value = QList[QQuickPopup](value)
    if not isinstance(value, QList[QQuickPopup]):
      raise TypeException('allPopups', value, QList[QQuickPopup])
    #  writes the data member QList<QQuickPopup *>
    #      QQuickOverlayPrivate::allPopups
    self.uglySide.call(
        'ritual_set_20QQuickOverlayPrivate9allPopups', self._valueOf(value),
    )

  @allDrawers.SET
  def _setAllDrawers(self, value: QList[QQuickPopup]) -> None:
    """
    Writes Qt's data member 'QList<QQuickPopup *>
    QQuickOverlayPrivate::allDrawers'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickPopup
    if isinstance(value, (list, tuple)):
      value = QList[QQuickPopup](value)
    if not isinstance(value, QList[QQuickPopup]):
      raise TypeException('allDrawers', value, QList[QQuickPopup])
    #  writes the data member QList<QQuickPopup *>
    #      QQuickOverlayPrivate::allDrawers
    self.uglySide.call(
        'ritual_set_20QQuickOverlayPrivate10allDrawers',
        self._valueOf(value),
    )

  @closeCascadeStopped.SET
  def _setCloseCascadeStopped(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickOverlayPrivate::closeCascadeStopped'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('closeCascadeStopped', value, bool)
    #  writes the data member bool QQuickOverlayPrivate::closeCascadeStopped
    self.uglySide.call(
        'ritual_set_20QQuickOverlayPrivate19closeCascadeStopped', value,
    )

  @overload(QQuickPopup)
  @overload(NoneType)
  def setMouseGrabberPopup(self, popup: Optional[QQuickPopup]) -> None:
    """
    Calls Qt's 'void QQuickOverlayPrivate::setMouseGrabberPopup(QQuickPopup
    *popup)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#setMouseGrabberPopup

    Parameters
    ----------

    popup : Optional[QQuickPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickOverlayPrivate::setMouseGrabberPopup(QQuickPopup *popup)
    self.uglySide.call(
        'ritual_ZN20QQuickOverlayPrivate20setMouseGrabberPopupEP11QQuickPop'
        'up',
        self._addressOf(popup),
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
    'QQuickOverlayPrivate::QQuickOverlayPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#QQuickOverlayPrivate
    """
    #  QQuickOverlayPrivate::QQuickOverlayPrivate()
    self._noteCreation(QQuickOverlayPrivate, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN20QQuickOverlayPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickOverlay]:
    """
    Calls Qt's 'QQuickOverlay *QQuickOverlayPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickoverlayprivate.html#q_func

    Returns
    -------

    Optional[QQuickOverlay]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickOverlay *QQuickOverlayPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QQuickOverlayPrivate6q_funcEv')
    from . import QQuickOverlay
    return QQuickOverlay._cuteAt(address)

  @overload(QPointerEvent)
  @overload(NoneType)
  def eatEventIfBlockedByModal(self, event: Optional[QPointerEvent]) -> bool:
    """
    Calls Qt's 'bool
    QQuickOverlayPrivate::eatEventIfBlockedByModal(QPointerEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#eatEventIfBlockedByModal

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickOverlayPrivate::eatEventIfBlockedByModal(QPointerEvent
    #      *event)
    return self.uglySide.call(
        'ritual_ZN20QQuickOverlayPrivate24eatEventIfBlockedByModalEP13QPoin'
        'terEvent',
        self._addressOf(event),
    )

  @overload(QEvent, QPointF)
  @overload(NoneType, QPointF)
  def startDrag(self, event: Optional[QEvent], pos: QPointF) -> bool:
    """
    Calls Qt's 'bool QQuickOverlayPrivate::startDrag(QEvent *event, const
    QPointF &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#startDrag

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QQuickOverlayPrivate::startDrag(QEvent *event, const QPointF
    #      &pos)
    return self.uglySide.call(
        'ritual_ZN20QQuickOverlayPrivate9startDragEP6QEventRK7QPointF',
        self._addressOf(event), self._valueOf(pos, 'QPointF'),
    )

  @overload(QQuickItem, QEvent, QQuickPopup)
  @overload(QQuickItem, QEvent, NoneType)
  @overload(QQuickItem, NoneType, QQuickPopup)
  @overload(QQuickItem, NoneType, NoneType)
  @overload(NoneType, QEvent, QQuickPopup)
  @overload(NoneType, QEvent, NoneType)
  @overload(NoneType, NoneType, QQuickPopup)
  @overload(NoneType, NoneType, NoneType)
  def handlePress(
      self,
      source: Optional[QQuickItem],
      event: Optional[QEvent],
      target: Optional[QQuickPopup],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickOverlayPrivate::handlePress(QQuickItem *source,
    QEvent *event, QQuickPopup *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#handlePress

    Parameters
    ----------

    source : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    target : Optional[QQuickPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickOverlayPrivate::handlePress(QQuickItem *source, QEvent
    #      *event, QQuickPopup *target)
    return self.uglySide.call(
        'ritual_ZN20QQuickOverlayPrivate11handlePressEP10QQuickItemP6QEvent'
        'P11QQuickPopup',
        self._addressOf(source), self._addressOf(event),
        self._addressOf(target),
    )

  @overload(QQuickItem, QEvent, QQuickPopup)
  @overload(QQuickItem, QEvent, NoneType)
  @overload(QQuickItem, NoneType, QQuickPopup)
  @overload(QQuickItem, NoneType, NoneType)
  @overload(NoneType, QEvent, QQuickPopup)
  @overload(NoneType, QEvent, NoneType)
  @overload(NoneType, NoneType, QQuickPopup)
  @overload(NoneType, NoneType, NoneType)
  def handleMove(
      self,
      source: Optional[QQuickItem],
      event: Optional[QEvent],
      target: Optional[QQuickPopup],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickOverlayPrivate::handleMove(QQuickItem *source,
    QEvent *event, QQuickPopup *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#handleMove

    Parameters
    ----------

    source : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    target : Optional[QQuickPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickOverlayPrivate::handleMove(QQuickItem *source, QEvent
    #      *event, QQuickPopup *target)
    return self.uglySide.call(
        'ritual_ZN20QQuickOverlayPrivate10handleMoveEP10QQuickItemP6QEventP'
        '11QQuickPopup',
        self._addressOf(source), self._addressOf(event),
        self._addressOf(target),
    )

  @overload(QQuickItem, QEvent, QQuickPopup)
  @overload(QQuickItem, QEvent, NoneType)
  @overload(QQuickItem, NoneType, QQuickPopup)
  @overload(QQuickItem, NoneType, NoneType)
  @overload(NoneType, QEvent, QQuickPopup)
  @overload(NoneType, QEvent, NoneType)
  @overload(NoneType, NoneType, QQuickPopup)
  @overload(NoneType, NoneType, NoneType)
  def handleRelease(
      self,
      source: Optional[QQuickItem],
      event: Optional[QEvent],
      target: Optional[QQuickPopup],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickOverlayPrivate::handleRelease(QQuickItem *source,
    QEvent *event, QQuickPopup *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#handleRelease

    Parameters
    ----------

    source : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    target : Optional[QQuickPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickOverlayPrivate::handleRelease(QQuickItem *source, QEvent
    #      *event, QQuickPopup *target)
    return self.uglySide.call(
        'ritual_ZN20QQuickOverlayPrivate13handleReleaseEP10QQuickItemP6QEve'
        'ntP11QQuickPopup',
        self._addressOf(source), self._addressOf(event),
        self._addressOf(target),
    )

  @overload(QQuickItem, QMouseEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QMouseEvent)
  @overload(NoneType, NoneType)
  @overload(QQuickItem, QMouseEvent, QQuickPopup)
  @overload(QQuickItem, QMouseEvent, NoneType)
  @overload(QQuickItem, NoneType, QQuickPopup)
  @overload(QQuickItem, NoneType, NoneType)
  @overload(NoneType, QMouseEvent, QQuickPopup)
  @overload(NoneType, QMouseEvent, NoneType)
  @overload(NoneType, NoneType, QQuickPopup)
  @overload(NoneType, NoneType, NoneType)
  def handleMouseEvent(
      self,
      source: Optional[QQuickItem],
      event: Optional[QMouseEvent],
      target: Optional[QQuickPopup] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickOverlayPrivate::handleMouseEvent(QQuickItem
    *source, QMouseEvent *event, QQuickPopup *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#handleMouseEvent

    Parameters
    ----------

    source : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    target : Optional[QQuickPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QQuickOverlayPrivate::handleMouseEvent(QQuickItem *source,
    #      QMouseEvent *event, QQuickPopup *target)
    return self.uglySide.call(
        'ritual_ZN20QQuickOverlayPrivate16handleMouseEventEP10QQuickItemP11'
        'QMouseEventP11QQuickPopup',
        self._addressOf(source), self._addressOf(event),
        self._addressOf(target),
    )

  @overload(QQuickItem, QHoverEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QHoverEvent)
  @overload(NoneType, NoneType)
  @overload(QQuickItem, QHoverEvent, QQuickPopup)
  @overload(QQuickItem, QHoverEvent, NoneType)
  @overload(QQuickItem, NoneType, QQuickPopup)
  @overload(QQuickItem, NoneType, NoneType)
  @overload(NoneType, QHoverEvent, QQuickPopup)
  @overload(NoneType, QHoverEvent, NoneType)
  @overload(NoneType, NoneType, QQuickPopup)
  @overload(NoneType, NoneType, NoneType)
  def handleHoverEvent(
      self,
      source: Optional[QQuickItem],
      event: Optional[QHoverEvent],
      target: Optional[QQuickPopup] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickOverlayPrivate::handleHoverEvent(QQuickItem
    *source, QHoverEvent *event, QQuickPopup *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#handleHoverEvent

    Parameters
    ----------

    source : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    target : Optional[QQuickPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QQuickOverlayPrivate::handleHoverEvent(QQuickItem *source,
    #      QHoverEvent *event, QQuickPopup *target)
    return self.uglySide.call(
        'ritual_ZN20QQuickOverlayPrivate16handleHoverEventEP10QQuickItemP11'
        'QHoverEventP11QQuickPopup',
        self._addressOf(source), self._addressOf(event),
        self._addressOf(target),
    )

  @overload(QQuickItem, QTouchEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QTouchEvent)
  @overload(NoneType, NoneType)
  @overload(QQuickItem, QTouchEvent, QQuickPopup)
  @overload(QQuickItem, QTouchEvent, NoneType)
  @overload(QQuickItem, NoneType, QQuickPopup)
  @overload(QQuickItem, NoneType, NoneType)
  @overload(NoneType, QTouchEvent, QQuickPopup)
  @overload(NoneType, QTouchEvent, NoneType)
  @overload(NoneType, NoneType, QQuickPopup)
  @overload(NoneType, NoneType, NoneType)
  def handleTouchEvent(
      self,
      source: Optional[QQuickItem],
      event: Optional[QTouchEvent],
      target: Optional[QQuickPopup] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickOverlayPrivate::handleTouchEvent(QQuickItem
    *source, QTouchEvent *event, QQuickPopup *target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#handleTouchEvent

    Parameters
    ----------

    source : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    target : Optional[QQuickPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QQuickOverlayPrivate::handleTouchEvent(QQuickItem *source,
    #      QTouchEvent *event, QQuickPopup *target)
    return self.uglySide.call(
        'ritual_ZN20QQuickOverlayPrivate16handleTouchEventEP10QQuickItemP11'
        'QTouchEventP11QQuickPopup',
        self._addressOf(source), self._addressOf(event),
        self._addressOf(target),
    )

  @overload(QQuickPopup)
  @overload(NoneType)
  def addPopup(self, popup: Optional[QQuickPopup]) -> None:
    """
    Calls Qt's 'void QQuickOverlayPrivate::addPopup(QQuickPopup *popup)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickoverlayprivate.html#addPopup

    Parameters
    ----------

    popup : Optional[QQuickPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickOverlayPrivate::addPopup(QQuickPopup *popup)
    self.uglySide.call(
        'ritual_ZN20QQuickOverlayPrivate8addPopupEP11QQuickPopup',
        self._addressOf(popup),
    )

  @overload(QQuickPopup)
  @overload(NoneType)
  def removePopup(self, popup: Optional[QQuickPopup]) -> None:
    """
    Calls Qt's 'void QQuickOverlayPrivate::removePopup(QQuickPopup *popup)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#removePopup

    Parameters
    ----------

    popup : Optional[QQuickPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickOverlayPrivate::removePopup(QQuickPopup *popup)
    self.uglySide.call(
        'ritual_ZN20QQuickOverlayPrivate11removePopupEP11QQuickPopup',
        self._addressOf(popup),
    )

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      item: Optional[QQuickItem],
      change: QQuickGeometryChange,
      diff: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QQuickOverlayPrivate::itemGeometryChanged(QQuickItem
    *item, QQuickGeometryChange change, const QRectF &diff)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#itemGeometryChanged

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    diff : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickOverlayPrivate::itemGeometryChanged(QQuickItem *item,
    #      QQuickGeometryChange change, const QRectF &diff)
    ritual = (
        'ritual_ZN20QQuickOverlayPrivate19itemGeometryChangedEP10QQuickItem'
        '20QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QQuickOverlayPrivate19itemGeometryChangedEP10QQui'
          'ckItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(change), self._valueOf(diff),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemRotationChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickOverlayPrivate::itemRotationChanged(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#itemRotationChanged

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickOverlayPrivate::itemRotationChanged(QQuickItem *item)
    ritual = (
        'ritual_ZN20QQuickOverlayPrivate19itemRotationChangedEP10QQuickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QQuickOverlayPrivate19itemRotationChangedEP10QQui'
          'ckItem')
    self.uglySide.call(ritual, self._addressOf(item))

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void QQuickOverlayPrivate::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickoverlayprivate.html#updateGeometry
    """
    #  void QQuickOverlayPrivate::updateGeometry()
    self.uglySide.call('ritual_ZN20QQuickOverlayPrivate14updateGeometryEv')
