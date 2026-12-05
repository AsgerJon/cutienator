"""
QQuickPopupPositioner binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickpopuppositioner_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickPopupPositioner to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtQuick import QQuickItemChangeListener

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF
  from ..QtQuick import QQuickGeometryChange, QQuickItem
  from . import QQuickPopup
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QQuickPopup = WAIT['QQuickPopup']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPopupPositioner(QQuickItemChangeListener):
  """
  The cute side of Qt's QQuickPopupPositioner: a plain Python object standing
  in front of one C++ QQuickPopupPositioner.

  It is built on the cute 'QQuickItemChangeListener', as Qt's
  QQuickPopupPositioner is built on Qt's QQuickItemChangeListener, and has
  everything that class has.

  C++ hands a QQuickPopupPositioner around as a copy, so every C++
  QQuickPopupPositioner behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickPopupPositioner that has a ritual and that
  Python can call so far, 10 names in all: 'popup', 'parentItem',
  'setParentItem', 'reposition', 'itemGeometryChanged', 'itemParentChanged',
  'itemChildRemoved', 'removeAncestorListeners', 'addAncestorListeners',
  'repositionPopupWindow'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QQuickPopupPositioner that Python can
  read are attributes, 4 in all: 'm_positioning', 'm_parentItem', 'm_popup',
  'm_popupScale'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickPopupPositioner::~QQuickPopupPositioner()': the destructor:
    Python removes its C++ QQuickPopupPositioner by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQuickPopupPositioner is created at the first use, not by
    'QQuickPopupPositioner(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickPopupPositioner back gives a copy the ritual
    made for Python, in a new cute QQuickPopupPositioner.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPopupPositioner'

  #  A C++ QQuickPopupPositioner Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPopupPositioner'

  #  The functions Qt calls itself that QQuickPopupPositioner is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'reposition': (
          ('_ZN21QQuickPopupPositioner10repositionEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Qt's '~QQuickPopupPositioner()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickPopupPositioner behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QQuickPopupPositionerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPopupPositioner, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_positioning = Field()
  m_parentItem = Field()
  m_popup = Field()
  m_popupScale = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_positioning.GET
  def _getM_positioning(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPositioner::m_positioning'.
    """
    #  reads the data member bool QQuickPopupPositioner::m_positioning
    return self.uglySide.call(
        'ritual_get_21QQuickPopupPositioner13m_positioning',
    )

  @m_parentItem.GET
  def _getM_parentItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickPopupPositioner::m_parentItem'.
    """
    #  reads the data member QQuickItem * QQuickPopupPositioner::m_parentItem
    address = self.uglySide.call(
        'ritual_get_21QQuickPopupPositioner12m_parentItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_popup.GET
  def _getM_popup(self) -> Optional[QQuickPopup]:
    """
    Reads Qt's data member 'QQuickPopup * QQuickPopupPositioner::m_popup'.
    """
    #  reads the data member QQuickPopup * QQuickPopupPositioner::m_popup
    address = self.uglySide.call(
        'ritual_get_21QQuickPopupPositioner7m_popup',
    )
    from . import QQuickPopup
    return QQuickPopup._cuteAt(address)

  @m_popupScale.GET
  def _getM_popupScale(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPopupPositioner::m_popupScale'.
    """
    #  reads the data member qreal QQuickPopupPositioner::m_popupScale
    return self.uglySide.call(
        'ritual_get_21QQuickPopupPositioner12m_popupScale',
    )

  def popup(self) -> Optional[QQuickPopup]:
    """
    Calls Qt's 'QQuickPopup *QQuickPopupPositioner::popup() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopuppositioner.html#popup

    Returns
    -------

    Optional[QQuickPopup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPopup *QQuickPopupPositioner::popup() const
    address = self.uglySide.call('ritual_ZNK21QQuickPopupPositioner5popupEv')
    from . import QQuickPopup
    return QQuickPopup._cuteAt(address)

  def parentItem(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickPopupPositioner::parentItem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopuppositioner.html#parentItem

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickPopupPositioner::parentItem() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickPopupPositioner10parentItemEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_positioning.SET
  def _setM_positioning(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPositioner::m_positioning'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_positioning', value, bool)
    #  writes the data member bool QQuickPopupPositioner::m_positioning
    self.uglySide.call(
        'ritual_set_21QQuickPopupPositioner13m_positioning', value,
    )

  @m_parentItem.SET
  def _setM_parentItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickPopupPositioner::m_parentItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_parentItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickPopupPositioner::m_parentItem
    self.uglySide.call(
        'ritual_set_21QQuickPopupPositioner12m_parentItem',
        self._addressOf(value),
    )

  @m_popup.SET
  def _setM_popup(self, value: QQuickPopup) -> None:
    """
    Writes Qt's data member 'QQuickPopup * QQuickPopupPositioner::m_popup'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickPopup
    if not isinstance(value, (QQuickPopup, NoneType)):
      raise TypeException('m_popup', value, QQuickPopup, NoneType)
    #  writes the data member QQuickPopup * QQuickPopupPositioner::m_popup
    self.uglySide.call(
        'ritual_set_21QQuickPopupPositioner7m_popup', self._addressOf(value),
    )

  @m_popupScale.SET
  def _setM_popupScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPopupPositioner::m_popupScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_popupScale', value, int, float)
    #  writes the data member qreal QQuickPopupPositioner::m_popupScale
    self.uglySide.call(
        'ritual_set_21QQuickPopupPositioner12m_popupScale', value,
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setParentItem(self, parent: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickPopupPositioner::setParentItem(QQuickItem
    *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopuppositioner.html#setParentItem

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPopupPositioner::setParentItem(QQuickItem *parent)
    self.uglySide.call(
        'ritual_ZN21QQuickPopupPositioner13setParentItemEP10QQuickItem',
        self._addressOf(parent),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickPopupPositioner:
    """
    Gives a new QQuickPopupPositioner made by Qt's copy constructor: a C++
    QQuickPopupPositioner of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickPopupPositioner(self)

  def __deepcopy__(self, memo: dict) -> QQuickPopupPositioner:
    """As '__copy__': C++ copies a QQuickPopupPositioner whole."""
    return QQuickPopupPositioner(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQuickPopup)
  @overload(NoneType)
  def __init__(self, popup: Optional[QQuickPopup]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickPopupPositioner::QQuickPopupPositioner(QQuickPopup *popup)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopuppositioner.html#QQuickPopupPositioner

    Parameters
    ----------

    popup : Optional[QQuickPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickPopupPositioner::QQuickPopupPositioner(QQuickPopup *popup)
    self._noteCreation(QQuickPopupPositioner, lambda: Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN21QQuickPopupPositionerC1EP11QQuickPopup',
        self._addressOf(popup),
    ))

  @overload(THIS)
  def __init__(self, other: QQuickPopupPositioner) -> None:
    """
    Notes what was given, for Qt's
    'QQuickPopupPositioner::QQuickPopupPositioner(const QQuickPopupPositioner
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopuppositioner.html#QQuickPopupPositioner

    Parameters
    ----------

    other : QQuickPopupPositioner
      Passed on as a value: Qt reads the C++ QQuickPopupPositioner, which
      stays Python's own.
    """
    #  QQuickPopupPositioner::QQuickPopupPositioner(const
    #      QQuickPopupPositioner &other)
    self._noteCreation(QQuickPopupPositioner, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN21QQuickPopupPositionerC1ERKS_',
        self._valueOf(other),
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

  def reposition(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPositioner::reposition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopuppositioner.html#reposition
    """
    #  void QQuickPopupPositioner::reposition()
    ritual = 'ritual_ZN21QQuickPopupPositioner10repositionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickPopupPositioner10repositionEv'
    self.uglySide.call(ritual)

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      a0: Optional[QQuickItem],
      a1: QQuickGeometryChange,
      a2: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QQuickPopupPositioner::itemGeometryChanged(QQuickItem
    *a0, QQuickGeometryChange a1, const QRectF &a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopuppositioner.html#itemGeometryChanged

    Parameters
    ----------

    a0 : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    a2 : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickPopupPositioner::itemGeometryChanged(QQuickItem *a0,
    #      QQuickGeometryChange a1, const QRectF &a2)
    ritual = (
        'ritual_ZN21QQuickPopupPositioner19itemGeometryChangedEP10QQuickIte'
        'm20QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickPopupPositioner19itemGeometryChangedEP10QQu'
          'ickItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual, self._addressOf(a0), self._valueOf(a1), self._valueOf(a2),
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
    Calls Qt's 'void QQuickPopupPositioner::itemParentChanged(QQuickItem *a0,
    QQuickItem *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopuppositioner.html#itemParentChanged

    Parameters
    ----------

    a0 : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPopupPositioner::itemParentChanged(QQuickItem *a0,
    #      QQuickItem *parent)
    ritual = (
        'ritual_ZN21QQuickPopupPositioner17itemParentChangedEP10QQuickItemS'
        '1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickPopupPositioner17itemParentChangedEP10QQuic'
          'kItemS1_')
    self.uglySide.call(ritual, self._addressOf(a0), self._addressOf(parent))

  @overload(QQuickItem, QQuickItem)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QQuickItem)
  @overload(NoneType, NoneType)
  def itemChildRemoved(
      self,
      item: Optional[QQuickItem],
      child: Optional[QQuickItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickPopupPositioner::itemChildRemoved(QQuickItem *a0,
    QQuickItem *child)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopuppositioner.html#itemChildRemoved

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    child : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPopupPositioner::itemChildRemoved(QQuickItem *a0,
    #      QQuickItem *child)
    ritual = (
        'ritual_ZN21QQuickPopupPositioner16itemChildRemovedEP10QQuickItemS1'
        '_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickPopupPositioner16itemChildRemovedEP10QQuick'
          'ItemS1_')
    self.uglySide.call(ritual, self._addressOf(item), self._addressOf(child))

  @overload(QQuickItem)
  @overload(NoneType)
  def removeAncestorListeners(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickPopupPositioner::removeAncestorListeners(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopuppositioner.html#removeAncestorListeners

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPopupPositioner::removeAncestorListeners(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN21QQuickPopupPositioner23removeAncestorListenersEP10QQuic'
        'kItem',
        self._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def addAncestorListeners(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickPopupPositioner::addAncestorListeners(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopuppositioner.html#addAncestorListeners

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPopupPositioner::addAncestorListeners(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN21QQuickPopupPositioner20addAncestorListenersEP10QQuickIt'
        'em',
        self._addressOf(item),
    )

  def repositionPopupWindow(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPositioner::repositionPopupWindow()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopuppositioner.html#repositionPopupWindow
    """
    #  void QQuickPopupPositioner::repositionPopupWindow()
    self.uglySide.call(
        'ritual_ZN21QQuickPopupPositioner21repositionPopupWindowEv',
    )
