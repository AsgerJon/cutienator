"""
QtWayland::XdgPopupIntegration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandxdgshellintegration_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtWayland::XdgPopupIntegration to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QWaylandQuickShellIntegration

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class XdgPopupIntegration(QWaylandQuickShellIntegration):
  """
  The cute side of Qt's QtWayland::XdgPopupIntegration: a plain Python object
  standing in front of one C++ QtWayland::XdgPopupIntegration.

  It is built on the cute 'QWaylandQuickShellIntegration', as Qt's
  QtWayland::XdgPopupIntegration is built on Qt's
  QWaylandQuickShellIntegration, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtWayland::XdgPopupIntegration that has a ritual and
  that Python can call so far, 2 names in all: 'metaObject',
  'handleGeometryChanged'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QtWayland::XdgPopupIntegration that Python can read are attributes, 3 in
  all: 'm_item', 'm_xdgSurface', 'm_popup'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtWayland::XdgPopupIntegration::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QtWayland::XdgPopupIntegration::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 2 not a gap; 1 leans on 'QtWayland; 1
  leans on 'vtable for QtWayland.

  What to expect
  --------------

  - The C++ QtWayland::XdgPopupIntegration is created at the first use, not
    by 'QtWayland::XdgPopupIntegration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtWayland::XdgPopupIntegration.
  - Qt tells when it has removed the C++ QtWayland::XdgPopupIntegration.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtWayland::XdgPopupIntegration that has no cute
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
  __qt_class__ = 'QtWayland::XdgPopupIntegration'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtWayland::XdgPopupIntegration, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_item = Field()
  m_xdgSurface = Field()
  m_popup = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.GET
  def _getM_item(self) -> Optional[QWaylandQuickShellSurfaceItem]:
    """
    Reads Qt's data member 'QWaylandQuickShellSurfaceItem *
    QtWayland::XdgPopupIntegration::m_item'.
    """
    #  reads the data member QWaylandQuickShellSurfaceItem *
    #      QtWayland::XdgPopupIntegration::m_item
    address = self.uglySide.call(
        'ritual_get_9QtWayland19XdgPopupIntegration6m_item',
    )
    from . import QWaylandQuickShellSurfaceItem
    return QWaylandQuickShellSurfaceItem._cuteAt(address)

  @m_xdgSurface.GET
  def _getM_xdgSurface(self) -> Optional[QWaylandXdgSurface]:
    """
    Reads Qt's data member 'QWaylandXdgSurface *
    QtWayland::XdgPopupIntegration::m_xdgSurface'.
    """
    #  reads the data member QWaylandXdgSurface *
    #      QtWayland::XdgPopupIntegration::m_xdgSurface
    address = self.uglySide.call(
        'ritual_get_9QtWayland19XdgPopupIntegration12m_xdgSurface',
    )
    from . import QWaylandXdgSurface
    return QWaylandXdgSurface._cuteAt(address)

  @m_popup.GET
  def _getM_popup(self) -> Optional[QWaylandXdgPopup]:
    """
    Reads Qt's data member 'QWaylandXdgPopup *
    QtWayland::XdgPopupIntegration::m_popup'.
    """
    #  reads the data member QWaylandXdgPopup *
    #      QtWayland::XdgPopupIntegration::m_popup
    address = self.uglySide.call(
        'ritual_get_9QtWayland19XdgPopupIntegration7m_popup',
    )
    from . import QWaylandXdgPopup
    return QWaylandXdgPopup._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QtWayland::XdgPopupIntegration::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-xdgpopupintegration.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtWayland::XdgPopupIntegration::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK9QtWayland19XdgPopupIntegration10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.SET
  def _setM_item(self, value: QWaylandQuickShellSurfaceItem) -> None:
    """
    Writes Qt's data member 'QWaylandQuickShellSurfaceItem *
    QtWayland::XdgPopupIntegration::m_item'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QWaylandQuickShellSurfaceItem
    if not isinstance(value, (QWaylandQuickShellSurfaceItem, NoneType)):
      raise TypeException(
          'm_item', value, QWaylandQuickShellSurfaceItem, NoneType)
    #  writes the data member QWaylandQuickShellSurfaceItem *
    #      QtWayland::XdgPopupIntegration::m_item
    self.uglySide.call(
        'ritual_set_9QtWayland19XdgPopupIntegration6m_item',
        self._addressOf(value),
    )

  @m_xdgSurface.SET
  def _setM_xdgSurface(self, value: QWaylandXdgSurface) -> None:
    """
    Writes Qt's data member 'QWaylandXdgSurface *
    QtWayland::XdgPopupIntegration::m_xdgSurface'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QWaylandXdgSurface
    if not isinstance(value, (QWaylandXdgSurface, NoneType)):
      raise TypeException(
          'm_xdgSurface', value, QWaylandXdgSurface, NoneType)
    #  writes the data member QWaylandXdgSurface *
    #      QtWayland::XdgPopupIntegration::m_xdgSurface
    self.uglySide.call(
        'ritual_set_9QtWayland19XdgPopupIntegration12m_xdgSurface',
        self._addressOf(value),
    )

  @m_popup.SET
  def _setM_popup(self, value: QWaylandXdgPopup) -> None:
    """
    Writes Qt's data member 'QWaylandXdgPopup *
    QtWayland::XdgPopupIntegration::m_popup'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QWaylandXdgPopup
    if not isinstance(value, (QWaylandXdgPopup, NoneType)):
      raise TypeException('m_popup', value, QWaylandXdgPopup, NoneType)
    #  writes the data member QWaylandXdgPopup *
    #      QtWayland::XdgPopupIntegration::m_popup
    self.uglySide.call(
        'ritual_set_9QtWayland19XdgPopupIntegration7m_popup',
        self._addressOf(value),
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
    Qt's 'QtWayland::XdgPopupIntegration::XdgPopupIntegration(
    QWaylandQuickShellSurfaceItem *item)': leans on 'vtable for
    QtWayland::XdgPopupIntegration', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QtWayland.XdgPopupIntegration.__init__' has no cute function yet. "
        "Qt's "
        "'QtWayland::XdgPopupIntegration::XdgPopupIntegration(QWaylandQuickS"
        "hellSurfaceItem *item)': leans on 'vtable for "
        "QtWayland::XdgPopupIntegration', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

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

  def handleGeometryChanged(self) -> None:
    """
    Calls Qt's 'void
    QtWayland::XdgPopupIntegration::handleGeometryChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-xdgpopupintegration.html
    """
    #  void QtWayland::XdgPopupIntegration::handleGeometryChanged()
    self.uglySide.call(
        'ritual_ZN9QtWayland19XdgPopupIntegration21handleGeometryChangedEv',
    )
