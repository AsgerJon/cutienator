"""
Qt3DRender::Quick::Scene2DSharedObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickScene2D/6.12.0/Qt3DQuickScene2D/private/scene2dsharedobject_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Quick::Scene2DSharedObject to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Scene2DSharedObject(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Quick::Scene2DSharedObject: a plain
  Python object standing in front of one C++
  Qt3DRender::Quick::Scene2DSharedObject.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Quick::Scene2DSharedObject that has a
  ritual and that Python can call so far, 16 names in all: 'isInitialized',
  'setInitialized', 'isQuitting', 'setQuitting', 'requestQuit',
  'requestInvalidate', 'requestRender', 'isSyncRequested',
  'clearSyncRequest', 'wait', 'wake', 'isPrepared', 'setPrepared',
  'disallowRender', 'canRender', 'cleanup'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  Qt3DRender::Quick::Scene2DSharedObject that Python can read are attributes,
  10 in all: 'm_renderControl', 'm_quickWindow', 'm_renderManager',
  'm_renderThread', 'm_renderObject', 'm_disallowed', 'm_quitting',
  'm_requestSync', 'm_prepared', 'm_initialized'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Quick::Scene2DSharedObject::~Scene2DSharedObject()':
    the destructor: Python never removes a C++
    Qt3DRender::Quick::Scene2DSharedObject.

  What to expect
  --------------

  - The C++ Qt3DRender::Quick::Scene2DSharedObject is created at the first
    use, not by 'Qt3DRender::Quick::Scene2DSharedObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Quick::Scene2DSharedObject.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Quick::Scene2DSharedObject'

  #  What C++ makes a Qt3DRender::Quick::Scene2DSharedObject of, unasked,
  #  where a Qt3DRender::Quick::Scene2DSharedObject is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a Qt3DRender::Quick::Scene2DSharedObject is
  #  taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Qt3DRender.Quick.Scene2DManager',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Quick::Scene2DSharedObject, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_renderControl = Field()
  m_quickWindow = Field()
  m_renderManager = Field()
  m_renderThread = Field()
  m_renderObject = Field()
  m_disallowed = Field()
  m_quitting = Field()
  m_requestSync = Field()
  m_prepared = Field()
  m_initialized = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderControl.GET
  def _getM_renderControl(self) -> Optional[QQuickRenderControl]:
    """
    Reads Qt's data member 'QQuickRenderControl *
    Qt3DRender::Quick::Scene2DSharedObject::m_renderControl'.
    """
    #  reads the data member QQuickRenderControl *
    #      Qt3DRender::Quick::Scene2DSharedObject::m_renderControl
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick19Scene2DSharedObject15m_renderContro'
        'l',
    )
    from ..QtQuick import QQuickRenderControl
    return QQuickRenderControl._cuteAt(address)

  @m_quickWindow.GET
  def _getM_quickWindow(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow *
    Qt3DRender::Quick::Scene2DSharedObject::m_quickWindow'.
    """
    #  reads the data member QQuickWindow *
    #      Qt3DRender::Quick::Scene2DSharedObject::m_quickWindow
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick19Scene2DSharedObject13m_quickWindow',
    )
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @m_renderManager.GET
  def _getM_renderManager(self) -> Optional[Qt3DRender.Quick.Scene2DManager]:
    """
    Reads Qt's data member 'Qt3DRender::Quick::Scene2DManager *
    Qt3DRender::Quick::Scene2DSharedObject::m_renderManager'.
    """
    #  reads the data member Scene2DManager *
    #      Qt3DRender::Quick::Scene2DSharedObject::m_renderManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick19Scene2DSharedObject15m_renderManage'
        'r',
    )
    return Qt3DRender.Quick.Scene2DManager._cuteAt(address)

  @m_renderThread.GET
  def _getM_renderThread(self) -> Optional[QThread]:
    """
    Reads Qt's data member 'QThread *
    Qt3DRender::Quick::Scene2DSharedObject::m_renderThread'.
    """
    #  reads the data member QThread *
    #      Qt3DRender::Quick::Scene2DSharedObject::m_renderThread
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick19Scene2DSharedObject14m_renderThread',
    )
    from ..QtCore import QThread
    return QThread._cuteAt(address)

  @m_renderObject.GET
  def _getM_renderObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    Qt3DRender::Quick::Scene2DSharedObject::m_renderObject'.
    """
    #  reads the data member QObject *
    #      Qt3DRender::Quick::Scene2DSharedObject::m_renderObject
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick19Scene2DSharedObject14m_renderObject',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_disallowed.GET
  def _getM_disallowed(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Quick::Scene2DSharedObject::m_disallowed'.
    """
    #  reads the data member bool
    #      Qt3DRender::Quick::Scene2DSharedObject::m_disallowed
    return self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick19Scene2DSharedObject12m_disallowed',
    )

  @m_quitting.GET
  def _getM_quitting(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Quick::Scene2DSharedObject::m_quitting'.
    """
    #  reads the data member bool
    #      Qt3DRender::Quick::Scene2DSharedObject::m_quitting
    return self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick19Scene2DSharedObject10m_quitting',
    )

  @m_requestSync.GET
  def _getM_requestSync(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Quick::Scene2DSharedObject::m_requestSync'.
    """
    #  reads the data member bool
    #      Qt3DRender::Quick::Scene2DSharedObject::m_requestSync
    return self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick19Scene2DSharedObject13m_requestSync',
    )

  @m_prepared.GET
  def _getM_prepared(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Quick::Scene2DSharedObject::m_prepared'.
    """
    #  reads the data member bool
    #      Qt3DRender::Quick::Scene2DSharedObject::m_prepared
    return self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick19Scene2DSharedObject10m_prepared',
    )

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Quick::Scene2DSharedObject::m_initialized'.
    """
    #  reads the data member bool
    #      Qt3DRender::Quick::Scene2DSharedObject::m_initialized
    return self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick19Scene2DSharedObject13m_initialized',
    )

  def isInitialized(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Quick::Scene2DSharedObject::isInitialized()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html
    """
    #  bool Qt3DRender::Quick::Scene2DSharedObject::isInitialized() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender5Quick19Scene2DSharedObject13isInitializedEv',
    )

  def isQuitting(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Quick::Scene2DSharedObject::isQuitting()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html
    """
    #  bool Qt3DRender::Quick::Scene2DSharedObject::isQuitting() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender5Quick19Scene2DSharedObject10isQuittingEv',
    )

  def isSyncRequested(self) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Quick::Scene2DSharedObject::isSyncRequested() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html
    """
    #  bool Qt3DRender::Quick::Scene2DSharedObject::isSyncRequested() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender5Quick19Scene2DSharedObject15isSyncRequested'
        'Ev',
    )

  def isPrepared(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Quick::Scene2DSharedObject::isPrepared()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html
    """
    #  bool Qt3DRender::Quick::Scene2DSharedObject::isPrepared() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender5Quick19Scene2DSharedObject10isPreparedEv',
    )

  def canRender(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Quick::Scene2DSharedObject::canRender()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html
    """
    #  bool Qt3DRender::Quick::Scene2DSharedObject::canRender() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender5Quick19Scene2DSharedObject9canRenderEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderControl.SET
  def _setM_renderControl(self, value: QQuickRenderControl) -> None:
    """
    Writes Qt's data member 'QQuickRenderControl *
    Qt3DRender::Quick::Scene2DSharedObject::m_renderControl'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickRenderControl
    if not isinstance(value, (QQuickRenderControl, NoneType)):
      raise TypeException(
          'm_renderControl', value, QQuickRenderControl, NoneType)
    #  writes the data member QQuickRenderControl *
    #      Qt3DRender::Quick::Scene2DSharedObject::m_renderControl
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick19Scene2DSharedObject15m_renderContro'
        'l',
        self._addressOf(value),
    )

  @m_quickWindow.SET
  def _setM_quickWindow(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow *
    Qt3DRender::Quick::Scene2DSharedObject::m_quickWindow'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('m_quickWindow', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow *
    #      Qt3DRender::Quick::Scene2DSharedObject::m_quickWindow
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick19Scene2DSharedObject13m_quickWindow',
        self._addressOf(value),
    )

  @m_renderManager.SET
  def _setM_renderManager(
      self,
      value: Qt3DRender.Quick.Scene2DManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Quick::Scene2DManager *
    Qt3DRender::Quick::Scene2DSharedObject::m_renderManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Quick.Scene2DManager, NoneType)):
      raise TypeException(
          'm_renderManager', value, Qt3DRender.Quick.Scene2DManager, NoneType)
    #  writes the data member Scene2DManager *
    #      Qt3DRender::Quick::Scene2DSharedObject::m_renderManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick19Scene2DSharedObject15m_renderManage'
        'r',
        self._addressOf(value),
    )

  @m_renderThread.SET
  def _setM_renderThread(self, value: QThread) -> None:
    """
    Writes Qt's data member 'QThread *
    Qt3DRender::Quick::Scene2DSharedObject::m_renderThread'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QThread
    if not isinstance(value, (QThread, NoneType)):
      raise TypeException('m_renderThread', value, QThread, NoneType)
    #  writes the data member QThread *
    #      Qt3DRender::Quick::Scene2DSharedObject::m_renderThread
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick19Scene2DSharedObject14m_renderThread',
        self._addressOf(value),
    )

  @m_renderObject.SET
  def _setM_renderObject(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    Qt3DRender::Quick::Scene2DSharedObject::m_renderObject'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_renderObject', value, QObject, NoneType)
    #  writes the data member QObject *
    #      Qt3DRender::Quick::Scene2DSharedObject::m_renderObject
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick19Scene2DSharedObject14m_renderObject',
        self._addressOf(value, 'QObject'),
    )

  @m_disallowed.SET
  def _setM_disallowed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Quick::Scene2DSharedObject::m_disallowed'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_disallowed', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Quick::Scene2DSharedObject::m_disallowed
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick19Scene2DSharedObject12m_disallowed',
        value,
    )

  @m_quitting.SET
  def _setM_quitting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Quick::Scene2DSharedObject::m_quitting'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_quitting', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Quick::Scene2DSharedObject::m_quitting
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick19Scene2DSharedObject10m_quitting',
        value,
    )

  @m_requestSync.SET
  def _setM_requestSync(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Quick::Scene2DSharedObject::m_requestSync'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_requestSync', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Quick::Scene2DSharedObject::m_requestSync
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick19Scene2DSharedObject13m_requestSync',
        value,
    )

  @m_prepared.SET
  def _setM_prepared(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Quick::Scene2DSharedObject::m_prepared'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_prepared', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Quick::Scene2DSharedObject::m_prepared
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick19Scene2DSharedObject10m_prepared',
        value,
    )

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Quick::Scene2DSharedObject::m_initialized'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Quick::Scene2DSharedObject::m_initialized
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick19Scene2DSharedObject13m_initialized',
        value,
    )

  def setInitialized(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Quick::Scene2DSharedObject::setInitialized()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html
    """
    #  void Qt3DRender::Quick::Scene2DSharedObject::setInitialized()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject14setInitializedEv',
    )

  def setQuitting(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Quick::Scene2DSharedObject::setQuitting()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html
    """
    #  void Qt3DRender::Quick::Scene2DSharedObject::setQuitting()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject11setQuittingEv',
    )

  def setPrepared(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Quick::Scene2DSharedObject::setPrepared()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html
    """
    #  void Qt3DRender::Quick::Scene2DSharedObject::setPrepared()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject11setPreparedEv',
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

  @overload(WAIT['Qt3DRender.Quick.Scene2DManager'])
  @overload(NoneType)
  def __init__(
      self,
      manager: Optional[Qt3DRender.Quick.Scene2DManager],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Quick::Scene2DSharedObject::Scene2DSharedObject(
    Scene2DManager *manager)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html

    Parameters
    ----------

    manager : Optional[Qt3DRender.Quick.Scene2DManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DRender::Quick::Scene2DSharedObject::Scene2DSharedObject(
    #      Scene2DManager *manager)
    self._noteCreation(Scene2DSharedObject, lambda: Rituals.callFrom(
        'Qt3DQuickScene2D',
        'ritual_ZN10Qt3DRender5Quick19Scene2DSharedObjectC1EPNS0_14Scene2DM'
        'anagerE',
        self._addressOf(manager),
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

  def requestQuit(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Quick::Scene2DSharedObject::requestQuit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html
    """
    #  void Qt3DRender::Quick::Scene2DSharedObject::requestQuit()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject11requestQuitEv',
    )

  def requestInvalidate(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Quick::Scene2DSharedObject::requestInvalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html
    """
    #  void Qt3DRender::Quick::Scene2DSharedObject::requestInvalidate()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject17requestInvalidat'
        'eEv',
    )

  @overload(bool)
  def requestRender(self, sync: bool) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Quick::Scene2DSharedObject::requestRender(bool sync)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html

    Parameters
    ----------

    sync : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Quick::Scene2DSharedObject::requestRender(bool sync)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject13requestRenderEb',
        sync,
    )

  def clearSyncRequest(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Quick::Scene2DSharedObject::clearSyncRequest()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html
    """
    #  void Qt3DRender::Quick::Scene2DSharedObject::clearSyncRequest()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject16clearSyncRequest'
        'Ev',
    )

  def wait(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Quick::Scene2DSharedObject::wait()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html#wait
    """
    #  void Qt3DRender::Quick::Scene2DSharedObject::wait()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject4waitEv',
    )

  def wake(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Quick::Scene2DSharedObject::wake()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html#wake
    """
    #  void Qt3DRender::Quick::Scene2DSharedObject::wake()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject4wakeEv',
    )

  def disallowRender(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Quick::Scene2DSharedObject::disallowRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html
    """
    #  void Qt3DRender::Quick::Scene2DSharedObject::disallowRender()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject14disallowRenderEv',
    )

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Quick::Scene2DSharedObject::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dsharedobject.html#cleanup
    """
    #  void Qt3DRender::Quick::Scene2DSharedObject::cleanup()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick19Scene2DSharedObject7cleanupEv',
    )
