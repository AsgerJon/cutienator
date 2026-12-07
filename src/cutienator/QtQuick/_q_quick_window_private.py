"""
QQuickWindowPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickwindow_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickWindowPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QMetaObject, QSet
from ..QtGui import QWindowPrivate
from . import QQuickItem, QQuickWindow

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QPointF, QSize, QString
  from ..QtGui import QMouseEvent, QOpenGLContext, QPalette
  from ..QtGui import QRhiCommandBuffer, QRhiRenderTarget
  from . import QQuickDeliveryAgentPrivate, QQuickPalette
  from . import QQuickRenderControl, QSGNode, QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMouseEvent = WAIT['QMouseEvent']
  QObject = WAIT['QObject']
  QPalette = WAIT['QPalette']
  QPointF = WAIT['QPointF']
  QQuickPalette = WAIT['QQuickPalette']
  QQuickRenderControl = WAIT['QQuickRenderControl']
  QRhiCommandBuffer = WAIT['QRhiCommandBuffer']
  QSGNode = WAIT['QSGNode']
  QSize = WAIT['QSize']
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickWindowPrivate(QWindowPrivate):
  """
  The cute side of Qt's QQuickWindowPrivate: a plain Python object standing
  in front of one C++ QQuickWindowPrivate.

  It is built on the cute 'QWindowPrivate', as Qt's QQuickWindowPrivate is
  built on Qt's QWindowPrivate, and has everything that class has. Qt's
  QQuickWindowPrivate is built on Qt's
  QQuickPaletteProviderPrivateBase<QQuickWindow, QQuickWindowPrivate> as
  well, which is not reflected.

  What exists
  -----------

  Every function of Qt's QQuickWindowPrivate that has a ritual and that
  Python can call so far, 42 names in all: 'q_func', 'get', 'setPalette',
  'updateWindowPalette', 'updateChildrenPalettes', 'init',
  'deliveryAgentPrivate', 'updateCursor', 'clearFocusObject',
  'setFocusToTarget', 'maybeSynthesizeContextMenuEvent', 'dirtyItem',
  'cleanup', 'ensureCustomRenderTarget', 'setCustomCommandBuffer',
  'polishItems', 'forcePolish', 'invalidateFontData', 'syncSceneGraph',
  'renderSceneGraph', 'isRenderable', 'emitError',
  'createTextureFromNativeTexture', 'updateDirtyNodes', 'cleanupNodes',
  'cleanupNodesOnShutdown', 'updateDirtyNode', 'fireFrameSwapped',
  'fireAboutToStop', 'updateChildWindowStackingOrder', 'multiViewCount',
  'activeCustomRhiRenderTarget', 'data_append', 'data_count', 'data_at',
  'data_clear', 'data_removeLast', 'rhiCreationFailureMessage',
  'emitBeforeRenderPassRecording', 'emitAfterRenderPassRecording',
  'runAndClearJobs', 'openglContext'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QQuickWindowPrivate that Python
  can read are attributes, 43 in all: 'contentItem', 'parentlessItems',
  'deliveryAgent', 'cursorItem', 'cursorHandler', 'updatePaintNodeData',
  'dirtyItemList', 'cleanupNodeList', 'itemsToPolish',
  'lastReportedItemDevicePixelRatio', 'physicalDpiChangedConnection',
  'needsChildWindowStackingOrderUpdate', 'context', 'renderer',
  'visualizationMode', 'windowManager', 'renderControl', 'clearColor',
  'persistentGraphics', 'persistentSceneGraph', 'inDestructor',
  'customRenderTarget', 'customDeviceObjects', 'graphicsConfig',
  'incubationController', 'beforeSynchronizingJobs',
  'afterSynchronizingJobs', 'beforeRenderingJobs', 'afterRenderingJobs',
  'afterSwapJobs', 'rhiStateInfo', 'rhi', 'swapchain',
  'depthStencilForSwapchain', 'rpDescForSwapchain', 'hasActiveSwapchain',
  'hasRenderableSwapchain', 'swapchainJustBecameRenderable',
  'updatesEnabled', 'pendingFontUpdate', 'windowEventDispatch',
  'rmbContextMenuEventEnabled', 'windowPaletteRef'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickWindow *QQuickWindowPrivate::q_func() const': takes in
    Python what 'QQuickWindow *QQuickWindowPrivate::q_func()' takes.
  - Qt's 'const QQuickWindowPrivate *QQuickWindowPrivate::get(const
    QQuickWindow *c)': takes in Python what 'QQuickWindowPrivate
    *QQuickWindowPrivate::get(QQuickWindow *c)' takes.
  - Qt's 'QQuickWindowPrivate::~QQuickWindowPrivate()': the destructor:
    Python never removes a C++ QQuickWindowPrivate.
  - Qt's 'QQmlListProperty<QObject> QQuickWindowPrivate::data()': gives a
    type Python has no way to take yet.
  - Qt's 'std::pair<QQuickItem *, QQuickPointerHandler *>
    QQuickWindowPrivate::findCursorItemAndHandler(QQuickItem *item, const
    QPointF &localPos, const QPointF &scenePos) const': gives a type Python
    has no way to take yet.
  - Qt's 'writes the data member QQuickWindowIncubationController *
    QQuickWindowPrivate::incubationController': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickPalette>
    QQuickWindowPrivate::windowPaletteRef': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 52 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQuickWindowPrivate is created at the first use, not by
    'QQuickWindowPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickWindowPrivate.
  - Each name of Qt's QQuickWindowPrivate that has no cute function yet,
    'data', 'findCursorItemAndHandler', 'updateEffectiveOpacity',
    'updateEffectiveOpacityRoot', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's QQuickWindowPrivate has static functions beside functions of the
    object at 'cleanupNodesOnShutdown'. Through an object, as in C++, a call
    only a static function takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QQuickWindowPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class CustomEvents(CuteNum):
    """
    The enum 'QQuickWindowPrivate::CustomEvents' of Qt, with the 2 names Qt
    gives in it.
    """

    FullUpdateRequest = Kee[int](1001)
    TriggerContextCreationFailure = Kee[int](1002)

  class TextureFromNativeTextureFlag(CuteFlags):
    """
    The flags enum 'QQuickWindowPrivate::TextureFromNativeTextureFlag' of Qt,
    with the 1 names Qt gives in it. Qt names the type of its combinations
    'QQuickWindowPrivate::TextureFromNativeTextureFlags'.
    """

    NativeTextureIsExternalOES = 0x1

  TextureFromNativeTextureFlags = TextureFromNativeTextureFlag

  #  The classes Qt writes inside QQuickWindowPrivate, each a class in here
  #  as in C++.

  class Redirect(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickWindowPrivate::Redirect: a plain Python
    object standing in front of one C++ QQuickWindowPrivate::Redirect.

    C++ hands a QQuickWindowPrivate::Redirect around as a copy, so every C++
    QQuickWindowPrivate::Redirect behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuickWindowPrivate::Redirect yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickWindowPrivate::Redirect that Python can read are attributes, 3 in
    all: 'commandBuffer', 'rt', 'renderTargetDirty'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickWindowPrivate::Redirect::~Redirect()': the destructor:
      Python removes its C++ QQuickWindowPrivate::Redirect by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQuickWindowPrivate::Redirect is created at the first use, not
      by 'QQuickWindowPrivate::Redirect(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickWindowPrivate::Redirect back gives a copy the
      ritual made for Python, in a new cute QQuickWindowPrivate::Redirect.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickWindowPrivate::Redirect'

    #  Qt's '~QQuickWindowPrivate::Redirect()'. Naming it makes this a value
    #  class: Python owns every C++ QQuickWindowPrivate::Redirect behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QQuickWindowPrivate8RedirectD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickWindowPrivate::Redirect, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    commandBuffer = Field()
    rt = Field()
    renderTargetDirty = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @commandBuffer.GET
    def _getCommandBuffer(self) -> Optional[QRhiCommandBuffer]:
      """
      Reads Qt's data member 'QRhiCommandBuffer *
      QQuickWindowPrivate::Redirect::commandBuffer'.
      """
      #  reads the data member QRhiCommandBuffer *
      #      QQuickWindowPrivate::Redirect::commandBuffer
      address = self.uglySide.call(
          'ritual_get_19QQuickWindowPrivate8Redirect13commandBuffer',
      )
      from ..QtGui import QRhiCommandBuffer
      return QRhiCommandBuffer._cuteAt(address)

    @rt.GET
    def _getRt(self) -> QQuickWindowRenderTarget:
      """
      Reads Qt's data member 'QQuickWindowRenderTarget
      QQuickWindowPrivate::Redirect::rt' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QQuickWindowPrivate::Redirect. It keeps this object alive while it is
      held.
      """
      #  reads the data member QQuickWindowRenderTarget
      #      QQuickWindowPrivate::Redirect::rt
      address = self.uglySide.call(
          'ritual_get_19QQuickWindowPrivate8Redirect2rt',
      )
      from . import QQuickWindowRenderTarget
      return QQuickWindowRenderTarget._cuteInside(address, self)

    @renderTargetDirty.GET
    def _getRenderTargetDirty(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickWindowPrivate::Redirect::renderTargetDirty'.
      """
      #  reads the data member bool
      #      QQuickWindowPrivate::Redirect::renderTargetDirty
      return self.uglySide.call(
          'ritual_get_19QQuickWindowPrivate8Redirect17renderTargetDirty',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @commandBuffer.SET
    def _setCommandBuffer(self, value: QRhiCommandBuffer) -> None:
      """
      Writes Qt's data member 'QRhiCommandBuffer *
      QQuickWindowPrivate::Redirect::commandBuffer'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiCommandBuffer
      if not isinstance(value, (QRhiCommandBuffer, NoneType)):
        raise TypeException(
            'commandBuffer', value, QRhiCommandBuffer, NoneType)
      #  writes the data member QRhiCommandBuffer *
      #      QQuickWindowPrivate::Redirect::commandBuffer
      self.uglySide.call(
          'ritual_set_19QQuickWindowPrivate8Redirect13commandBuffer',
          self._addressOf(value),
      )

    @rt.SET
    def _setRt(self, value: QQuickWindowRenderTarget) -> None:
      """
      Writes Qt's data member 'QQuickWindowRenderTarget
      QQuickWindowPrivate::Redirect::rt'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QQuickWindowRenderTarget
      if not isinstance(value, QQuickWindowRenderTarget):
        raise TypeException('rt', value, QQuickWindowRenderTarget)
      #  writes the data member QQuickWindowRenderTarget
      #      QQuickWindowPrivate::Redirect::rt
      self.uglySide.call(
          'ritual_set_19QQuickWindowPrivate8Redirect2rt',
          self._valueOf(value),
      )

    @renderTargetDirty.SET
    def _setRenderTargetDirty(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickWindowPrivate::Redirect::renderTargetDirty'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('renderTargetDirty', value, bool)
      #  writes the data member bool
      #      QQuickWindowPrivate::Redirect::renderTargetDirty
      self.uglySide.call(
          'ritual_set_19QQuickWindowPrivate8Redirect17renderTargetDirty',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Redirect:
      """
      Gives a new QQuickWindowPrivate::Redirect made by Qt's copy
      constructor: a C++ QQuickWindowPrivate::Redirect of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickWindowPrivate.Redirect(self)

    def __deepcopy__(self, memo: dict) -> Redirect:
      """As '__copy__': C++ copies a QQuickWindowPrivate::Redirect whole."""
      return QQuickWindowPrivate.Redirect(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickWindowPrivate::Redirect::Redirect()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickwindowprivate-redirect.html#Redirect
      """
      #  QQuickWindowPrivate::Redirect::Redirect()
      self._noteCreation(
          QQuickWindowPrivate.Redirect, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN19QQuickWindowPrivate8RedirectC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickWindowPrivate.Redirect) -> None:
      """
      Notes what was given, for Qt's
      'QQuickWindowPrivate::Redirect::Redirect(const
      QQuickWindowPrivate::Redirect &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickwindowprivate-redirect.html#Redirect

      Parameters
      ----------

      other : QQuickWindowPrivate.Redirect
        Passed on as a value: Qt reads the C++ QQuickWindowPrivate::Redirect,
        which stays Python's own.
      """
      #  QQuickWindowPrivate::Redirect::Redirect(const
      #      QQuickWindowPrivate::Redirect &other)
      self._noteCreation(
          QQuickWindowPrivate.Redirect, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN19QQuickWindowPrivate8RedirectC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickWindow)
  @overload(NoneType)
  def get(c: Optional[QQuickWindow]) -> Optional[QQuickWindowPrivate]:
    """
    Calls Qt's 'QQuickWindowPrivate *QQuickWindowPrivate::get(QQuickWindow
    *c)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwindowprivate.html#get

    Parameters
    ----------

    c : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickWindowPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickWindowPrivate *QQuickWindowPrivate::get(QQuickWindow *c)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN19QQuickWindowPrivate3getEP12QQuickWindow',
        CuteMixin._addressOf(c),
    )
    return QQuickWindowPrivate._cuteAt(address)

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def data_append(property: Optional[int], o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QQuickWindowPrivate::data_append(QQmlListProperty<QObject> *a0, QObject
    *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#data_append

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickWindowPrivate::data_append(QQmlListProperty<QObject> *a0,
    #      QObject *a1)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN19QQuickWindowPrivate11data_appendEP16QQmlListPropertyI7Q'
        'ObjectEPS1_',
        property, CuteMixin._addressOf(o, 'QObject'),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_count(property: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickWindowPrivate::data_count(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#data_count

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QQuickWindowPrivate::data_count(QQmlListProperty<QObject>
    #      *a0)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN19QQuickWindowPrivate10data_countEP16QQmlListPropertyI7QO'
        'bjectE',
        property,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def data_at(property: Optional[int], i: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QQuickWindowPrivate::data_at(QQmlListProperty<QObject> *a0, qsizetype
    a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwindowprivate.html#data_at

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQuickWindowPrivate::data_at(QQmlListProperty<QObject> *a0,
    #      qsizetype a1)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN19QQuickWindowPrivate7data_atEP16QQmlListPropertyI7QObjec'
        'tEx',
        property, i,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_clear(property: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickWindowPrivate::data_clear(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#data_clear

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickWindowPrivate::data_clear(QQmlListProperty<QObject> *a0)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN19QQuickWindowPrivate10data_clearEP16QQmlListPropertyI7QO'
        'bjectE',
        property,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_removeLast(property: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickWindowPrivate::data_removeLast(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#data_removeLast

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickWindowPrivate::data_removeLast(QQmlListProperty<QObject>
    #      *a0)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN19QQuickWindowPrivate15data_removeLastEP16QQmlListPropert'
        'yI7QObjectE',
        property,
    )

  @staticmethod
  @overload(str, QString, QString)
  @overload(str, QString, NoneType)
  @overload(str, NoneType, QString)
  @overload(str, NoneType, NoneType)
  def rhiCreationFailureMessage(
      backendName: str,
      translatedMessage: Optional[QString],
      untranslatedMessage: Optional[QString],
  ) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::rhiCreationFailureMessage(const
    QString &backendName, QString *translatedMessage, QString
    *untranslatedMessage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#rhiCreationFailureMessage

    Parameters
    ----------

    backendName : str
      Passed on as it is: a QString is made of it for the call.

    translatedMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    untranslatedMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickWindowPrivate::rhiCreationFailureMessage(const QString
    #      &backendName, QString *translatedMessage, QString
    #      *untranslatedMessage)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN19QQuickWindowPrivate25rhiCreationFailureMessageERK7QStri'
        'ngPS0_S3_',
        backendName, CuteMixin._addressOf(translatedMessage),
        CuteMixin._addressOf(untranslatedMessage),
    )

  @staticmethod
  @overload(object)
  def emitBeforeRenderPassRecording(ud: object) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::emitBeforeRenderPassRecording(void
    *ud)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html

    Parameters
    ----------

    ud : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQuickWindowPrivate::emitBeforeRenderPassRecording(void *ud)
    ud = CuteMixin._memoryOf(ud, None, True)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN19QQuickWindowPrivate29emitBeforeRenderPassRecordingEPv',
        ud[0],
    )

  @staticmethod
  @overload(object)
  def emitAfterRenderPassRecording(ud: object) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::emitAfterRenderPassRecording(void
    *ud)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html

    Parameters
    ----------

    ud : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQuickWindowPrivate::emitAfterRenderPassRecording(void *ud)
    ud = CuteMixin._memoryOf(ud, None, True)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN19QQuickWindowPrivate28emitAfterRenderPassRecordingEPv',
        ud[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWindowPrivate'

  #  A C++ QQuickWindowPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickWindowPrivate'

  #  The functions Qt calls itself that QQuickWindowPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setPalette': (
          ('_ZN19QQuickWindowPrivate10setPaletteEP13QQuickPalette',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickPalette'),
           )),
      ),
      'updateChildrenPalettes': (
          ('_ZN19QQuickWindowPrivate22updateChildrenPalettesERK8QPalette',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QPalette'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickWindowPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  contentItem = Field()
  parentlessItems = Field()
  deliveryAgent = Field()
  cursorItem = Field()
  cursorHandler = Field()
  updatePaintNodeData = Field()
  dirtyItemList = Field()
  cleanupNodeList = Field()
  itemsToPolish = Field()
  lastReportedItemDevicePixelRatio = Field()
  physicalDpiChangedConnection = Field()
  needsChildWindowStackingOrderUpdate = Field()
  context = Field()
  renderer = Field()
  visualizationMode = Field()
  windowManager = Field()
  renderControl = Field()
  clearColor = Field()
  persistentGraphics = Field()
  persistentSceneGraph = Field()
  inDestructor = Field()
  customRenderTarget = Field()
  customDeviceObjects = Field()
  graphicsConfig = Field()
  incubationController = Field()
  beforeSynchronizingJobs = Field()
  afterSynchronizingJobs = Field()
  beforeRenderingJobs = Field()
  afterRenderingJobs = Field()
  afterSwapJobs = Field()
  rhiStateInfo = Field()
  rhi = Field()
  swapchain = Field()
  depthStencilForSwapchain = Field()
  rpDescForSwapchain = Field()
  hasActiveSwapchain = Field()
  hasRenderableSwapchain = Field()
  swapchainJustBecameRenderable = Field()
  updatesEnabled = Field()
  pendingFontUpdate = Field()
  windowEventDispatch = Field()
  rmbContextMenuEventEnabled = Field()
  windowPaletteRef = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @contentItem.GET
  def _getContentItem(self) -> Optional[QQuickRootItem]:
    """
    Reads Qt's data member 'QQuickRootItem *
    QQuickWindowPrivate::contentItem'.
    """
    #  reads the data member QQuickRootItem *
    #      QQuickWindowPrivate::contentItem
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate11contentItem',
    )
    from . import QQuickRootItem
    return QQuickRootItem._cuteAt(address)

  @parentlessItems.GET
  def _getParentlessItems(self) -> QSet[QQuickItem]:
    """
    Reads Qt's data member 'QSet<QQuickItem *>
    QQuickWindowPrivate::parentlessItems' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QQuickItem *>
    #      QQuickWindowPrivate::parentlessItems
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate15parentlessItems',
    )
    return QSet[QQuickItem]._cuteInside(address, self)

  @deliveryAgent.GET
  def _getDeliveryAgent(self) -> Optional[QQuickDeliveryAgent]:
    """
    Reads Qt's data member 'QQuickDeliveryAgent *
    QQuickWindowPrivate::deliveryAgent'.
    """
    #  reads the data member QQuickDeliveryAgent *
    #      QQuickWindowPrivate::deliveryAgent
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate13deliveryAgent',
    )
    from . import QQuickDeliveryAgent
    return QQuickDeliveryAgent._cuteAt(address)

  @cursorItem.GET
  def _getCursorItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickWindowPrivate::cursorItem'.
    """
    #  reads the data member QQuickItem * QQuickWindowPrivate::cursorItem
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate10cursorItem',
    )
    return QQuickItem._cuteAt(address)

  @cursorHandler.GET
  def _getCursorHandler(self) -> Optional[QQuickPointerHandler]:
    """
    Reads Qt's data member 'QQuickPointerHandler *
    QQuickWindowPrivate::cursorHandler'.
    """
    #  reads the data member QQuickPointerHandler *
    #      QQuickWindowPrivate::cursorHandler
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate13cursorHandler',
    )
    from . import QQuickPointerHandler
    return QQuickPointerHandler._cuteAt(address)

  @updatePaintNodeData.GET
  def _getUpdatePaintNodeData(self) -> QQuickItem.UpdatePaintNodeData:
    """
    Reads Qt's data member 'QQuickItem::UpdatePaintNodeData
    QQuickWindowPrivate::updatePaintNodeData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickItem::UpdatePaintNodeData
    #      QQuickWindowPrivate::updatePaintNodeData
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate19updatePaintNodeData',
    )
    return QQuickItem.UpdatePaintNodeData._cuteInside(address, self)

  @dirtyItemList.GET
  def _getDirtyItemList(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickWindowPrivate::dirtyItemList'.
    """
    #  reads the data member QQuickItem * QQuickWindowPrivate::dirtyItemList
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate13dirtyItemList',
    )
    return QQuickItem._cuteAt(address)

  @cleanupNodeList.GET
  def _getCleanupNodeList(self) -> QList[QSGNode]:
    """
    Reads Qt's data member 'QList<QSGNode *>
    QQuickWindowPrivate::cleanupNodeList' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSGNode *>
    #      QQuickWindowPrivate::cleanupNodeList
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate15cleanupNodeList',
    )
    from . import QSGNode
    return QList[QSGNode]._cuteInside(address, self)

  @itemsToPolish.GET
  def _getItemsToPolish(self) -> QList[QQuickItem]:
    """
    Reads Qt's data member 'QList<QQuickItem *>
    QQuickWindowPrivate::itemsToPolish' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickItem *>
    #      QQuickWindowPrivate::itemsToPolish
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate13itemsToPolish',
    )
    return QList[QQuickItem]._cuteInside(address, self)

  @lastReportedItemDevicePixelRatio.GET
  def _getLastReportedItemDevicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickWindowPrivate::lastReportedItemDevicePixelRatio'.
    """
    #  reads the data member qreal
    #      QQuickWindowPrivate::lastReportedItemDevicePixelRatio
    return self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate32lastReportedItemDevicePixelRatio',
    )

  @physicalDpiChangedConnection.GET
  def _getPhysicalDpiChangedConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQuickWindowPrivate::physicalDpiChangedConnection' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQuickWindowPrivate::physicalDpiChangedConnection
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate28physicalDpiChangedConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @needsChildWindowStackingOrderUpdate.GET
  def _getNeedsChildWindowStackingOrderUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickWindowPrivate::needsChildWindowStackingOrderUpdate'.
    """
    #  reads the data member bool
    #      QQuickWindowPrivate::needsChildWindowStackingOrderUpdate
    return self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate35needsChildWindowStackingOrderUpd'
        'ate',
    )

  @context.GET
  def _getContext(self) -> Optional[QSGRenderContext]:
    """
    Reads Qt's data member 'QSGRenderContext * QQuickWindowPrivate::context'.
    """
    #  reads the data member QSGRenderContext * QQuickWindowPrivate::context
    address = self.uglySide.call('ritual_get_19QQuickWindowPrivate7context')
    from . import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  @renderer.GET
  def _getRenderer(self) -> Optional[QSGRenderer]:
    """
    Reads Qt's data member 'QSGRenderer * QQuickWindowPrivate::renderer'.
    """
    #  reads the data member QSGRenderer * QQuickWindowPrivate::renderer
    address = self.uglySide.call('ritual_get_19QQuickWindowPrivate8renderer')
    from . import QSGRenderer
    return QSGRenderer._cuteAt(address)

  @visualizationMode.GET
  def _getVisualizationMode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QQuickWindowPrivate::visualizationMode' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QQuickWindowPrivate::visualizationMode
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate17visualizationMode',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @windowManager.GET
  def _getWindowManager(self) -> Optional[QSGRenderLoop]:
    """
    Reads Qt's data member 'QSGRenderLoop *
    QQuickWindowPrivate::windowManager'.
    """
    #  reads the data member QSGRenderLoop *
    #      QQuickWindowPrivate::windowManager
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate13windowManager',
    )
    from . import QSGRenderLoop
    return QSGRenderLoop._cuteAt(address)

  @renderControl.GET
  def _getRenderControl(self) -> Optional[QQuickRenderControl]:
    """
    Reads Qt's data member 'QQuickRenderControl *
    QQuickWindowPrivate::renderControl'.
    """
    #  reads the data member QQuickRenderControl *
    #      QQuickWindowPrivate::renderControl
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate13renderControl',
    )
    from . import QQuickRenderControl
    return QQuickRenderControl._cuteAt(address)

  @clearColor.GET
  def _getClearColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickWindowPrivate::clearColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickWindowPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QQuickWindowPrivate::clearColor
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate10clearColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @persistentGraphics.GET
  def _getPersistentGraphics(self) -> int:
    """
    Reads Qt's data member 'uint QQuickWindowPrivate::persistentGraphics'.
    """
    #  reads the data member uint QQuickWindowPrivate::persistentGraphics
    return self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate18persistentGraphics',
    )

  @persistentSceneGraph.GET
  def _getPersistentSceneGraph(self) -> int:
    """
    Reads Qt's data member 'uint QQuickWindowPrivate::persistentSceneGraph'.
    """
    #  reads the data member uint QQuickWindowPrivate::persistentSceneGraph
    return self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate20persistentSceneGraph',
    )

  @inDestructor.GET
  def _getInDestructor(self) -> int:
    """
    Reads Qt's data member 'uint QQuickWindowPrivate::inDestructor'.
    """
    #  reads the data member uint QQuickWindowPrivate::inDestructor
    return self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate12inDestructor',
    )

  @customRenderTarget.GET
  def _getCustomRenderTarget(self) -> QQuickRenderTarget:
    """
    Reads Qt's data member 'QQuickRenderTarget
    QQuickWindowPrivate::customRenderTarget' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickRenderTarget
    #      QQuickWindowPrivate::customRenderTarget
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate18customRenderTarget',
    )
    from . import QQuickRenderTarget
    return QQuickRenderTarget._cuteInside(address, self)

  @customDeviceObjects.GET
  def _getCustomDeviceObjects(self) -> QQuickGraphicsDevice:
    """
    Reads Qt's data member 'QQuickGraphicsDevice
    QQuickWindowPrivate::customDeviceObjects' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickGraphicsDevice
    #      QQuickWindowPrivate::customDeviceObjects
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate19customDeviceObjects',
    )
    from . import QQuickGraphicsDevice
    return QQuickGraphicsDevice._cuteInside(address, self)

  @graphicsConfig.GET
  def _getGraphicsConfig(self) -> QQuickGraphicsConfiguration:
    """
    Reads Qt's data member 'QQuickGraphicsConfiguration
    QQuickWindowPrivate::graphicsConfig' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickGraphicsConfiguration
    #      QQuickWindowPrivate::graphicsConfig
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate14graphicsConfig',
    )
    from . import QQuickGraphicsConfiguration
    return QQuickGraphicsConfiguration._cuteInside(address, self)

  @incubationController.GET
  def _getIncubationController(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQuickWindowIncubationController *
    QQuickWindowPrivate::incubationController'.
    """
    #  reads the data member QQuickWindowIncubationController *
    #      QQuickWindowPrivate::incubationController
    return self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate20incubationController',
    )

  @beforeSynchronizingJobs.GET
  def _getBeforeSynchronizingJobs(self) -> QList[QRunnable]:
    """
    Reads Qt's data member 'QList<QRunnable *>
    QQuickWindowPrivate::beforeSynchronizingJobs' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QRunnable *>
    #      QQuickWindowPrivate::beforeSynchronizingJobs
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate23beforeSynchronizingJobs',
    )
    from ..QtCore import QRunnable
    return QList[QRunnable]._cuteInside(address, self)

  @afterSynchronizingJobs.GET
  def _getAfterSynchronizingJobs(self) -> QList[QRunnable]:
    """
    Reads Qt's data member 'QList<QRunnable *>
    QQuickWindowPrivate::afterSynchronizingJobs' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QRunnable *>
    #      QQuickWindowPrivate::afterSynchronizingJobs
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate22afterSynchronizingJobs',
    )
    from ..QtCore import QRunnable
    return QList[QRunnable]._cuteInside(address, self)

  @beforeRenderingJobs.GET
  def _getBeforeRenderingJobs(self) -> QList[QRunnable]:
    """
    Reads Qt's data member 'QList<QRunnable *>
    QQuickWindowPrivate::beforeRenderingJobs' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QRunnable *>
    #      QQuickWindowPrivate::beforeRenderingJobs
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate19beforeRenderingJobs',
    )
    from ..QtCore import QRunnable
    return QList[QRunnable]._cuteInside(address, self)

  @afterRenderingJobs.GET
  def _getAfterRenderingJobs(self) -> QList[QRunnable]:
    """
    Reads Qt's data member 'QList<QRunnable *>
    QQuickWindowPrivate::afterRenderingJobs' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QRunnable *>
    #      QQuickWindowPrivate::afterRenderingJobs
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate18afterRenderingJobs',
    )
    from ..QtCore import QRunnable
    return QList[QRunnable]._cuteInside(address, self)

  @afterSwapJobs.GET
  def _getAfterSwapJobs(self) -> QList[QRunnable]:
    """
    Reads Qt's data member 'QList<QRunnable *>
    QQuickWindowPrivate::afterSwapJobs' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QRunnable *>
    #      QQuickWindowPrivate::afterSwapJobs
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate13afterSwapJobs',
    )
    from ..QtCore import QRunnable
    return QList[QRunnable]._cuteInside(address, self)

  @rhiStateInfo.GET
  def _getRhiStateInfo(self) -> QQuickWindow.GraphicsStateInfo:
    """
    Reads Qt's data member 'QQuickWindow::GraphicsStateInfo
    QQuickWindowPrivate::rhiStateInfo' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickWindow::GraphicsStateInfo
    #      QQuickWindowPrivate::rhiStateInfo
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate12rhiStateInfo',
    )
    return QQuickWindow.GraphicsStateInfo._cuteInside(address, self)

  @rhi.GET
  def _getRhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QQuickWindowPrivate::rhi'.
    """
    #  reads the data member QRhi * QQuickWindowPrivate::rhi
    address = self.uglySide.call('ritual_get_19QQuickWindowPrivate3rhi')
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @swapchain.GET
  def _getSwapchain(self) -> Optional[QRhiSwapChain]:
    """
    Reads Qt's data member 'QRhiSwapChain * QQuickWindowPrivate::swapchain'.
    """
    #  reads the data member QRhiSwapChain * QQuickWindowPrivate::swapchain
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate9swapchain',
    )
    from ..QtGui import QRhiSwapChain
    return QRhiSwapChain._cuteAt(address)

  @depthStencilForSwapchain.GET
  def _getDepthStencilForSwapchain(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer *
    QQuickWindowPrivate::depthStencilForSwapchain'.
    """
    #  reads the data member QRhiRenderBuffer *
    #      QQuickWindowPrivate::depthStencilForSwapchain
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate24depthStencilForSwapchain',
    )
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @rpDescForSwapchain.GET
  def _getRpDescForSwapchain(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QQuickWindowPrivate::rpDescForSwapchain'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QQuickWindowPrivate::rpDescForSwapchain
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate18rpDescForSwapchain',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @hasActiveSwapchain.GET
  def _getHasActiveSwapchain(self) -> int:
    """
    Reads Qt's data member 'uint QQuickWindowPrivate::hasActiveSwapchain'.
    """
    #  reads the data member uint QQuickWindowPrivate::hasActiveSwapchain
    return self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate18hasActiveSwapchain',
    )

  @hasRenderableSwapchain.GET
  def _getHasRenderableSwapchain(self) -> int:
    """
    Reads Qt's data member 'uint
    QQuickWindowPrivate::hasRenderableSwapchain'.
    """
    #  reads the data member uint QQuickWindowPrivate::hasRenderableSwapchain
    return self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate22hasRenderableSwapchain',
    )

  @swapchainJustBecameRenderable.GET
  def _getSwapchainJustBecameRenderable(self) -> int:
    """
    Reads Qt's data member 'uint
    QQuickWindowPrivate::swapchainJustBecameRenderable'.
    """
    #  reads the data member uint
    #      QQuickWindowPrivate::swapchainJustBecameRenderable
    return self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate29swapchainJustBecameRenderable',
    )

  @updatesEnabled.GET
  def _getUpdatesEnabled(self) -> int:
    """
    Reads Qt's data member 'uint QQuickWindowPrivate::updatesEnabled'.
    """
    #  reads the data member uint QQuickWindowPrivate::updatesEnabled
    return self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate14updatesEnabled',
    )

  @pendingFontUpdate.GET
  def _getPendingFontUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWindowPrivate::pendingFontUpdate'.
    """
    #  reads the data member bool QQuickWindowPrivate::pendingFontUpdate
    return self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate17pendingFontUpdate',
    )

  @windowEventDispatch.GET
  def _getWindowEventDispatch(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWindowPrivate::windowEventDispatch'.
    """
    #  reads the data member bool QQuickWindowPrivate::windowEventDispatch
    return self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate19windowEventDispatch',
    )

  @rmbContextMenuEventEnabled.GET
  def _getRmbContextMenuEventEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickWindowPrivate::rmbContextMenuEventEnabled'.
    """
    #  reads the data member bool
    #      QQuickWindowPrivate::rmbContextMenuEventEnabled
    return self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate26rmbContextMenuEventEnabled',
    )

  @windowPaletteRef.GET
  def _getWindowPaletteRef(self) -> Optional[QQuickPalette]:
    """
    Reads Qt's data member 'QPointer<QQuickPalette>
    QQuickWindowPrivate::windowPaletteRef'.
    """
    #  reads the data member QPointer<QQuickPalette>
    #      QQuickWindowPrivate::windowPaletteRef
    address = self.uglySide.call(
        'ritual_get_19QQuickWindowPrivate16windowPaletteRef',
    )
    from . import QQuickPalette
    return QQuickPalette._cuteAt(address)

  def deliveryAgentPrivate(self) -> Optional[QQuickDeliveryAgentPrivate]:
    """
    Calls Qt's 'QQuickDeliveryAgentPrivate
    *QQuickWindowPrivate::deliveryAgentPrivate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#deliveryAgentPrivate

    Returns
    -------

    Optional[QQuickDeliveryAgentPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickDeliveryAgentPrivate
    #      *QQuickWindowPrivate::deliveryAgentPrivate() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickWindowPrivate20deliveryAgentPrivateEv',
    )
    from . import QQuickDeliveryAgentPrivate
    return QQuickDeliveryAgentPrivate._cuteAt(address)

  def isRenderable(self) -> bool:
    """
    Calls Qt's 'bool QQuickWindowPrivate::isRenderable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#isRenderable
    """
    #  bool QQuickWindowPrivate::isRenderable() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickWindowPrivate12isRenderableEv',
    )

  @overload(int, int, int, QSize, QQuickWindow.CreateTextureOptions)
  @overload(
      int, int, int, QSize, QQuickWindow.CreateTextureOptions,
      TextureFromNativeTextureFlags,
  )
  def createTextureFromNativeTexture(
      self,
      nativeObjectHandle: int,
      nativeLayoutOrState: int,
      nativeFormat: int,
      size: QSize,
      options: QQuickWindow.CreateTextureOptions,
      flags: TextureFromNativeTextureFlags = TextureFromNativeTextureFlags(),
  ) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture
    *QQuickWindowPrivate::createTextureFromNativeTexture(quint64
    nativeObjectHandle, int nativeLayoutOrState, uint nativeFormat, const
    QSize &size, QQuickWindow::CreateTextureOptions options,
    TextureFromNativeTextureFlags flags) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html

    Parameters
    ----------

    nativeObjectHandle : int
      Passed on as it is.

    nativeLayoutOrState : int
      Passed on as it is.

    nativeFormat : int
      Passed on as it is.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    options : QQuickWindow.CreateTextureOptions
      Passed on as its number.

    flags : TextureFromNativeTextureFlags
      Passed on as its number. May be left out, as in Qt: it is then
      TextureFromNativeTextureFlags().

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture
    #      *QQuickWindowPrivate::createTextureFromNativeTexture(quint64
    #      nativeObjectHandle, int nativeLayoutOrState, uint nativeFormat,
    #      const QSize &size, QQuickWindow::CreateTextureOptions options,
    #      TextureFromNativeTextureFlags flags) const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickWindowPrivate30createTextureFromNativeTextureEyi'
        'jRK5QSize6QFlagsIN12QQuickWindow19CreateTextureOptionEES3_INS_28Te'
        'xtureFromNativeTextureFlagEE',
        nativeObjectHandle, nativeLayoutOrState, nativeFormat,
        self._valueOf(size), options.value, flags.value,
    )
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  @overload(int, int, QSize, QQuickWindow.CreateTextureOptions)
  @overload(
      int, int, QSize, QQuickWindow.CreateTextureOptions,
      TextureFromNativeTextureFlags,
  )
  def createTextureFromNativeTexture(
      self,
      nativeObjectHandle: int,
      nativeLayoutOrState: int,
      size: QSize,
      options: QQuickWindow.CreateTextureOptions,
      flags: TextureFromNativeTextureFlags = TextureFromNativeTextureFlags(),
  ) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture
    *QQuickWindowPrivate::createTextureFromNativeTexture(quint64
    nativeObjectHandle, int nativeLayoutOrState, const QSize &size,
    QQuickWindow::CreateTextureOptions options, TextureFromNativeTextureFlags
    flags) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html

    Parameters
    ----------

    nativeObjectHandle : int
      Passed on as it is.

    nativeLayoutOrState : int
      Passed on as it is.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    options : QQuickWindow.CreateTextureOptions
      Passed on as its number.

    flags : TextureFromNativeTextureFlags
      Passed on as its number. May be left out, as in Qt: it is then
      TextureFromNativeTextureFlags().

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture
    #      *QQuickWindowPrivate::createTextureFromNativeTexture(quint64
    #      nativeObjectHandle, int nativeLayoutOrState, const QSize &size,
    #      QQuickWindow::CreateTextureOptions options,
    #      TextureFromNativeTextureFlags flags) const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickWindowPrivate30createTextureFromNativeTextureEyi'
        'RK5QSize6QFlagsIN12QQuickWindow19CreateTextureOptionEES3_INS_28Tex'
        'tureFromNativeTextureFlagEE',
        nativeObjectHandle, nativeLayoutOrState, self._valueOf(size),
        options.value, flags.value,
    )
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @contentItem.SET
  def _setContentItem(self, value: QQuickRootItem) -> None:
    """
    Writes Qt's data member 'QQuickRootItem *
    QQuickWindowPrivate::contentItem'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickRootItem
    if not isinstance(value, (QQuickRootItem, NoneType)):
      raise TypeException('contentItem', value, QQuickRootItem, NoneType)
    #  writes the data member QQuickRootItem *
    #      QQuickWindowPrivate::contentItem
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate11contentItem',
        self._addressOf(value),
    )

  @parentlessItems.SET
  def _setParentlessItems(self, value: QSet[QQuickItem]) -> None:
    """
    Writes Qt's data member 'QSet<QQuickItem *>
    QQuickWindowPrivate::parentlessItems'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QQuickItem](value)
    if not isinstance(value, QSet[QQuickItem]):
      raise TypeException('parentlessItems', value, QSet[QQuickItem])
    #  writes the data member QSet<QQuickItem *>
    #      QQuickWindowPrivate::parentlessItems
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate15parentlessItems',
        self._valueOf(value),
    )

  @deliveryAgent.SET
  def _setDeliveryAgent(self, value: QQuickDeliveryAgent) -> None:
    """
    Writes Qt's data member 'QQuickDeliveryAgent *
    QQuickWindowPrivate::deliveryAgent'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickDeliveryAgent
    if not isinstance(value, (QQuickDeliveryAgent, NoneType)):
      raise TypeException(
          'deliveryAgent', value, QQuickDeliveryAgent, NoneType)
    #  writes the data member QQuickDeliveryAgent *
    #      QQuickWindowPrivate::deliveryAgent
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate13deliveryAgent',
        self._addressOf(value),
    )

  @cursorItem.SET
  def _setCursorItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickWindowPrivate::cursorItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('cursorItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickWindowPrivate::cursorItem
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate10cursorItem',
        self._addressOf(value),
    )

  @cursorHandler.SET
  def _setCursorHandler(self, value: QQuickPointerHandler) -> None:
    """
    Writes Qt's data member 'QQuickPointerHandler *
    QQuickWindowPrivate::cursorHandler'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickPointerHandler
    if not isinstance(value, (QQuickPointerHandler, NoneType)):
      raise TypeException(
          'cursorHandler', value, QQuickPointerHandler, NoneType)
    #  writes the data member QQuickPointerHandler *
    #      QQuickWindowPrivate::cursorHandler
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate13cursorHandler',
        self._addressOf(value),
    )

  @updatePaintNodeData.SET
  def _setUpdatePaintNodeData(
      self,
      value: QQuickItem.UpdatePaintNodeData,
  ) -> None:
    """
    Writes Qt's data member 'QQuickItem::UpdatePaintNodeData
    QQuickWindowPrivate::updatePaintNodeData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickItem.UpdatePaintNodeData):
      raise TypeException(
          'updatePaintNodeData', value, QQuickItem.UpdatePaintNodeData)
    #  writes the data member QQuickItem::UpdatePaintNodeData
    #      QQuickWindowPrivate::updatePaintNodeData
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate19updatePaintNodeData',
        self._valueOf(value),
    )

  @dirtyItemList.SET
  def _setDirtyItemList(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickWindowPrivate::dirtyItemList'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('dirtyItemList', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickWindowPrivate::dirtyItemList
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate13dirtyItemList',
        self._addressOf(value),
    )

  @cleanupNodeList.SET
  def _setCleanupNodeList(self, value: QList[QSGNode]) -> None:
    """
    Writes Qt's data member 'QList<QSGNode *>
    QQuickWindowPrivate::cleanupNodeList'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGNode
    if isinstance(value, (list, tuple)):
      value = QList[QSGNode](value)
    if not isinstance(value, QList[QSGNode]):
      raise TypeException('cleanupNodeList', value, QList[QSGNode])
    #  writes the data member QList<QSGNode *>
    #      QQuickWindowPrivate::cleanupNodeList
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate15cleanupNodeList',
        self._valueOf(value),
    )

  @itemsToPolish.SET
  def _setItemsToPolish(self, value: QList[QQuickItem]) -> None:
    """
    Writes Qt's data member 'QList<QQuickItem *>
    QQuickWindowPrivate::itemsToPolish'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickItem](value)
    if not isinstance(value, QList[QQuickItem]):
      raise TypeException('itemsToPolish', value, QList[QQuickItem])
    #  writes the data member QList<QQuickItem *>
    #      QQuickWindowPrivate::itemsToPolish
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate13itemsToPolish',
        self._valueOf(value),
    )

  @lastReportedItemDevicePixelRatio.SET
  def _setLastReportedItemDevicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickWindowPrivate::lastReportedItemDevicePixelRatio'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException(
          'lastReportedItemDevicePixelRatio', value, int, float)
    #  writes the data member qreal
    #      QQuickWindowPrivate::lastReportedItemDevicePixelRatio
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate32lastReportedItemDevicePixelRatio',
        value,
    )

  @physicalDpiChangedConnection.SET
  def _setPhysicalDpiChangedConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQuickWindowPrivate::physicalDpiChangedConnection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'physicalDpiChangedConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQuickWindowPrivate::physicalDpiChangedConnection
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate28physicalDpiChangedConnection',
        self._valueOf(value),
    )

  @needsChildWindowStackingOrderUpdate.SET
  def _setNeedsChildWindowStackingOrderUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickWindowPrivate::needsChildWindowStackingOrderUpdate'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsChildWindowStackingOrderUpdate', value, bool)
    #  writes the data member bool
    #      QQuickWindowPrivate::needsChildWindowStackingOrderUpdate
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate35needsChildWindowStackingOrderUpd'
        'ate',
        value,
    )

  @context.SET
  def _setContext(self, value: QSGRenderContext) -> None:
    """
    Writes Qt's data member 'QSGRenderContext *
    QQuickWindowPrivate::context'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGRenderContext
    if not isinstance(value, (QSGRenderContext, NoneType)):
      raise TypeException('context', value, QSGRenderContext, NoneType)
    #  writes the data member QSGRenderContext * QQuickWindowPrivate::context
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate7context', self._addressOf(value),
    )

  @renderer.SET
  def _setRenderer(self, value: QSGRenderer) -> None:
    """
    Writes Qt's data member 'QSGRenderer * QQuickWindowPrivate::renderer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGRenderer
    if not isinstance(value, (QSGRenderer, NoneType)):
      raise TypeException('renderer', value, QSGRenderer, NoneType)
    #  writes the data member QSGRenderer * QQuickWindowPrivate::renderer
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate8renderer', self._addressOf(value),
    )

  @visualizationMode.SET
  def _setVisualizationMode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QQuickWindowPrivate::visualizationMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('visualizationMode', value, QByteArray)
    #  writes the data member QByteArray
    #      QQuickWindowPrivate::visualizationMode
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate17visualizationMode',
        self._valueOf(value),
    )

  @windowManager.SET
  def _setWindowManager(self, value: QSGRenderLoop) -> None:
    """
    Writes Qt's data member 'QSGRenderLoop *
    QQuickWindowPrivate::windowManager'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGRenderLoop
    if not isinstance(value, (QSGRenderLoop, NoneType)):
      raise TypeException('windowManager', value, QSGRenderLoop, NoneType)
    #  writes the data member QSGRenderLoop *
    #      QQuickWindowPrivate::windowManager
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate13windowManager',
        self._addressOf(value),
    )

  @renderControl.SET
  def _setRenderControl(self, value: QQuickRenderControl) -> None:
    """
    Writes Qt's data member 'QQuickRenderControl *
    QQuickWindowPrivate::renderControl'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickRenderControl
    if not isinstance(value, (QQuickRenderControl, NoneType)):
      raise TypeException(
          'renderControl', value, QQuickRenderControl, NoneType)
    #  writes the data member QQuickRenderControl *
    #      QQuickWindowPrivate::renderControl
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate13renderControl',
        self._addressOf(value),
    )

  @clearColor.SET
  def _setClearColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickWindowPrivate::clearColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('clearColor', value, QColor)
    #  writes the data member QColor QQuickWindowPrivate::clearColor
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate10clearColor', self._valueOf(value),
    )

  @persistentGraphics.SET
  def _setPersistentGraphics(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickWindowPrivate::persistentGraphics'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('persistentGraphics', value, int)
    #  writes the data member uint QQuickWindowPrivate::persistentGraphics
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate18persistentGraphics', value,
    )

  @persistentSceneGraph.SET
  def _setPersistentSceneGraph(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickWindowPrivate::persistentSceneGraph'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('persistentSceneGraph', value, int)
    #  writes the data member uint QQuickWindowPrivate::persistentSceneGraph
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate20persistentSceneGraph', value,
    )

  @inDestructor.SET
  def _setInDestructor(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickWindowPrivate::inDestructor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inDestructor', value, int)
    #  writes the data member uint QQuickWindowPrivate::inDestructor
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate12inDestructor', value,
    )

  @customRenderTarget.SET
  def _setCustomRenderTarget(self, value: QQuickRenderTarget) -> None:
    """
    Writes Qt's data member 'QQuickRenderTarget
    QQuickWindowPrivate::customRenderTarget'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickRenderTarget
    if not isinstance(value, QQuickRenderTarget):
      raise TypeException('customRenderTarget', value, QQuickRenderTarget)
    #  writes the data member QQuickRenderTarget
    #      QQuickWindowPrivate::customRenderTarget
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate18customRenderTarget',
        self._valueOf(value),
    )

  @customDeviceObjects.SET
  def _setCustomDeviceObjects(self, value: QQuickGraphicsDevice) -> None:
    """
    Writes Qt's data member 'QQuickGraphicsDevice
    QQuickWindowPrivate::customDeviceObjects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickGraphicsDevice
    if not isinstance(value, QQuickGraphicsDevice):
      raise TypeException('customDeviceObjects', value, QQuickGraphicsDevice)
    #  writes the data member QQuickGraphicsDevice
    #      QQuickWindowPrivate::customDeviceObjects
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate19customDeviceObjects',
        self._valueOf(value),
    )

  @graphicsConfig.SET
  def _setGraphicsConfig(self, value: QQuickGraphicsConfiguration) -> None:
    """
    Writes Qt's data member 'QQuickGraphicsConfiguration
    QQuickWindowPrivate::graphicsConfig'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickGraphicsConfiguration
    if not isinstance(value, QQuickGraphicsConfiguration):
      raise TypeException(
          'graphicsConfig', value, QQuickGraphicsConfiguration)
    #  writes the data member QQuickGraphicsConfiguration
    #      QQuickWindowPrivate::graphicsConfig
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate14graphicsConfig',
        self._valueOf(value),
    )

  @beforeSynchronizingJobs.SET
  def _setBeforeSynchronizingJobs(self, value: QList[QRunnable]) -> None:
    """
    Writes Qt's data member 'QList<QRunnable *>
    QQuickWindowPrivate::beforeSynchronizingJobs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRunnable
    if isinstance(value, (list, tuple)):
      value = QList[QRunnable](value)
    if not isinstance(value, QList[QRunnable]):
      raise TypeException('beforeSynchronizingJobs', value, QList[QRunnable])
    #  writes the data member QList<QRunnable *>
    #      QQuickWindowPrivate::beforeSynchronizingJobs
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate23beforeSynchronizingJobs',
        self._valueOf(value),
    )

  @afterSynchronizingJobs.SET
  def _setAfterSynchronizingJobs(self, value: QList[QRunnable]) -> None:
    """
    Writes Qt's data member 'QList<QRunnable *>
    QQuickWindowPrivate::afterSynchronizingJobs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRunnable
    if isinstance(value, (list, tuple)):
      value = QList[QRunnable](value)
    if not isinstance(value, QList[QRunnable]):
      raise TypeException('afterSynchronizingJobs', value, QList[QRunnable])
    #  writes the data member QList<QRunnable *>
    #      QQuickWindowPrivate::afterSynchronizingJobs
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate22afterSynchronizingJobs',
        self._valueOf(value),
    )

  @beforeRenderingJobs.SET
  def _setBeforeRenderingJobs(self, value: QList[QRunnable]) -> None:
    """
    Writes Qt's data member 'QList<QRunnable *>
    QQuickWindowPrivate::beforeRenderingJobs'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRunnable
    if isinstance(value, (list, tuple)):
      value = QList[QRunnable](value)
    if not isinstance(value, QList[QRunnable]):
      raise TypeException('beforeRenderingJobs', value, QList[QRunnable])
    #  writes the data member QList<QRunnable *>
    #      QQuickWindowPrivate::beforeRenderingJobs
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate19beforeRenderingJobs',
        self._valueOf(value),
    )

  @afterRenderingJobs.SET
  def _setAfterRenderingJobs(self, value: QList[QRunnable]) -> None:
    """
    Writes Qt's data member 'QList<QRunnable *>
    QQuickWindowPrivate::afterRenderingJobs'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRunnable
    if isinstance(value, (list, tuple)):
      value = QList[QRunnable](value)
    if not isinstance(value, QList[QRunnable]):
      raise TypeException('afterRenderingJobs', value, QList[QRunnable])
    #  writes the data member QList<QRunnable *>
    #      QQuickWindowPrivate::afterRenderingJobs
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate18afterRenderingJobs',
        self._valueOf(value),
    )

  @afterSwapJobs.SET
  def _setAfterSwapJobs(self, value: QList[QRunnable]) -> None:
    """
    Writes Qt's data member 'QList<QRunnable *>
    QQuickWindowPrivate::afterSwapJobs'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QRunnable
    if isinstance(value, (list, tuple)):
      value = QList[QRunnable](value)
    if not isinstance(value, QList[QRunnable]):
      raise TypeException('afterSwapJobs', value, QList[QRunnable])
    #  writes the data member QList<QRunnable *>
    #      QQuickWindowPrivate::afterSwapJobs
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate13afterSwapJobs',
        self._valueOf(value),
    )

  @rhiStateInfo.SET
  def _setRhiStateInfo(self, value: QQuickWindow.GraphicsStateInfo) -> None:
    """
    Writes Qt's data member 'QQuickWindow::GraphicsStateInfo
    QQuickWindowPrivate::rhiStateInfo'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickWindow.GraphicsStateInfo):
      raise TypeException(
          'rhiStateInfo', value, QQuickWindow.GraphicsStateInfo)
    #  writes the data member QQuickWindow::GraphicsStateInfo
    #      QQuickWindowPrivate::rhiStateInfo
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate12rhiStateInfo',
        self._valueOf(value),
    )

  @rhi.SET
  def _setRhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QQuickWindowPrivate::rhi'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QQuickWindowPrivate::rhi
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate3rhi', self._addressOf(value),
    )

  @swapchain.SET
  def _setSwapchain(self, value: QRhiSwapChain) -> None:
    """
    Writes Qt's data member 'QRhiSwapChain * QQuickWindowPrivate::swapchain'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiSwapChain
    if not isinstance(value, (QRhiSwapChain, NoneType)):
      raise TypeException('swapchain', value, QRhiSwapChain, NoneType)
    #  writes the data member QRhiSwapChain * QQuickWindowPrivate::swapchain
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate9swapchain', self._addressOf(value),
    )

  @depthStencilForSwapchain.SET
  def _setDepthStencilForSwapchain(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QQuickWindowPrivate::depthStencilForSwapchain'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException(
          'depthStencilForSwapchain', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer *
    #      QQuickWindowPrivate::depthStencilForSwapchain
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate24depthStencilForSwapchain',
        self._addressOf(value),
    )

  @rpDescForSwapchain.SET
  def _setRpDescForSwapchain(self, value: QRhiRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QQuickWindowPrivate::rpDescForSwapchain'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'rpDescForSwapchain', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QQuickWindowPrivate::rpDescForSwapchain
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate18rpDescForSwapchain',
        self._addressOf(value),
    )

  @hasActiveSwapchain.SET
  def _setHasActiveSwapchain(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickWindowPrivate::hasActiveSwapchain'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasActiveSwapchain', value, int)
    #  writes the data member uint QQuickWindowPrivate::hasActiveSwapchain
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate18hasActiveSwapchain', value,
    )

  @hasRenderableSwapchain.SET
  def _setHasRenderableSwapchain(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QQuickWindowPrivate::hasRenderableSwapchain'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasRenderableSwapchain', value, int)
    #  writes the data member uint
    #      QQuickWindowPrivate::hasRenderableSwapchain
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate22hasRenderableSwapchain', value,
    )

  @swapchainJustBecameRenderable.SET
  def _setSwapchainJustBecameRenderable(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QQuickWindowPrivate::swapchainJustBecameRenderable'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('swapchainJustBecameRenderable', value, int)
    #  writes the data member uint
    #      QQuickWindowPrivate::swapchainJustBecameRenderable
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate29swapchainJustBecameRenderable',
        value,
    )

  @updatesEnabled.SET
  def _setUpdatesEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickWindowPrivate::updatesEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('updatesEnabled', value, int)
    #  writes the data member uint QQuickWindowPrivate::updatesEnabled
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate14updatesEnabled', value,
    )

  @pendingFontUpdate.SET
  def _setPendingFontUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWindowPrivate::pendingFontUpdate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pendingFontUpdate', value, bool)
    #  writes the data member bool QQuickWindowPrivate::pendingFontUpdate
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate17pendingFontUpdate', value,
    )

  @windowEventDispatch.SET
  def _setWindowEventDispatch(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWindowPrivate::windowEventDispatch'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('windowEventDispatch', value, bool)
    #  writes the data member bool QQuickWindowPrivate::windowEventDispatch
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate19windowEventDispatch', value,
    )

  @rmbContextMenuEventEnabled.SET
  def _setRmbContextMenuEventEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickWindowPrivate::rmbContextMenuEventEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('rmbContextMenuEventEnabled', value, bool)
    #  writes the data member bool
    #      QQuickWindowPrivate::rmbContextMenuEventEnabled
    self.uglySide.call(
        'ritual_set_19QQuickWindowPrivate26rmbContextMenuEventEnabled',
        value,
    )

  @overload(QQuickPalette)
  @overload(NoneType)
  def setPalette(self, p: Optional[QQuickPalette]) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::setPalette(QQuickPalette *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#setPalette

    Parameters
    ----------

    p : Optional[QQuickPalette]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickWindowPrivate::setPalette(QQuickPalette *p)
    ritual = 'ritual_ZN19QQuickWindowPrivate10setPaletteEP13QQuickPalette'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickWindowPrivate10setPaletteEP13QQuickPalette')
    self.uglySide.call(ritual, self._addressOf(p))

  @overload(QWindowPrivate.FocusTarget, Qt.FocusReason)
  def setFocusToTarget(
      self,
      target: QWindowPrivate.FocusTarget,
      reason: Qt.FocusReason,
  ) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::setFocusToTarget(FocusTarget a0,
    Qt::FocusReason a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#setFocusToTarget

    Parameters
    ----------

    target : QWindowPrivate.FocusTarget
      Passed on as its number.

    reason : Qt.FocusReason
      Passed on as its number.
    """
    #  void QQuickWindowPrivate::setFocusToTarget(FocusTarget a0,
    #      Qt::FocusReason a1)
    ritual = (
        'ritual_ZN19QQuickWindowPrivate16setFocusToTargetEN14QWindowPrivate'
        '11FocusTargetEN2Qt11FocusReasonE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickWindowPrivate16setFocusToTargetEN14QWindowP'
          'rivate11FocusTargetEN2Qt11FocusReasonE')
    self.uglySide.call(ritual, target.value, reason.value)

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def setCustomCommandBuffer(self, cb: Optional[QRhiCommandBuffer]) -> None:
    """
    Calls Qt's 'void
    QQuickWindowPrivate::setCustomCommandBuffer(QRhiCommandBuffer *cb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#setCustomCommandBuffer

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickWindowPrivate::setCustomCommandBuffer(QRhiCommandBuffer
    #      *cb)
    self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate22setCustomCommandBufferEP17QRhiComm'
        'andBuffer',
        self._addressOf(cb),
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
    'QQuickWindowPrivate::QQuickWindowPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#QQuickWindowPrivate
    """
    #  QQuickWindowPrivate::QQuickWindowPrivate()
    self._noteCreation(QQuickWindowPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN19QQuickWindowPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickWindow]:
    """
    Calls Qt's 'QQuickWindow *QQuickWindowPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwindowprivate.html#q_func

    Returns
    -------

    Optional[QQuickWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickWindow *QQuickWindowPrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QQuickWindowPrivate6q_funcEv')
    return QQuickWindow._cuteAt(address)

  def updateWindowPalette(self) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::updateWindowPalette()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#updateWindowPalette
    """
    #  void QQuickWindowPrivate::updateWindowPalette()
    self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate19updateWindowPaletteEv',
    )

  @overload(QPalette)
  def updateChildrenPalettes(self, parentPalette: QPalette) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::updateChildrenPalettes(const
    QPalette &parentPalette)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#updateChildrenPalettes

    Parameters
    ----------

    parentPalette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  void QQuickWindowPrivate::updateChildrenPalettes(const QPalette
    #      &parentPalette)
    ritual = (
        'ritual_ZN19QQuickWindowPrivate22updateChildrenPalettesERK8QPalette')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickWindowPrivate22updateChildrenPalettesERK8QP'
          'alette')
    self.uglySide.call(ritual, self._valueOf(parentPalette))

  @overload(QQuickWindow)
  @overload(NoneType)
  @overload(QQuickWindow, QQuickRenderControl)
  @overload(QQuickWindow, NoneType)
  @overload(NoneType, QQuickRenderControl)
  @overload(NoneType, NoneType)
  def init(
      self,
      c: Optional[QQuickWindow],
      control: Optional[QQuickRenderControl] = None,
  ) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::init(QQuickWindow *a0,
    QQuickRenderControl *control)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwindowprivate.html#init

    Parameters
    ----------

    c : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    control : Optional[QQuickRenderControl]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QQuickWindowPrivate::init(QQuickWindow *a0, QQuickRenderControl
    #      *control)
    self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate4initEP12QQuickWindowP19QQuickRender'
        'Control',
        self._addressOf(c), self._addressOf(control),
    )

  @overload(QPointF)
  @overload(QPointF, QQuickItem)
  @overload(QPointF, NoneType)
  def updateCursor(
      self,
      scenePos: QPointF,
      rootItem: Optional[QQuickItem] = None,
  ) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::updateCursor(const QPointF
    &scenePos, QQuickItem *rootItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#updateCursor

    Parameters
    ----------

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    rootItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QQuickWindowPrivate::updateCursor(const QPointF &scenePos,
    #      QQuickItem *rootItem)
    self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate12updateCursorERK7QPointFP10QQuickIt'
        'em',
        self._valueOf(scenePos, 'QPointF'), self._addressOf(rootItem),
    )

  def clearFocusObject(self) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::clearFocusObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#clearFocusObject
    """
    #  void QQuickWindowPrivate::clearFocusObject()
    ritual = 'ritual_ZN19QQuickWindowPrivate16clearFocusObjectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickWindowPrivate16clearFocusObjectEv'
    self.uglySide.call(ritual)

  @overload(QMouseEvent)
  @overload(NoneType)
  def maybeSynthesizeContextMenuEvent(
      self,
      event: Optional[QMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickWindowPrivate::maybeSynthesizeContextMenuEvent(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickWindowPrivate::maybeSynthesizeContextMenuEvent(QMouseEvent
    #      *event)
    ritual = (
        'ritual_ZN19QQuickWindowPrivate31maybeSynthesizeContextMenuEventEP1'
        '1QMouseEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickWindowPrivate31maybeSynthesizeContextMenuEv'
          'entEP11QMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QQuickItem)
  @overload(NoneType)
  @overload(QQuickItem, bool)
  @overload(NoneType, bool)
  def dirtyItem(
      self,
      item: Optional[QQuickItem],
      maySkipUpdate: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::dirtyItem(QQuickItem *item, bool
    maySkipUpdate)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwindowprivate.html#dirtyItem

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    maySkipUpdate : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickWindowPrivate::dirtyItem(QQuickItem *item, bool
    #      maySkipUpdate)
    self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate9dirtyItemEP10QQuickItemb',
        self._addressOf(item), maySkipUpdate,
    )

  @overload(QSGNode)
  @overload(NoneType)
  def cleanup(self, n: Optional[QSGNode]) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::cleanup(QSGNode *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwindowprivate.html#cleanup

    Parameters
    ----------

    n : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickWindowPrivate::cleanup(QSGNode *a0)
    self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate7cleanupEP7QSGNode',
        self._addressOf(n, 'QSGNode'),
    )

  def ensureCustomRenderTarget(self) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::ensureCustomRenderTarget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#ensureCustomRenderTarget
    """
    #  void QQuickWindowPrivate::ensureCustomRenderTarget()
    self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate24ensureCustomRenderTargetEv',
    )

  def polishItems(self) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::polishItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#polishItems
    """
    #  void QQuickWindowPrivate::polishItems()
    self.uglySide.call('ritual_ZN19QQuickWindowPrivate11polishItemsEv')

  def forcePolish(self) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::forcePolish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#forcePolish
    """
    #  void QQuickWindowPrivate::forcePolish()
    self.uglySide.call('ritual_ZN19QQuickWindowPrivate11forcePolishEv')

  @overload(QQuickItem)
  @overload(NoneType)
  def invalidateFontData(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::invalidateFontData(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#invalidateFontData

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickWindowPrivate::invalidateFontData(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate18invalidateFontDataEP10QQuickItem',
        self._addressOf(item),
    )

  def syncSceneGraph(self) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::syncSceneGraph()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#syncSceneGraph
    """
    #  void QQuickWindowPrivate::syncSceneGraph()
    self.uglySide.call('ritual_ZN19QQuickWindowPrivate14syncSceneGraphEv')

  def renderSceneGraph(self) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::renderSceneGraph()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#renderSceneGraph
    """
    #  void QQuickWindowPrivate::renderSceneGraph()
    self.uglySide.call('ritual_ZN19QQuickWindowPrivate16renderSceneGraphEv')

  @overload(QQuickWindow.SceneGraphError, str)
  def emitError(self, error: QQuickWindow.SceneGraphError, msg: str) -> bool:
    """
    Calls Qt's 'bool
    QQuickWindowPrivate::emitError(QQuickWindow::SceneGraphError error, const
    QString &msg)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwindowprivate.html#emitError

    Parameters
    ----------

    error : QQuickWindow.SceneGraphError
      Passed on as its number.

    msg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQuickWindowPrivate::emitError(QQuickWindow::SceneGraphError
    #      error, const QString &msg)
    return self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate9emitErrorEN12QQuickWindow15SceneGra'
        'phErrorERK7QString',
        error.value, msg,
    )

  def updateDirtyNodes(self) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::updateDirtyNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#updateDirtyNodes
    """
    #  void QQuickWindowPrivate::updateDirtyNodes()
    self.uglySide.call('ritual_ZN19QQuickWindowPrivate16updateDirtyNodesEv')

  def cleanupNodes(self) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::cleanupNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#cleanupNodes
    """
    #  void QQuickWindowPrivate::cleanupNodes()
    self.uglySide.call('ritual_ZN19QQuickWindowPrivate12cleanupNodesEv')

  @overload()
  def cleanupNodesOnShutdown(self) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::cleanupNodesOnShutdown()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#cleanupNodesOnShutdown
    """
    #  void QQuickWindowPrivate::cleanupNodesOnShutdown()
    self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate22cleanupNodesOnShutdownEv',
    )

  @staticmethod
  @overload(QQuickItem)
  @overload(NoneType)
  def cleanupNodesOnShutdown(item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::cleanupNodesOnShutdown(QQuickItem
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#cleanupNodesOnShutdown

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickWindowPrivate::cleanupNodesOnShutdown(QQuickItem *a0)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN19QQuickWindowPrivate22cleanupNodesOnShutdownEP10QQuickIt'
        'em',
        CuteMixin._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def cleanupNodesOnShutdown(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuickWindowPrivate.cleanupNodesOnShutdown(...)', which calls Qt's
    'static void QQuickWindowPrivate::cleanupNodesOnShutdown(QQuickItem
    *a0)'.
    """
    return QQuickWindowPrivate.cleanupNodesOnShutdown(*args, **kwargs)

  @overload(QQuickItem)
  @overload(NoneType)
  def updateDirtyNode(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::updateDirtyNode(QQuickItem *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#updateDirtyNode

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickWindowPrivate::updateDirtyNode(QQuickItem *a0)
    self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate15updateDirtyNodeEP10QQuickItem',
        self._addressOf(item),
    )

  def fireFrameSwapped(self) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::fireFrameSwapped()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#fireFrameSwapped
    """
    #  void QQuickWindowPrivate::fireFrameSwapped()
    self.uglySide.call('ritual_ZN19QQuickWindowPrivate16fireFrameSwappedEv')

  def fireAboutToStop(self) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::fireAboutToStop()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#fireAboutToStop
    """
    #  void QQuickWindowPrivate::fireAboutToStop()
    self.uglySide.call('ritual_ZN19QQuickWindowPrivate15fireAboutToStopEv')

  @overload()
  @overload(QQuickItem)
  @overload(NoneType)
  def updateChildWindowStackingOrder(
      self,
      item: Optional[QQuickItem] = None,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickWindowPrivate::updateChildWindowStackingOrder(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QQuickWindowPrivate::updateChildWindowStackingOrder(QQuickItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate30updateChildWindowStackingOrderEP10'
        'QQuickItem',
        self._addressOf(item),
    )

  def multiViewCount(self) -> int:
    """
    Calls Qt's 'int QQuickWindowPrivate::multiViewCount()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#multiViewCount
    """
    #  int QQuickWindowPrivate::multiViewCount()
    return self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate14multiViewCountEv',
    )

  def activeCustomRhiRenderTarget(self) -> Optional[QRhiRenderTarget]:
    """
    Calls Qt's 'QRhiRenderTarget
    *QQuickWindowPrivate::activeCustomRhiRenderTarget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html

    Returns
    -------

    Optional[QRhiRenderTarget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderTarget *QQuickWindowPrivate::activeCustomRhiRenderTarget()
    address = self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate27activeCustomRhiRenderTargetEv',
    )
    from ..QtGui import QRhiRenderTarget
    return QRhiRenderTarget._cuteAt(address)

  @overload(object)
  def runAndClearJobs(self, jobs: object) -> None:
    """
    Calls Qt's 'void QQuickWindowPrivate::runAndClearJobs(QList<QRunnable *>
    *jobs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#runAndClearJobs

    Parameters
    ----------

    jobs : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQuickWindowPrivate::runAndClearJobs(QList<QRunnable *> *jobs)
    jobs = self._memoryOf(jobs, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate15runAndClearJobsEP5QListIP9QRunnabl'
        'eE',
        jobs[0],
    )

  def openglContext(self) -> Optional[QOpenGLContext]:
    """
    Calls Qt's 'QOpenGLContext *QQuickWindowPrivate::openglContext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwindowprivate.html#openglContext

    Returns
    -------

    Optional[QOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContext *QQuickWindowPrivate::openglContext()
    address = self.uglySide.call(
        'ritual_ZN19QQuickWindowPrivate13openglContextEv',
    )
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @staticmethod
  def data(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject> QQuickWindowPrivate::data()': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuickWindowPrivate.data' has no cute function yet. Qt's "
        "'QQmlListProperty<QObject> QQuickWindowPrivate::data()': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def findCursorItemAndHandler(*__, **_) -> Never:
    """
    Qt's 'std::pair<QQuickItem *, QQuickPointerHandler *>
    QQuickWindowPrivate::findCursorItemAndHandler(QQuickItem *item, const
    QPointF &localPos, const QPointF &scenePos) const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuickWindowPrivate.findCursorItemAndHandler' has no cute "
        "function yet. Qt's 'std::pair<QQuickItem *, QQuickPointerHandler "
        "*> QQuickWindowPrivate::findCursorItemAndHandler(QQuickItem *item, "
        "const QPointF &localPos, const QPointF &scenePos) const': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def updateEffectiveOpacity(*__, **_) -> Never:
    """
    Qt's 'bool QQuickWindowPrivate::updateEffectiveOpacity(QQuickItem *a0)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QQuickWindowPrivate.updateEffectiveOpacity' has no cute function "
        "yet. Qt's 'bool "
        "QQuickWindowPrivate::updateEffectiveOpacity(QQuickItem *a0)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def updateEffectiveOpacityRoot(*__, **_) -> Never:
    """
    Qt's 'void QQuickWindowPrivate::updateEffectiveOpacityRoot(QQuickItem
    *a0, qreal a1)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQuickWindowPrivate.updateEffectiveOpacityRoot' has no cute "
        "function yet. Qt's 'void "
        "QQuickWindowPrivate::updateEffectiveOpacityRoot(QQuickItem *a0, "
        "qreal a1)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
