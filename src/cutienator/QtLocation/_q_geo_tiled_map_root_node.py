"""
QGeoTiledMapRootNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeotiledmapscene_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoTiledMapRootNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QHash
from ..QtQuick import QSGClipNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect
  from ..QtQuick import QQuickWindow
  from . import QGeoTiledMapScenePrivate, QGeoTiledMapTileContainerNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGeoTiledMapScenePrivate = WAIT['QGeoTiledMapScenePrivate']
  QGeoTiledMapTileContainerNode = WAIT['QGeoTiledMapTileContainerNode']
  QQuickWindow = WAIT['QQuickWindow']
  QRect = WAIT['QRect']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoTiledMapRootNode(QSGClipNode):
  """
  The cute side of Qt's QGeoTiledMapRootNode: a plain Python object standing
  in front of one C++ QGeoTiledMapRootNode.

  It is built on the cute 'QSGClipNode', as Qt's QGeoTiledMapRootNode is
  built on Qt's QSGClipNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGeoTiledMapRootNode that has a ritual and that
  Python can call so far, 2 names in all: 'setClipRect', 'updateTiles'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QGeoTiledMapRootNode that Python can read are attributes, 7 in all:
  'isTextureLinear', 'clipRect', 'root', 'tiles', 'wrapLeft', 'wrapRight',
  'textures'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoTiledMapRootNode::~QGeoTiledMapRootNode()': the destructor:
    Python never removes a C++ QGeoTiledMapRootNode.

  What to expect
  --------------

  - The C++ QGeoTiledMapRootNode is created at the first use, not by
    'QGeoTiledMapRootNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoTiledMapRootNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoTiledMapRootNode'

  #  A C++ QGeoTiledMapRootNode Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoTiledMapRootNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoTiledMapRootNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  isTextureLinear = Field()
  clipRect = Field()
  root = Field()
  tiles = Field()
  wrapLeft = Field()
  wrapRight = Field()
  textures = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isTextureLinear.GET
  def _getIsTextureLinear(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoTiledMapRootNode::isTextureLinear'.
    """
    #  reads the data member bool QGeoTiledMapRootNode::isTextureLinear
    return self.uglySide.call(
        'ritual_get_20QGeoTiledMapRootNode15isTextureLinear',
    )

  @clipRect.GET
  def _getClipRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QGeoTiledMapRootNode::clipRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGeoTiledMapRootNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QGeoTiledMapRootNode::clipRect
    address = self.uglySide.call(
        'ritual_get_20QGeoTiledMapRootNode8clipRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @root.GET
  def _getRoot(self) -> Optional[QSGTransformNode]:
    """
    Reads Qt's data member 'QSGTransformNode * QGeoTiledMapRootNode::root'.
    """
    #  reads the data member QSGTransformNode * QGeoTiledMapRootNode::root
    address = self.uglySide.call('ritual_get_20QGeoTiledMapRootNode4root')
    from ..QtQuick import QSGTransformNode
    return QSGTransformNode._cuteAt(address)

  @tiles.GET
  def _getTiles(self) -> Optional[QGeoTiledMapTileContainerNode]:
    """
    Reads Qt's data member 'QGeoTiledMapTileContainerNode *
    QGeoTiledMapRootNode::tiles'.
    """
    #  reads the data member QGeoTiledMapTileContainerNode *
    #      QGeoTiledMapRootNode::tiles
    address = self.uglySide.call('ritual_get_20QGeoTiledMapRootNode5tiles')
    from . import QGeoTiledMapTileContainerNode
    return QGeoTiledMapTileContainerNode._cuteAt(address)

  @wrapLeft.GET
  def _getWrapLeft(self) -> Optional[QGeoTiledMapTileContainerNode]:
    """
    Reads Qt's data member 'QGeoTiledMapTileContainerNode *
    QGeoTiledMapRootNode::wrapLeft'.
    """
    #  reads the data member QGeoTiledMapTileContainerNode *
    #      QGeoTiledMapRootNode::wrapLeft
    address = self.uglySide.call(
        'ritual_get_20QGeoTiledMapRootNode8wrapLeft',
    )
    from . import QGeoTiledMapTileContainerNode
    return QGeoTiledMapTileContainerNode._cuteAt(address)

  @wrapRight.GET
  def _getWrapRight(self) -> Optional[QGeoTiledMapTileContainerNode]:
    """
    Reads Qt's data member 'QGeoTiledMapTileContainerNode *
    QGeoTiledMapRootNode::wrapRight'.
    """
    #  reads the data member QGeoTiledMapTileContainerNode *
    #      QGeoTiledMapRootNode::wrapRight
    address = self.uglySide.call(
        'ritual_get_20QGeoTiledMapRootNode9wrapRight',
    )
    from . import QGeoTiledMapTileContainerNode
    return QGeoTiledMapTileContainerNode._cuteAt(address)

  @textures.GET
  def _getTextures(self) -> QHash[QGeoTileSpec, QSGTexture]:
    """
    Reads Qt's data member 'QHash<QGeoTileSpec, QSGTexture *>
    QGeoTiledMapRootNode::textures' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGeoTiledMapRootNode. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QGeoTileSpec, QSGTexture *>
    #      QGeoTiledMapRootNode::textures
    address = self.uglySide.call(
        'ritual_get_20QGeoTiledMapRootNode8textures',
    )
    from ..QtQuick import QSGTexture
    return QHash[QGeoTileSpec, QSGTexture]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isTextureLinear.SET
  def _setIsTextureLinear(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoTiledMapRootNode::isTextureLinear'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isTextureLinear', value, bool)
    #  writes the data member bool QGeoTiledMapRootNode::isTextureLinear
    self.uglySide.call(
        'ritual_set_20QGeoTiledMapRootNode15isTextureLinear', value,
    )

  @clipRect.SET
  def _setClipRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QGeoTiledMapRootNode::clipRect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('clipRect', value, QRect)
    #  writes the data member QRect QGeoTiledMapRootNode::clipRect
    self.uglySide.call(
        'ritual_set_20QGeoTiledMapRootNode8clipRect', self._valueOf(value),
    )

  @root.SET
  def _setRoot(self, value: QSGTransformNode) -> None:
    """
    Writes Qt's data member 'QSGTransformNode * QGeoTiledMapRootNode::root'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QSGTransformNode
    if not isinstance(value, (QSGTransformNode, NoneType)):
      raise TypeException('root', value, QSGTransformNode, NoneType)
    #  writes the data member QSGTransformNode * QGeoTiledMapRootNode::root
    self.uglySide.call(
        'ritual_set_20QGeoTiledMapRootNode4root',
        self._addressOf(value, 'QSGTransformNode'),
    )

  @tiles.SET
  def _setTiles(self, value: QGeoTiledMapTileContainerNode) -> None:
    """
    Writes Qt's data member 'QGeoTiledMapTileContainerNode *
    QGeoTiledMapRootNode::tiles'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoTiledMapTileContainerNode
    if not isinstance(value, (QGeoTiledMapTileContainerNode, NoneType)):
      raise TypeException(
          'tiles', value, QGeoTiledMapTileContainerNode, NoneType)
    #  writes the data member QGeoTiledMapTileContainerNode *
    #      QGeoTiledMapRootNode::tiles
    self.uglySide.call(
        'ritual_set_20QGeoTiledMapRootNode5tiles', self._addressOf(value),
    )

  @wrapLeft.SET
  def _setWrapLeft(self, value: QGeoTiledMapTileContainerNode) -> None:
    """
    Writes Qt's data member 'QGeoTiledMapTileContainerNode *
    QGeoTiledMapRootNode::wrapLeft'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoTiledMapTileContainerNode
    if not isinstance(value, (QGeoTiledMapTileContainerNode, NoneType)):
      raise TypeException(
          'wrapLeft', value, QGeoTiledMapTileContainerNode, NoneType)
    #  writes the data member QGeoTiledMapTileContainerNode *
    #      QGeoTiledMapRootNode::wrapLeft
    self.uglySide.call(
        'ritual_set_20QGeoTiledMapRootNode8wrapLeft', self._addressOf(value),
    )

  @wrapRight.SET
  def _setWrapRight(self, value: QGeoTiledMapTileContainerNode) -> None:
    """
    Writes Qt's data member 'QGeoTiledMapTileContainerNode *
    QGeoTiledMapRootNode::wrapRight'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoTiledMapTileContainerNode
    if not isinstance(value, (QGeoTiledMapTileContainerNode, NoneType)):
      raise TypeException(
          'wrapRight', value, QGeoTiledMapTileContainerNode, NoneType)
    #  writes the data member QGeoTiledMapTileContainerNode *
    #      QGeoTiledMapRootNode::wrapRight
    self.uglySide.call(
        'ritual_set_20QGeoTiledMapRootNode9wrapRight',
        self._addressOf(value),
    )

  @textures.SET
  def _setTextures(self, value: QHash[QGeoTileSpec, QSGTexture]) -> None:
    """
    Writes Qt's data member 'QHash<QGeoTileSpec, QSGTexture *>
    QGeoTiledMapRootNode::textures'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick import QSGTexture
    if isinstance(value, (list, tuple)):
      value = QHash[QGeoTileSpec, QSGTexture](value)
    if not isinstance(value, QHash[QGeoTileSpec, QSGTexture]):
      raise TypeException('textures', value, QHash[QGeoTileSpec, QSGTexture])
    #  writes the data member QHash<QGeoTileSpec, QSGTexture *>
    #      QGeoTiledMapRootNode::textures
    self.uglySide.call(
        'ritual_set_20QGeoTiledMapRootNode8textures', self._valueOf(value),
    )

  @overload(QRect)
  def setClipRect(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QGeoTiledMapRootNode::setClipRect(const QRect &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmaprootnode.html#setClipRect

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QGeoTiledMapRootNode::setClipRect(const QRect &rect)
    self.uglySide.call(
        'ritual_ZN20QGeoTiledMapRootNode11setClipRectERK5QRect',
        self._valueOf(rect),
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
    'QGeoTiledMapRootNode::QGeoTiledMapRootNode()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmaprootnode.html#QGeoTiledMapRootNode
    """
    #  QGeoTiledMapRootNode::QGeoTiledMapRootNode()
    self._noteCreation(QGeoTiledMapRootNode, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN20QGeoTiledMapRootNodeC1Ev',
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

  @overload(
      QGeoTiledMapTileContainerNode, QGeoTiledMapScenePrivate, float,
      QQuickWindow,
  )
  @overload(
      QGeoTiledMapTileContainerNode, QGeoTiledMapScenePrivate, float,
      NoneType,
  )
  @overload(QGeoTiledMapTileContainerNode, NoneType, float, QQuickWindow)
  @overload(QGeoTiledMapTileContainerNode, NoneType, float, NoneType)
  @overload(NoneType, QGeoTiledMapScenePrivate, float, QQuickWindow)
  @overload(NoneType, QGeoTiledMapScenePrivate, float, NoneType)
  @overload(NoneType, NoneType, float, QQuickWindow)
  @overload(NoneType, NoneType, float, NoneType)
  def updateTiles(
      self,
      root: Optional[QGeoTiledMapTileContainerNode],
      d: Optional[QGeoTiledMapScenePrivate],
      camAdjust: float,
      window: Optional[QQuickWindow],
  ) -> None:
    """
    Calls Qt's 'void
    QGeoTiledMapRootNode::updateTiles(QGeoTiledMapTileContainerNode *root,
    QGeoTiledMapScenePrivate *d, double camAdjust, QQuickWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmaprootnode.html#updateTiles

    Parameters
    ----------

    root : Optional[QGeoTiledMapTileContainerNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    d : Optional[QGeoTiledMapScenePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    camAdjust : float
      Passed on as it is.

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGeoTiledMapRootNode::updateTiles(QGeoTiledMapTileContainerNode
    #      *root, QGeoTiledMapScenePrivate *d, double camAdjust, QQuickWindow
    #      *window)
    self.uglySide.call(
        'ritual_ZN20QGeoTiledMapRootNode11updateTilesEP29QGeoTiledMapTileCo'
        'ntainerNodeP24QGeoTiledMapScenePrivatedP12QQuickWindow',
        self._addressOf(root), self._addressOf(d), camAdjust,
        self._addressOf(window),
    )
