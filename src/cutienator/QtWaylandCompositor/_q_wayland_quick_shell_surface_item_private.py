"""
QWaylandQuickShellSurfaceItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandquickshellsurfaceitem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWaylandQuickShellSurfaceItemPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QWaylandQuickItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QWaylandQuickShellSurfaceItem, QWaylandShellSurface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWaylandQuickShellSurfaceItem = WAIT['QWaylandQuickShellSurfaceItem']
  QWaylandShellSurface = WAIT['QWaylandShellSurface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandQuickShellSurfaceItemPrivate(QWaylandQuickItemPrivate):
  """
  The cute side of Qt's QWaylandQuickShellSurfaceItemPrivate: a plain Python
  object standing in front of one C++ QWaylandQuickShellSurfaceItemPrivate.

  It is built on the cute 'QWaylandQuickItemPrivate', as Qt's
  QWaylandQuickShellSurfaceItemPrivate is built on Qt's
  QWaylandQuickItemPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandQuickShellSurfaceItemPrivate that has a
  ritual and that Python can call so far, 6 names in all: 'q_func',
  'setShellSurface', 'maybeCreateAutoPopup', 'get', 'raise_', 'lower'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QWaylandQuickShellSurfaceItemPrivate that Python can read are attributes, 6
  in all: 'm_shellIntegration', 'm_shellSurface', 'm_moveItem',
  'm_autoCreatePopupItems', 'staysOnTop', 'staysOnBottom'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QWaylandQuickShellSurfaceItem
    *QWaylandQuickShellSurfaceItemPrivate::q_func() const': takes in Python
    what 'QWaylandQuickShellSurfaceItem
    *QWaylandQuickShellSurfaceItemPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QWaylandShellSurface>
    QWaylandQuickShellSurfaceItemPrivate::m_shellSurface': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QWaylandQuickShellSurfaceItemPrivate is created at the first use,
    not by 'QWaylandQuickShellSurfaceItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandQuickShellSurfaceItemPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QWaylandQuickShellSurfaceItem)
  @overload(NoneType)
  def get(
      item: Optional[QWaylandQuickShellSurfaceItem],
  ) -> Optional[QWaylandQuickShellSurfaceItemPrivate]:
    """
    Calls Qt's 'QWaylandQuickShellSurfaceItemPrivate
    *QWaylandQuickShellSurfaceItemPrivate::get(QWaylandQuickShellSurfaceItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickshellsurfaceitemprivate.html#get

    Parameters
    ----------

    item : Optional[QWaylandQuickShellSurfaceItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWaylandQuickShellSurfaceItemPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandQuickShellSurfaceItemPrivate
    #      *QWaylandQuickShellSurfaceItemPrivate::get(
    #      QWaylandQuickShellSurfaceItem *item)
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN36QWaylandQuickShellSurfaceItemPrivate3getEP29QWaylandQui'
        'ckShellSurfaceItem',
        CuteMixin._addressOf(item),
    )
    return QWaylandQuickShellSurfaceItemPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandQuickShellSurfaceItemPrivate'

  #  A C++ QWaylandQuickShellSurfaceItemPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandQuickShellSurfaceItemPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWaylandQuickShellSurfaceItemPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_shellIntegration = Field()
  m_shellSurface = Field()
  m_moveItem = Field()
  m_autoCreatePopupItems = Field()
  staysOnTop = Field()
  staysOnBottom = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shellIntegration.GET
  def _getM_shellIntegration(
      self,
  ) -> Optional[QWaylandQuickShellIntegration]:
    """
    Reads Qt's data member 'QWaylandQuickShellIntegration *
    QWaylandQuickShellSurfaceItemPrivate::m_shellIntegration'.
    """
    #  reads the data member QWaylandQuickShellIntegration *
    #      QWaylandQuickShellSurfaceItemPrivate::m_shellIntegration
    address = self.uglySide.call(
        'ritual_get_36QWaylandQuickShellSurfaceItemPrivate18m_shellIntegrat'
        'ion',
    )
    from . import QWaylandQuickShellIntegration
    return QWaylandQuickShellIntegration._cuteAt(address)

  @m_shellSurface.GET
  def _getM_shellSurface(self) -> Optional[QWaylandShellSurface]:
    """
    Reads Qt's data member 'QPointer<QWaylandShellSurface>
    QWaylandQuickShellSurfaceItemPrivate::m_shellSurface'.
    """
    #  reads the data member QPointer<QWaylandShellSurface>
    #      QWaylandQuickShellSurfaceItemPrivate::m_shellSurface
    address = self.uglySide.call(
        'ritual_get_36QWaylandQuickShellSurfaceItemPrivate14m_shellSurface',
    )
    from . import QWaylandShellSurface
    return QWaylandShellSurface._cuteAt(address)

  @m_moveItem.GET
  def _getM_moveItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QWaylandQuickShellSurfaceItemPrivate::m_moveItem'.
    """
    #  reads the data member QQuickItem *
    #      QWaylandQuickShellSurfaceItemPrivate::m_moveItem
    address = self.uglySide.call(
        'ritual_get_36QWaylandQuickShellSurfaceItemPrivate10m_moveItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_autoCreatePopupItems.GET
  def _getM_autoCreatePopupItems(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWaylandQuickShellSurfaceItemPrivate::m_autoCreatePopupItems'.
    """
    #  reads the data member bool
    #      QWaylandQuickShellSurfaceItemPrivate::m_autoCreatePopupItems
    return self.uglySide.call(
        'ritual_get_36QWaylandQuickShellSurfaceItemPrivate22m_autoCreatePop'
        'upItems',
    )

  @staysOnTop.GET
  def _getStaysOnTop(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWaylandQuickShellSurfaceItemPrivate::staysOnTop'.
    """
    #  reads the data member bool
    #      QWaylandQuickShellSurfaceItemPrivate::staysOnTop
    return self.uglySide.call(
        'ritual_get_36QWaylandQuickShellSurfaceItemPrivate10staysOnTop',
    )

  @staysOnBottom.GET
  def _getStaysOnBottom(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWaylandQuickShellSurfaceItemPrivate::staysOnBottom'.
    """
    #  reads the data member bool
    #      QWaylandQuickShellSurfaceItemPrivate::staysOnBottom
    return self.uglySide.call(
        'ritual_get_36QWaylandQuickShellSurfaceItemPrivate13staysOnBottom',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shellIntegration.SET
  def _setM_shellIntegration(
      self,
      value: QWaylandQuickShellIntegration,
  ) -> None:
    """
    Writes Qt's data member 'QWaylandQuickShellIntegration *
    QWaylandQuickShellSurfaceItemPrivate::m_shellIntegration'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QWaylandQuickShellIntegration
    if not isinstance(value, (QWaylandQuickShellIntegration, NoneType)):
      raise TypeException(
          'm_shellIntegration', value, QWaylandQuickShellIntegration, NoneType)
    #  writes the data member QWaylandQuickShellIntegration *
    #      QWaylandQuickShellSurfaceItemPrivate::m_shellIntegration
    self.uglySide.call(
        'ritual_set_36QWaylandQuickShellSurfaceItemPrivate18m_shellIntegrat'
        'ion',
        self._addressOf(value),
    )

  @m_moveItem.SET
  def _setM_moveItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QWaylandQuickShellSurfaceItemPrivate::m_moveItem'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_moveItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QWaylandQuickShellSurfaceItemPrivate::m_moveItem
    self.uglySide.call(
        'ritual_set_36QWaylandQuickShellSurfaceItemPrivate10m_moveItem',
        self._addressOf(value),
    )

  @m_autoCreatePopupItems.SET
  def _setM_autoCreatePopupItems(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWaylandQuickShellSurfaceItemPrivate::m_autoCreatePopupItems'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoCreatePopupItems', value, bool)
    #  writes the data member bool
    #      QWaylandQuickShellSurfaceItemPrivate::m_autoCreatePopupItems
    self.uglySide.call(
        'ritual_set_36QWaylandQuickShellSurfaceItemPrivate22m_autoCreatePop'
        'upItems',
        value,
    )

  @staysOnTop.SET
  def _setStaysOnTop(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWaylandQuickShellSurfaceItemPrivate::staysOnTop'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('staysOnTop', value, bool)
    #  writes the data member bool
    #      QWaylandQuickShellSurfaceItemPrivate::staysOnTop
    self.uglySide.call(
        'ritual_set_36QWaylandQuickShellSurfaceItemPrivate10staysOnTop',
        value,
    )

  @staysOnBottom.SET
  def _setStaysOnBottom(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWaylandQuickShellSurfaceItemPrivate::staysOnBottom'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('staysOnBottom', value, bool)
    #  writes the data member bool
    #      QWaylandQuickShellSurfaceItemPrivate::staysOnBottom
    self.uglySide.call(
        'ritual_set_36QWaylandQuickShellSurfaceItemPrivate13staysOnBottom',
        value,
    )

  @overload(QWaylandShellSurface)
  @overload(NoneType)
  def setShellSurface(
      self,
      shellSurface: Optional[QWaylandShellSurface],
  ) -> None:
    """
    Calls Qt's 'void QWaylandQuickShellSurfaceItemPrivate::setShellSurface(
    QWaylandShellSurface *shellSurface)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickshellsurfaceitemprivate.html

    Parameters
    ----------

    shellSurface : Optional[QWaylandShellSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQuickShellSurfaceItemPrivate::setShellSurface(
    #      QWaylandShellSurface *shellSurface)
    self.uglySide.call(
        'ritual_ZN36QWaylandQuickShellSurfaceItemPrivate15setShellSurfaceEP'
        '20QWaylandShellSurface',
        self._addressOf(shellSurface),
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
    Notes what was given, for Qt's 'QWaylandQuickShellSurfaceItemPrivate::
    QWaylandQuickShellSurfaceItemPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickshellsurfaceitemprivate.html
    """
    #  QWaylandQuickShellSurfaceItemPrivate::
    #      QWaylandQuickShellSurfaceItemPrivate()
    self._noteCreation(
        QWaylandQuickShellSurfaceItemPrivate, lambda: Rituals.callFrom(
            'QtWaylandCompositor',
            'ritual_ZN36QWaylandQuickShellSurfaceItemPrivateC1Ev',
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

  def q_func(self) -> Optional[QWaylandQuickShellSurfaceItem]:
    """
    Calls Qt's 'QWaylandQuickShellSurfaceItem
    *QWaylandQuickShellSurfaceItemPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickshellsurfaceitemprivate.html#q_func

    Returns
    -------

    Optional[QWaylandQuickShellSurfaceItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandQuickShellSurfaceItem
    #      *QWaylandQuickShellSurfaceItemPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN36QWaylandQuickShellSurfaceItemPrivate6q_funcEv',
    )
    from . import QWaylandQuickShellSurfaceItem
    return QWaylandQuickShellSurfaceItem._cuteAt(address)

  @overload(QWaylandShellSurface)
  @overload(NoneType)
  def maybeCreateAutoPopup(
      self,
      shellSurface: Optional[QWaylandShellSurface],
  ) -> Optional[QWaylandQuickShellSurfaceItem]:
    """
    Calls Qt's 'QWaylandQuickShellSurfaceItem
    *QWaylandQuickShellSurfaceItemPrivate::maybeCreateAutoPopup(
    QWaylandShellSurface *shellSurface)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickshellsurfaceitemprivate.html

    Parameters
    ----------

    shellSurface : Optional[QWaylandShellSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWaylandQuickShellSurfaceItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandQuickShellSurfaceItem
    #      *QWaylandQuickShellSurfaceItemPrivate::maybeCreateAutoPopup(
    #      QWaylandShellSurface *shellSurface)
    address = self.uglySide.call(
        'ritual_ZN36QWaylandQuickShellSurfaceItemPrivate20maybeCreateAutoPo'
        'pupEP20QWaylandShellSurface',
        self._addressOf(shellSurface),
    )
    from . import QWaylandQuickShellSurfaceItem
    return QWaylandQuickShellSurfaceItem._cuteAt(address)

  def raise_(self) -> None:
    """
    Calls Qt's 'void QWaylandQuickShellSurfaceItemPrivate::raise()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickshellsurfaceitemprivate.html#raise
    """
    #  void QWaylandQuickShellSurfaceItemPrivate::raise()
    ritual = 'ritual_ZN36QWaylandQuickShellSurfaceItemPrivate5raiseEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN36QWaylandQuickShellSurfaceItemPrivate5raiseEv'
    self.uglySide.call(ritual)

  def lower(self) -> None:
    """
    Calls Qt's 'void QWaylandQuickShellSurfaceItemPrivate::lower()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandquickshellsurfaceitemprivate.html#lower
    """
    #  void QWaylandQuickShellSurfaceItemPrivate::lower()
    ritual = 'ritual_ZN36QWaylandQuickShellSurfaceItemPrivate5lowerEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN36QWaylandQuickShellSurfaceItemPrivate5lowerEv'
    self.uglySide.call(ritual)
