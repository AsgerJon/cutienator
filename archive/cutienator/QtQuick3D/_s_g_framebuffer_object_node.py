"""
SGFramebufferObjectNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenerenderer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means SGFramebufferObjectNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtQuick import QSGSimpleTextureNode, QSGTextureProvider

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtQuick import QSGTexture

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SGFramebufferObjectNode(QSGTextureProvider, QSGSimpleTextureNode):
  """
  The cute side of Qt's SGFramebufferObjectNode: a plain Python object
  standing in front of one C++ SGFramebufferObjectNode.

  It is built on the cute 'QSGTextureProvider', as Qt's
  SGFramebufferObjectNode is built on Qt's QSGTextureProvider, and has
  everything that class has. It is built on the cute 'QSGSimpleTextureNode'
  as well, as Qt's SGFramebufferObjectNode is built on Qt's
  QSGSimpleTextureNode too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's SGFramebufferObjectNode that has a ritual and that
  Python can call so far, 2 names in all: 'scheduleRender', 'texture'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's SGFramebufferObjectNode that
  Python can read are attributes, 6 in all: 'window', 'renderer', 'quickFbo',
  'renderPending', 'invalidatePending', 'devicePixelRatio'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SGFramebufferObjectNode::~SGFramebufferObjectNode()': the
    destructor: Python never removes a C++ SGFramebufferObjectNode.

  What has no ritual
  ------------------

  10 of the 13 functions Qt declares: 6 leans on 'SGFramebufferObjectNode; 2
  not a gap; 1 leans on 'vtable for SGFramebufferObjectNode', which Qt's
  source does not mark for use from outside Qt and has no code for that could
  be taken; 1 leans on 'QQuick3DSceneRenderer.

  What to expect
  --------------

  - The C++ SGFramebufferObjectNode is created at the first use, not by
    'SGFramebufferObjectNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ SGFramebufferObjectNode.
  - Qt tells when it has removed the C++ SGFramebufferObjectNode. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's SGFramebufferObjectNode that has no cute function yet,
    '__init__', 'handleScreenChange', 'render', holds a function that raises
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
  __qt_class__ = 'SGFramebufferObjectNode'

  #  Qt's SGFramebufferObjectNode is built on more than one class. The part
  #  of a C++ SGFramebufferObjectNode that belongs to a class after the first
  #  begins somewhere inside the object, and the ritual named for that class
  #  gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QSGSimpleTextureNode':
          'ritual_cast_SGFramebufferObjectNode_QSGSimpleTextureNode',
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SGFramebufferObjectNode, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  window = Field()
  renderer = Field()
  quickFbo = Field()
  renderPending = Field()
  invalidatePending = Field()
  devicePixelRatio = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @window.GET
  def _getWindow(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow * SGFramebufferObjectNode::window'.
    """
    #  reads the data member QQuickWindow * SGFramebufferObjectNode::window
    address = self.uglySide.call(
        'ritual_get_23SGFramebufferObjectNode6window',
    )
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @renderer.GET
  def _getRenderer(self) -> Optional[QQuick3DSceneRenderer]:
    """
    Reads Qt's data member 'QQuick3DSceneRenderer *
    SGFramebufferObjectNode::renderer'.
    """
    #  reads the data member QQuick3DSceneRenderer *
    #      SGFramebufferObjectNode::renderer
    address = self.uglySide.call(
        'ritual_get_23SGFramebufferObjectNode8renderer',
    )
    from . import QQuick3DSceneRenderer
    return QQuick3DSceneRenderer._cuteAt(address)

  @quickFbo.GET
  def _getQuickFbo(self) -> Optional[QQuick3DViewport]:
    """
    Reads Qt's data member 'QQuick3DViewport *
    SGFramebufferObjectNode::quickFbo'.
    """
    #  reads the data member QQuick3DViewport *
    #      SGFramebufferObjectNode::quickFbo
    address = self.uglySide.call(
        'ritual_get_23SGFramebufferObjectNode8quickFbo',
    )
    from . import QQuick3DViewport
    return QQuick3DViewport._cuteAt(address)

  @renderPending.GET
  def _getRenderPending(self) -> bool:
    """
    Reads Qt's data member 'bool SGFramebufferObjectNode::renderPending'.
    """
    #  reads the data member bool SGFramebufferObjectNode::renderPending
    return self.uglySide.call(
        'ritual_get_23SGFramebufferObjectNode13renderPending',
    )

  @invalidatePending.GET
  def _getInvalidatePending(self) -> bool:
    """
    Reads Qt's data member 'bool SGFramebufferObjectNode::invalidatePending'.
    """
    #  reads the data member bool SGFramebufferObjectNode::invalidatePending
    return self.uglySide.call(
        'ritual_get_23SGFramebufferObjectNode17invalidatePending',
    )

  @devicePixelRatio.GET
  def _getDevicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'qreal SGFramebufferObjectNode::devicePixelRatio'.
    """
    #  reads the data member qreal SGFramebufferObjectNode::devicePixelRatio
    return self.uglySide.call(
        'ritual_get_23SGFramebufferObjectNode16devicePixelRatio',
    )

  def texture(self) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *SGFramebufferObjectNode::texture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/sgframebufferobjectnode.html#texture

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *SGFramebufferObjectNode::texture() const
    address = self.uglySide.call(
        'ritual_ZNK23SGFramebufferObjectNode7textureEv',
    )
    from ..QtQuick import QSGTexture
    return QSGTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @window.SET
  def _setWindow(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow * SGFramebufferObjectNode::window'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('window', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow * SGFramebufferObjectNode::window
    self.uglySide.call(
        'ritual_set_23SGFramebufferObjectNode6window',
        self._addressOf(value),
    )

  @renderer.SET
  def _setRenderer(self, value: QQuick3DSceneRenderer) -> None:
    """
    Writes Qt's data member 'QQuick3DSceneRenderer *
    SGFramebufferObjectNode::renderer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DSceneRenderer
    if not isinstance(value, (QQuick3DSceneRenderer, NoneType)):
      raise TypeException('renderer', value, QQuick3DSceneRenderer, NoneType)
    #  writes the data member QQuick3DSceneRenderer *
    #      SGFramebufferObjectNode::renderer
    self.uglySide.call(
        'ritual_set_23SGFramebufferObjectNode8renderer',
        self._addressOf(value),
    )

  @quickFbo.SET
  def _setQuickFbo(self, value: QQuick3DViewport) -> None:
    """
    Writes Qt's data member 'QQuick3DViewport *
    SGFramebufferObjectNode::quickFbo'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DViewport
    if not isinstance(value, (QQuick3DViewport, NoneType)):
      raise TypeException('quickFbo', value, QQuick3DViewport, NoneType)
    #  writes the data member QQuick3DViewport *
    #      SGFramebufferObjectNode::quickFbo
    self.uglySide.call(
        'ritual_set_23SGFramebufferObjectNode8quickFbo',
        self._addressOf(value),
    )

  @renderPending.SET
  def _setRenderPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SGFramebufferObjectNode::renderPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('renderPending', value, bool)
    #  writes the data member bool SGFramebufferObjectNode::renderPending
    self.uglySide.call(
        'ritual_set_23SGFramebufferObjectNode13renderPending', value,
    )

  @invalidatePending.SET
  def _setInvalidatePending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    SGFramebufferObjectNode::invalidatePending'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('invalidatePending', value, bool)
    #  writes the data member bool SGFramebufferObjectNode::invalidatePending
    self.uglySide.call(
        'ritual_set_23SGFramebufferObjectNode17invalidatePending', value,
    )

  @devicePixelRatio.SET
  def _setDevicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    SGFramebufferObjectNode::devicePixelRatio'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('devicePixelRatio', value, int, float)
    #  writes the data member qreal SGFramebufferObjectNode::devicePixelRatio
    self.uglySide.call(
        'ritual_set_23SGFramebufferObjectNode16devicePixelRatio', value,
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
    Qt's 'SGFramebufferObjectNode::SGFramebufferObjectNode()': leans on
    'vtable for SGFramebufferObjectNode', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'SGFramebufferObjectNode.__init__' has no cute function yet. Qt's "
        "'SGFramebufferObjectNode::SGFramebufferObjectNode()': leans on "
        "'vtable for SGFramebufferObjectNode', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  def scheduleRender(self) -> None:
    """
    Calls Qt's 'void SGFramebufferObjectNode::scheduleRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/sgframebufferobjectnode.html#scheduleRender
    """
    #  void SGFramebufferObjectNode::scheduleRender()
    self.uglySide.call(
        'ritual_ZN23SGFramebufferObjectNode14scheduleRenderEv',
    )

  @staticmethod
  def handleScreenChange(*__, **_) -> Never:
    """
    Qt's 'void SGFramebufferObjectNode::handleScreenChange()': leans on
    'SGFramebufferObjectNode::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'SGFramebufferObjectNode.handleScreenChange' has no cute function "
        "yet. Qt's 'void SGFramebufferObjectNode::handleScreenChange()': "
        "leans on 'SGFramebufferObjectNode::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def render(*__, **_) -> Never:
    """
    Qt's 'void SGFramebufferObjectNode::render()': leans on
    'SGFramebufferObjectNode::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'SGFramebufferObjectNode.render' has no cute function yet. Qt's "
        "'void SGFramebufferObjectNode::render()': leans on "
        "'SGFramebufferObjectNode::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
