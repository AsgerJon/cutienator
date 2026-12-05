"""
QSGSoftwareRenderableNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgsoftwarerenderablenode_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGSoftwareRenderableNode to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect
  from ..QtGui import QPainter, QRegion, QTransform
  from . import QSGNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QRegion = WAIT['QRegion']
  QSGNode = WAIT['QSGNode']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGSoftwareRenderableNode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGSoftwareRenderableNode: a plain Python object
  standing in front of one C++ QSGSoftwareRenderableNode.

  C++ hands a QSGSoftwareRenderableNode around as a copy, so every C++
  QSGSoftwareRenderableNode behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGSoftwareRenderableNode that has a ritual and that
  Python can call so far, 21 names in all: 'update', 'renderNode',
  'boundingRectMin', 'boundingRectMax', 'type', 'isOpaque', 'isDirty',
  'isDirtyRegionEmpty', 'handle', 'setTransform', 'setClipRegion',
  'setOpacity', 'transform', 'clipRegion', 'opacity', 'markGeometryDirty',
  'markMaterialDirty', 'addDirtyRegion', 'subtractDirtyRegion',
  'previousDirtyRegion', 'dirtyRegion'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSGSoftwareRenderableNode
  that Python can read are attributes, 12 in all: 'm_nodeType', 'm_handle',
  'm_isOpaque', 'm_isDirty', 'm_dirtyRegion', 'm_previousDirtyRegion',
  'm_transform', 'm_clipRegion', 'm_hasClipRegion', 'm_opacity',
  'm_boundingRectMin', 'm_boundingRectMax'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGSoftwareRenderableNode::~QSGSoftwareRenderableNode()': the
    destructor: Python removes its C++ QSGSoftwareRenderableNode by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSGSoftwareRenderableNode is created at the first use, not by
    'QSGSoftwareRenderableNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGSoftwareRenderableNode back gives a copy the
    ritual made for Python, in a new cute QSGSoftwareRenderableNode.
  """

  #  The enums Qt writes inside QSGSoftwareRenderableNode, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class NodeType(CuteNum):
    """
    The enum 'QSGSoftwareRenderableNode::NodeType' of Qt, with the 12 names
    Qt gives in it.
    """

    Invalid = Kee[int](-1)
    SimpleRect = Kee[int](0)
    SimpleTexture = Kee[int](1)
    Image = Kee[int](2)
    Painter = Kee[int](3)
    Rectangle = Kee[int](4)
    Glyph = Kee[int](5)
    NinePatch = Kee[int](6)
    SimpleRectangle = Kee[int](7)
    SimpleImage = Kee[int](8)
    SpriteNode = Kee[int](9)
    RenderNode = Kee[int](10)

  #  The classes Qt writes inside QSGSoftwareRenderableNode, each a class in
  #  here as in C++.

  class RenderableNodeHandle(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGSoftwareRenderableNode::RenderableNodeHandle: a
    plain Python object standing in front of one C++
    QSGSoftwareRenderableNode::RenderableNodeHandle.

    C++ hands a QSGSoftwareRenderableNode::RenderableNodeHandle around as a
    copy, so every C++ QSGSoftwareRenderableNode::RenderableNodeHandle behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGSoftwareRenderableNode::RenderableNodeHandle yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QSGSoftwareRenderableNode::RenderableNodeHandle that Python can
    read are attributes, 12 in all: 'node', 'simpleRectNode',
    'simpleTextureNode', 'imageNode', 'painterNode', 'rectangleNode',
    'glpyhNode', 'ninePatchNode', 'simpleRectangleNode', 'simpleImageNode',
    'spriteNode', 'renderNode'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGSoftwareRenderableNode::RenderableNodeHandle::
      ~RenderableNodeHandle()': the destructor: Python removes its C++
      QSGSoftwareRenderableNode::RenderableNodeHandle by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QSGSoftwareRenderableNode::RenderableNodeHandle is created at
      the first use, not by
      'QSGSoftwareRenderableNode::RenderableNodeHandle(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGSoftwareRenderableNode::RenderableNodeHandle
      back gives a copy the ritual made for Python, in a new cute
      QSGSoftwareRenderableNode::RenderableNodeHandle.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGSoftwareRenderableNode::RenderableNodeHandle'

    #  Qt's '~QSGSoftwareRenderableNode::RenderableNodeHandle()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QSGSoftwareRenderableNode::RenderableNodeHandle behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QSGSoftwareRenderableNode20RenderableNodeHandleD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSGSoftwareRenderableNode::RenderableNodeHandle, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    node = Field()
    simpleRectNode = Field()
    simpleTextureNode = Field()
    imageNode = Field()
    painterNode = Field()
    rectangleNode = Field()
    glpyhNode = Field()
    ninePatchNode = Field()
    simpleRectangleNode = Field()
    simpleImageNode = Field()
    spriteNode = Field()
    renderNode = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @node.GET
    def _getNode(self) -> Optional[QSGNode]:
      """
      Reads Qt's data member 'QSGNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::node'.
      """
      #  reads the data member QSGNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::node
      address = self.uglySide.call(
          'ritual_get_25QSGSoftwareRenderableNode20RenderableNodeHandle4nod'
          'e',
      )
      from . import QSGNode
      return QSGNode._cuteAt(address)

    @simpleRectNode.GET
    def _getSimpleRectNode(self) -> Optional[QSGSimpleRectNode]:
      """
      Reads Qt's data member 'QSGSimpleRectNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::simpleRectNode'.
      """
      #  reads the data member QSGSimpleRectNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::simpleRectNode
      address = self.uglySide.call(
          'ritual_get_25QSGSoftwareRenderableNode20RenderableNodeHandle14si'
          'mpleRectNode',
      )
      from . import QSGSimpleRectNode
      return QSGSimpleRectNode._cuteAt(address)

    @simpleTextureNode.GET
    def _getSimpleTextureNode(self) -> Optional[QSGSimpleTextureNode]:
      """
      Reads Qt's data member 'QSGSimpleTextureNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::simpleTextureNode'.
      """
      #  reads the data member QSGSimpleTextureNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::
      #      simpleTextureNode
      address = self.uglySide.call(
          'ritual_get_25QSGSoftwareRenderableNode20RenderableNodeHandle17si'
          'mpleTextureNode',
      )
      from . import QSGSimpleTextureNode
      return QSGSimpleTextureNode._cuteAt(address)

    @imageNode.GET
    def _getImageNode(self) -> Optional[QSGSoftwareInternalImageNode]:
      """
      Reads Qt's data member 'QSGSoftwareInternalImageNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::imageNode'.
      """
      #  reads the data member QSGSoftwareInternalImageNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::imageNode
      address = self.uglySide.call(
          'ritual_get_25QSGSoftwareRenderableNode20RenderableNodeHandle9ima'
          'geNode',
      )
      from . import QSGSoftwareInternalImageNode
      return QSGSoftwareInternalImageNode._cuteAt(address)

    @painterNode.GET
    def _getPainterNode(self) -> Optional[QSGSoftwarePainterNode]:
      """
      Reads Qt's data member 'QSGSoftwarePainterNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::painterNode'.
      """
      #  reads the data member QSGSoftwarePainterNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::painterNode
      address = self.uglySide.call(
          'ritual_get_25QSGSoftwareRenderableNode20RenderableNodeHandle11pa'
          'interNode',
      )
      from . import QSGSoftwarePainterNode
      return QSGSoftwarePainterNode._cuteAt(address)

    @rectangleNode.GET
    def _getRectangleNode(
        self,
    ) -> Optional[QSGSoftwareInternalRectangleNode]:
      """
      Reads Qt's data member 'QSGSoftwareInternalRectangleNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::rectangleNode'.
      """
      #  reads the data member QSGSoftwareInternalRectangleNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::rectangleNode
      address = self.uglySide.call(
          'ritual_get_25QSGSoftwareRenderableNode20RenderableNodeHandle13re'
          'ctangleNode',
      )
      from . import QSGSoftwareInternalRectangleNode
      return QSGSoftwareInternalRectangleNode._cuteAt(address)

    @glpyhNode.GET
    def _getGlpyhNode(self) -> Optional[QSGSoftwareGlyphNode]:
      """
      Reads Qt's data member 'QSGSoftwareGlyphNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::glpyhNode'.
      """
      #  reads the data member QSGSoftwareGlyphNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::glpyhNode
      address = self.uglySide.call(
          'ritual_get_25QSGSoftwareRenderableNode20RenderableNodeHandle9glp'
          'yhNode',
      )
      from . import QSGSoftwareGlyphNode
      return QSGSoftwareGlyphNode._cuteAt(address)

    @ninePatchNode.GET
    def _getNinePatchNode(self) -> Optional[QSGSoftwareNinePatchNode]:
      """
      Reads Qt's data member 'QSGSoftwareNinePatchNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::ninePatchNode'.
      """
      #  reads the data member QSGSoftwareNinePatchNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::ninePatchNode
      address = self.uglySide.call(
          'ritual_get_25QSGSoftwareRenderableNode20RenderableNodeHandle13ni'
          'nePatchNode',
      )
      from . import QSGSoftwareNinePatchNode
      return QSGSoftwareNinePatchNode._cuteAt(address)

    @simpleRectangleNode.GET
    def _getSimpleRectangleNode(self) -> Optional[QSGRectangleNode]:
      """
      Reads Qt's data member 'QSGRectangleNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::simpleRectangleNode'.
      """
      #  reads the data member QSGRectangleNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::
      #      simpleRectangleNode
      address = self.uglySide.call(
          'ritual_get_25QSGSoftwareRenderableNode20RenderableNodeHandle19si'
          'mpleRectangleNode',
      )
      from . import QSGRectangleNode
      return QSGRectangleNode._cuteAt(address)

    @simpleImageNode.GET
    def _getSimpleImageNode(self) -> Optional[QSGImageNode]:
      """
      Reads Qt's data member 'QSGImageNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::simpleImageNode'.
      """
      #  reads the data member QSGImageNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::simpleImageNode
      address = self.uglySide.call(
          'ritual_get_25QSGSoftwareRenderableNode20RenderableNodeHandle15si'
          'mpleImageNode',
      )
      from . import QSGImageNode
      return QSGImageNode._cuteAt(address)

    @spriteNode.GET
    def _getSpriteNode(self) -> Optional[QSGSoftwareSpriteNode]:
      """
      Reads Qt's data member 'QSGSoftwareSpriteNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::spriteNode'.
      """
      #  reads the data member QSGSoftwareSpriteNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::spriteNode
      address = self.uglySide.call(
          'ritual_get_25QSGSoftwareRenderableNode20RenderableNodeHandle10sp'
          'riteNode',
      )
      from . import QSGSoftwareSpriteNode
      return QSGSoftwareSpriteNode._cuteAt(address)

    @renderNode.GET
    def _getRenderNode(self) -> Optional[QSGRenderNode]:
      """
      Reads Qt's data member 'QSGRenderNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::renderNode'.
      """
      #  reads the data member QSGRenderNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::renderNode
      address = self.uglySide.call(
          'ritual_get_25QSGSoftwareRenderableNode20RenderableNodeHandle10re'
          'nderNode',
      )
      from . import QSGRenderNode
      return QSGRenderNode._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @node.SET
    def _setNode(self, value: QSGNode) -> None:
      """
      Writes Qt's data member 'QSGNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::node'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QSGNode
      if not isinstance(value, (QSGNode, NoneType)):
        raise TypeException('node', value, QSGNode, NoneType)
      #  writes the data member QSGNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::node
      self.uglySide.call(
          'ritual_set_25QSGSoftwareRenderableNode20RenderableNodeHandle4nod'
          'e',
          self._addressOf(value, 'QSGNode'),
      )

    @simpleRectNode.SET
    def _setSimpleRectNode(self, value: QSGSimpleRectNode) -> None:
      """
      Writes Qt's data member 'QSGSimpleRectNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::simpleRectNode'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSGSimpleRectNode
      if not isinstance(value, (QSGSimpleRectNode, NoneType)):
        raise TypeException(
            'simpleRectNode', value, QSGSimpleRectNode, NoneType)
      #  writes the data member QSGSimpleRectNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::simpleRectNode
      self.uglySide.call(
          'ritual_set_25QSGSoftwareRenderableNode20RenderableNodeHandle14si'
          'mpleRectNode',
          self._addressOf(value),
      )

    @simpleTextureNode.SET
    def _setSimpleTextureNode(self, value: QSGSimpleTextureNode) -> None:
      """
      Writes Qt's data member 'QSGSimpleTextureNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::simpleTextureNode'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSGSimpleTextureNode
      if not isinstance(value, (QSGSimpleTextureNode, NoneType)):
        raise TypeException(
            'simpleTextureNode', value, QSGSimpleTextureNode, NoneType)
      #  writes the data member QSGSimpleTextureNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::
      #      simpleTextureNode
      self.uglySide.call(
          'ritual_set_25QSGSoftwareRenderableNode20RenderableNodeHandle17si'
          'mpleTextureNode',
          self._addressOf(value, 'QSGSimpleTextureNode'),
      )

    @imageNode.SET
    def _setImageNode(self, value: QSGSoftwareInternalImageNode) -> None:
      """
      Writes Qt's data member 'QSGSoftwareInternalImageNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::imageNode'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from . import QSGSoftwareInternalImageNode
      if not isinstance(value, (QSGSoftwareInternalImageNode, NoneType)):
        raise TypeException(
            'imageNode', value, QSGSoftwareInternalImageNode, NoneType)
      #  writes the data member QSGSoftwareInternalImageNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::imageNode
      self.uglySide.call(
          'ritual_set_25QSGSoftwareRenderableNode20RenderableNodeHandle9ima'
          'geNode',
          self._addressOf(value),
      )

    @painterNode.SET
    def _setPainterNode(self, value: QSGSoftwarePainterNode) -> None:
      """
      Writes Qt's data member 'QSGSoftwarePainterNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::painterNode'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from . import QSGSoftwarePainterNode
      if not isinstance(value, (QSGSoftwarePainterNode, NoneType)):
        raise TypeException(
            'painterNode', value, QSGSoftwarePainterNode, NoneType)
      #  writes the data member QSGSoftwarePainterNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::painterNode
      self.uglySide.call(
          'ritual_set_25QSGSoftwareRenderableNode20RenderableNodeHandle11pa'
          'interNode',
          self._addressOf(value),
      )

    @rectangleNode.SET
    def _setRectangleNode(
        self,
        value: QSGSoftwareInternalRectangleNode,
    ) -> None:
      """
      Writes Qt's data member 'QSGSoftwareInternalRectangleNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::rectangleNode'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSGSoftwareInternalRectangleNode
      if not isinstance(value, (QSGSoftwareInternalRectangleNode, NoneType)):
        raise TypeException(
            'rectangleNode', value, QSGSoftwareInternalRectangleNode, NoneType)
      #  writes the data member QSGSoftwareInternalRectangleNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::rectangleNode
      self.uglySide.call(
          'ritual_set_25QSGSoftwareRenderableNode20RenderableNodeHandle13re'
          'ctangleNode',
          self._addressOf(value),
      )

    @glpyhNode.SET
    def _setGlpyhNode(self, value: QSGSoftwareGlyphNode) -> None:
      """
      Writes Qt's data member 'QSGSoftwareGlyphNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::glpyhNode'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from . import QSGSoftwareGlyphNode
      if not isinstance(value, (QSGSoftwareGlyphNode, NoneType)):
        raise TypeException(
            'glpyhNode', value, QSGSoftwareGlyphNode, NoneType)
      #  writes the data member QSGSoftwareGlyphNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::glpyhNode
      self.uglySide.call(
          'ritual_set_25QSGSoftwareRenderableNode20RenderableNodeHandle9glp'
          'yhNode',
          self._addressOf(value),
      )

    @ninePatchNode.SET
    def _setNinePatchNode(self, value: QSGSoftwareNinePatchNode) -> None:
      """
      Writes Qt's data member 'QSGSoftwareNinePatchNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::ninePatchNode'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSGSoftwareNinePatchNode
      if not isinstance(value, (QSGSoftwareNinePatchNode, NoneType)):
        raise TypeException(
            'ninePatchNode', value, QSGSoftwareNinePatchNode, NoneType)
      #  writes the data member QSGSoftwareNinePatchNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::ninePatchNode
      self.uglySide.call(
          'ritual_set_25QSGSoftwareRenderableNode20RenderableNodeHandle13ni'
          'nePatchNode',
          self._addressOf(value),
      )

    @simpleRectangleNode.SET
    def _setSimpleRectangleNode(self, value: QSGRectangleNode) -> None:
      """
      Writes Qt's data member 'QSGRectangleNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::simpleRectangleNode'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSGRectangleNode
      if not isinstance(value, (QSGRectangleNode, NoneType)):
        raise TypeException(
            'simpleRectangleNode', value, QSGRectangleNode, NoneType)
      #  writes the data member QSGRectangleNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::
      #      simpleRectangleNode
      self.uglySide.call(
          'ritual_set_25QSGSoftwareRenderableNode20RenderableNodeHandle19si'
          'mpleRectangleNode',
          self._addressOf(value),
      )

    @simpleImageNode.SET
    def _setSimpleImageNode(self, value: QSGImageNode) -> None:
      """
      Writes Qt's data member 'QSGImageNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::simpleImageNode'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSGImageNode
      if not isinstance(value, (QSGImageNode, NoneType)):
        raise TypeException('simpleImageNode', value, QSGImageNode, NoneType)
      #  writes the data member QSGImageNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::simpleImageNode
      self.uglySide.call(
          'ritual_set_25QSGSoftwareRenderableNode20RenderableNodeHandle15si'
          'mpleImageNode',
          self._addressOf(value),
      )

    @spriteNode.SET
    def _setSpriteNode(self, value: QSGSoftwareSpriteNode) -> None:
      """
      Writes Qt's data member 'QSGSoftwareSpriteNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::spriteNode'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from . import QSGSoftwareSpriteNode
      if not isinstance(value, (QSGSoftwareSpriteNode, NoneType)):
        raise TypeException(
            'spriteNode', value, QSGSoftwareSpriteNode, NoneType)
      #  writes the data member QSGSoftwareSpriteNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::spriteNode
      self.uglySide.call(
          'ritual_set_25QSGSoftwareRenderableNode20RenderableNodeHandle10sp'
          'riteNode',
          self._addressOf(value),
      )

    @renderNode.SET
    def _setRenderNode(self, value: QSGRenderNode) -> None:
      """
      Writes Qt's data member 'QSGRenderNode *
      QSGSoftwareRenderableNode::RenderableNodeHandle::renderNode'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from . import QSGRenderNode
      if not isinstance(value, (QSGRenderNode, NoneType)):
        raise TypeException('renderNode', value, QSGRenderNode, NoneType)
      #  writes the data member QSGRenderNode *
      #      QSGSoftwareRenderableNode::RenderableNodeHandle::renderNode
      self.uglySide.call(
          'ritual_set_25QSGSoftwareRenderableNode20RenderableNodeHandle10re'
          'nderNode',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RenderableNodeHandle:
      """
      Gives a new QSGSoftwareRenderableNode::RenderableNodeHandle made by
      Qt's copy constructor: a C++
      QSGSoftwareRenderableNode::RenderableNodeHandle of its own, which
      Python owns, holding what this one holds.
      """
      return QSGSoftwareRenderableNode.RenderableNodeHandle(self)

    def __deepcopy__(self, memo: dict) -> RenderableNodeHandle:
      """As '__copy__': C++ copies a QSGSoftwareRenderableNode::RenderableNodeHandle whole."""
      return QSGSoftwareRenderableNode.RenderableNodeHandle(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGSoftwareRenderableNode::RenderableNodeHandle::RenderableNodeHandle(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgsoftwarerenderablenode-renderablenodehandle.html
      """
      #  QSGSoftwareRenderableNode::RenderableNodeHandle::
      #      RenderableNodeHandle()
      self._noteCreation(
          QSGSoftwareRenderableNode.RenderableNodeHandle,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN25QSGSoftwareRenderableNode20RenderableNodeHandleC1'
              'Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSGSoftwareRenderableNode.RenderableNodeHandle,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSGSoftwareRenderableNode::RenderableNodeHandle::RenderableNodeHandle(
      const QSGSoftwareRenderableNode::RenderableNodeHandle &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgsoftwarerenderablenode-renderablenodehandle.html

      Parameters
      ----------

      other : QSGSoftwareRenderableNode.RenderableNodeHandle
        Passed on as a value: Qt reads the C++
        QSGSoftwareRenderableNode::RenderableNodeHandle, which stays Python's
        own.
      """
      #  QSGSoftwareRenderableNode::RenderableNodeHandle::
      #      RenderableNodeHandle(const
      #      QSGSoftwareRenderableNode::RenderableNodeHandle &other)
      self._noteCreation(
          QSGSoftwareRenderableNode.RenderableNodeHandle,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN25QSGSoftwareRenderableNode20RenderableNodeHandleC1'
              'ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGSoftwareRenderableNode'

  #  Qt's '~QSGSoftwareRenderableNode()'. Naming it makes this a value class:
  #  Python owns every C++ QSGSoftwareRenderableNode behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QSGSoftwareRenderableNodeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGSoftwareRenderableNode, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_nodeType = Field()
  m_handle = Field()
  m_isOpaque = Field()
  m_isDirty = Field()
  m_dirtyRegion = Field()
  m_previousDirtyRegion = Field()
  m_transform = Field()
  m_clipRegion = Field()
  m_hasClipRegion = Field()
  m_opacity = Field()
  m_boundingRectMin = Field()
  m_boundingRectMax = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_nodeType.GET
  def _getM_nodeType(self) -> NodeType:
    """
    Reads Qt's data member 'QSGSoftwareRenderableNode::NodeType
    QSGSoftwareRenderableNode::m_nodeType'.
    """
    #  reads the data member const NodeType
    #      QSGSoftwareRenderableNode::m_nodeType
    return QSGSoftwareRenderableNode.NodeType(self.uglySide.call(
        'ritual_get_25QSGSoftwareRenderableNode10m_nodeType',
    ))

  @m_handle.GET
  def _getM_handle(self) -> RenderableNodeHandle:
    """
    Reads Qt's data member 'QSGSoftwareRenderableNode::RenderableNodeHandle
    QSGSoftwareRenderableNode::m_handle' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGSoftwareRenderableNode. It keeps this object alive while it is held.
    """
    #  reads the data member RenderableNodeHandle
    #      QSGSoftwareRenderableNode::m_handle
    address = self.uglySide.call(
        'ritual_get_25QSGSoftwareRenderableNode8m_handle',
    )
    return QSGSoftwareRenderableNode.RenderableNodeHandle._cuteInside(address, self)

  @m_isOpaque.GET
  def _getM_isOpaque(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwareRenderableNode::m_isOpaque'.
    """
    #  reads the data member bool QSGSoftwareRenderableNode::m_isOpaque
    return self.uglySide.call(
        'ritual_get_25QSGSoftwareRenderableNode10m_isOpaque',
    )

  @m_isDirty.GET
  def _getM_isDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwareRenderableNode::m_isDirty'.
    """
    #  reads the data member bool QSGSoftwareRenderableNode::m_isDirty
    return self.uglySide.call(
        'ritual_get_25QSGSoftwareRenderableNode9m_isDirty',
    )

  @m_dirtyRegion.GET
  def _getM_dirtyRegion(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QSGSoftwareRenderableNode::m_dirtyRegion'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwareRenderableNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRegion QSGSoftwareRenderableNode::m_dirtyRegion
    address = self.uglySide.call(
        'ritual_get_25QSGSoftwareRenderableNode13m_dirtyRegion',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @m_previousDirtyRegion.GET
  def _getM_previousDirtyRegion(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion
    QSGSoftwareRenderableNode::m_previousDirtyRegion' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGSoftwareRenderableNode. It keeps this object alive while it is held.
    """
    #  reads the data member QRegion
    #      QSGSoftwareRenderableNode::m_previousDirtyRegion
    address = self.uglySide.call(
        'ritual_get_25QSGSoftwareRenderableNode21m_previousDirtyRegion',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @m_transform.GET
  def _getM_transform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform
    QSGSoftwareRenderableNode::m_transform' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSGSoftwareRenderableNode. It keeps this object alive while it is held.
    """
    #  reads the data member QTransform
    #      QSGSoftwareRenderableNode::m_transform
    address = self.uglySide.call(
        'ritual_get_25QSGSoftwareRenderableNode11m_transform',
    )
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @m_clipRegion.GET
  def _getM_clipRegion(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QSGSoftwareRenderableNode::m_clipRegion'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwareRenderableNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRegion QSGSoftwareRenderableNode::m_clipRegion
    address = self.uglySide.call(
        'ritual_get_25QSGSoftwareRenderableNode12m_clipRegion',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @m_hasClipRegion.GET
  def _getM_hasClipRegion(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwareRenderableNode::m_hasClipRegion'.
    """
    #  reads the data member bool QSGSoftwareRenderableNode::m_hasClipRegion
    return self.uglySide.call(
        'ritual_get_25QSGSoftwareRenderableNode15m_hasClipRegion',
    )

  @m_opacity.GET
  def _getM_opacity(self) -> float:
    """
    Reads Qt's data member 'float QSGSoftwareRenderableNode::m_opacity'.
    """
    #  reads the data member float QSGSoftwareRenderableNode::m_opacity
    return self.uglySide.call(
        'ritual_get_25QSGSoftwareRenderableNode9m_opacity',
    )

  @m_boundingRectMin.GET
  def _getM_boundingRectMin(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    QSGSoftwareRenderableNode::m_boundingRectMin' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGSoftwareRenderableNode. It keeps this object alive while it is held.
    """
    #  reads the data member QRect
    #      QSGSoftwareRenderableNode::m_boundingRectMin
    address = self.uglySide.call(
        'ritual_get_25QSGSoftwareRenderableNode17m_boundingRectMin',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_boundingRectMax.GET
  def _getM_boundingRectMax(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    QSGSoftwareRenderableNode::m_boundingRectMax' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGSoftwareRenderableNode. It keeps this object alive while it is held.
    """
    #  reads the data member QRect
    #      QSGSoftwareRenderableNode::m_boundingRectMax
    address = self.uglySide.call(
        'ritual_get_25QSGSoftwareRenderableNode17m_boundingRectMax',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  def boundingRectMin(self) -> QRect:
    """
    Calls Qt's 'QRect QSGSoftwareRenderableNode::boundingRectMin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#boundingRectMin

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QSGSoftwareRenderableNode::boundingRectMin() const
    address = self.uglySide.call(
        'ritual_ZNK25QSGSoftwareRenderableNode15boundingRectMinEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def boundingRectMax(self) -> QRect:
    """
    Calls Qt's 'QRect QSGSoftwareRenderableNode::boundingRectMax() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#boundingRectMax

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QSGSoftwareRenderableNode::boundingRectMax() const
    address = self.uglySide.call(
        'ritual_ZNK25QSGSoftwareRenderableNode15boundingRectMaxEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def type(self) -> NodeType:
    """
    Calls Qt's 'NodeType QSGSoftwareRenderableNode::type() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#type

    Returns
    -------

    NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'NodeType(number)' gives.
    """
    #  NodeType QSGSoftwareRenderableNode::type() const
    return QSGSoftwareRenderableNode.NodeType(self.uglySide.call(
        'ritual_ZNK25QSGSoftwareRenderableNode4typeEv',
    ))

  def isOpaque(self) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareRenderableNode::isOpaque() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#isOpaque
    """
    #  bool QSGSoftwareRenderableNode::isOpaque() const
    return self.uglySide.call(
        'ritual_ZNK25QSGSoftwareRenderableNode8isOpaqueEv',
    )

  def isDirty(self) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareRenderableNode::isDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#isDirty
    """
    #  bool QSGSoftwareRenderableNode::isDirty() const
    return self.uglySide.call(
        'ritual_ZNK25QSGSoftwareRenderableNode7isDirtyEv',
    )

  def isDirtyRegionEmpty(self) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareRenderableNode::isDirtyRegionEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#isDirtyRegionEmpty
    """
    #  bool QSGSoftwareRenderableNode::isDirtyRegionEmpty() const
    return self.uglySide.call(
        'ritual_ZNK25QSGSoftwareRenderableNode18isDirtyRegionEmptyEv',
    )

  def handle(self) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QSGSoftwareRenderableNode::handle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#handle

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QSGSoftwareRenderableNode::handle() const
    address = self.uglySide.call(
        'ritual_ZNK25QSGSoftwareRenderableNode6handleEv',
    )
    from . import QSGNode
    return QSGNode._cuteAt(address)

  def transform(self) -> QTransform:
    """
    Calls Qt's 'QTransform QSGSoftwareRenderableNode::transform() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#transform

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QSGSoftwareRenderableNode::transform() const
    address = self.uglySide.call(
        'ritual_ZNK25QSGSoftwareRenderableNode9transformEv',
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  def clipRegion(self) -> QRegion:
    """
    Calls Qt's 'QRegion QSGSoftwareRenderableNode::clipRegion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#clipRegion

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QSGSoftwareRenderableNode::clipRegion() const
    address = self.uglySide.call(
        'ritual_ZNK25QSGSoftwareRenderableNode10clipRegionEv',
    )
    from ..QtGui import QRegion
    return QRegion._cuteOwning(address)

  def opacity(self) -> float:
    """
    Calls Qt's 'float QSGSoftwareRenderableNode::opacity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#opacity
    """
    #  float QSGSoftwareRenderableNode::opacity() const
    return self.uglySide.call(
        'ritual_ZNK25QSGSoftwareRenderableNode7opacityEv',
    )

  @overload()
  @overload(bool)
  def previousDirtyRegion(self, wasRemoved: bool = False) -> QRegion:
    """
    Calls Qt's 'QRegion QSGSoftwareRenderableNode::previousDirtyRegion(bool
    wasRemoved) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#previousDirtyRegion

    Parameters
    ----------

    wasRemoved : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QSGSoftwareRenderableNode::previousDirtyRegion(bool
    #      wasRemoved) const
    address = self.uglySide.call(
        'ritual_ZNK25QSGSoftwareRenderableNode19previousDirtyRegionEb',
        wasRemoved,
    )
    from ..QtGui import QRegion
    return QRegion._cuteOwning(address)

  def dirtyRegion(self) -> QRegion:
    """
    Calls Qt's 'QRegion QSGSoftwareRenderableNode::dirtyRegion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#dirtyRegion

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QSGSoftwareRenderableNode::dirtyRegion() const
    address = self.uglySide.call(
        'ritual_ZNK25QSGSoftwareRenderableNode11dirtyRegionEv',
    )
    from ..QtGui import QRegion
    return QRegion._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_handle.SET
  def _setM_handle(self, value: RenderableNodeHandle) -> None:
    """
    Writes Qt's data member 'QSGSoftwareRenderableNode::RenderableNodeHandle
    QSGSoftwareRenderableNode::m_handle'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSGSoftwareRenderableNode.RenderableNodeHandle):
      raise TypeException(
          'm_handle', value, QSGSoftwareRenderableNode.RenderableNodeHandle)
    #  writes the data member RenderableNodeHandle
    #      QSGSoftwareRenderableNode::m_handle
    self.uglySide.call(
        'ritual_set_25QSGSoftwareRenderableNode8m_handle',
        self._valueOf(value),
    )

  @m_isOpaque.SET
  def _setM_isOpaque(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwareRenderableNode::m_isOpaque'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isOpaque', value, bool)
    #  writes the data member bool QSGSoftwareRenderableNode::m_isOpaque
    self.uglySide.call(
        'ritual_set_25QSGSoftwareRenderableNode10m_isOpaque', value,
    )

  @m_isDirty.SET
  def _setM_isDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwareRenderableNode::m_isDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isDirty', value, bool)
    #  writes the data member bool QSGSoftwareRenderableNode::m_isDirty
    self.uglySide.call(
        'ritual_set_25QSGSoftwareRenderableNode9m_isDirty', value,
    )

  @m_dirtyRegion.SET
  def _setM_dirtyRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion
    QSGSoftwareRenderableNode::m_dirtyRegion'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('m_dirtyRegion', value, QRegion)
    #  writes the data member QRegion
    #      QSGSoftwareRenderableNode::m_dirtyRegion
    self.uglySide.call(
        'ritual_set_25QSGSoftwareRenderableNode13m_dirtyRegion',
        self._valueOf(value),
    )

  @m_previousDirtyRegion.SET
  def _setM_previousDirtyRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion
    QSGSoftwareRenderableNode::m_previousDirtyRegion'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('m_previousDirtyRegion', value, QRegion)
    #  writes the data member QRegion
    #      QSGSoftwareRenderableNode::m_previousDirtyRegion
    self.uglySide.call(
        'ritual_set_25QSGSoftwareRenderableNode21m_previousDirtyRegion',
        self._valueOf(value),
    )

  @m_transform.SET
  def _setM_transform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform
    QSGSoftwareRenderableNode::m_transform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('m_transform', value, QTransform)
    #  writes the data member QTransform
    #      QSGSoftwareRenderableNode::m_transform
    self.uglySide.call(
        'ritual_set_25QSGSoftwareRenderableNode11m_transform',
        self._valueOf(value),
    )

  @m_clipRegion.SET
  def _setM_clipRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion
    QSGSoftwareRenderableNode::m_clipRegion'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('m_clipRegion', value, QRegion)
    #  writes the data member QRegion QSGSoftwareRenderableNode::m_clipRegion
    self.uglySide.call(
        'ritual_set_25QSGSoftwareRenderableNode12m_clipRegion',
        self._valueOf(value),
    )

  @m_hasClipRegion.SET
  def _setM_hasClipRegion(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGSoftwareRenderableNode::m_hasClipRegion'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasClipRegion', value, bool)
    #  writes the data member bool QSGSoftwareRenderableNode::m_hasClipRegion
    self.uglySide.call(
        'ritual_set_25QSGSoftwareRenderableNode15m_hasClipRegion', value,
    )

  @m_opacity.SET
  def _setM_opacity(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSGSoftwareRenderableNode::m_opacity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_opacity', value, int, float)
    #  writes the data member float QSGSoftwareRenderableNode::m_opacity
    self.uglySide.call(
        'ritual_set_25QSGSoftwareRenderableNode9m_opacity', value,
    )

  @m_boundingRectMin.SET
  def _setM_boundingRectMin(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    QSGSoftwareRenderableNode::m_boundingRectMin'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_boundingRectMin', value, QRect)
    #  writes the data member QRect
    #      QSGSoftwareRenderableNode::m_boundingRectMin
    self.uglySide.call(
        'ritual_set_25QSGSoftwareRenderableNode17m_boundingRectMin',
        self._valueOf(value),
    )

  @m_boundingRectMax.SET
  def _setM_boundingRectMax(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    QSGSoftwareRenderableNode::m_boundingRectMax'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_boundingRectMax', value, QRect)
    #  writes the data member QRect
    #      QSGSoftwareRenderableNode::m_boundingRectMax
    self.uglySide.call(
        'ritual_set_25QSGSoftwareRenderableNode17m_boundingRectMax',
        self._valueOf(value),
    )

  @overload(QTransform)
  def setTransform(self, transform: QTransform) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNode::setTransform(const QTransform
    &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#setTransform

    Parameters
    ----------

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QSGSoftwareRenderableNode::setTransform(const QTransform
    #      &transform)
    self.uglySide.call(
        'ritual_ZN25QSGSoftwareRenderableNode12setTransformERK10QTransform',
        self._valueOf(transform),
    )

  @overload(QRegion)
  @overload(QRegion, bool)
  def setClipRegion(
      self,
      clipRegion: QRegion,
      hasClipRegion: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNode::setClipRegion(const QRegion
    &clipRegion, bool hasClipRegion)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#setClipRegion

    Parameters
    ----------

    clipRegion : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    hasClipRegion : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QSGSoftwareRenderableNode::setClipRegion(const QRegion
    #      &clipRegion, bool hasClipRegion)
    self.uglySide.call(
        'ritual_ZN25QSGSoftwareRenderableNode13setClipRegionERK7QRegionb',
        self._valueOf(clipRegion), hasClipRegion,
    )

  @overload(float)
  def setOpacity(self, opacity: float) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNode::setOpacity(float opacity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#setOpacity

    Parameters
    ----------

    opacity : float
      Passed on as it is.
    """
    #  void QSGSoftwareRenderableNode::setOpacity(float opacity)
    self.uglySide.call(
        'ritual_ZN25QSGSoftwareRenderableNode10setOpacityEf', opacity,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSGSoftwareRenderableNode:
    """
    Gives a new QSGSoftwareRenderableNode made by Qt's copy constructor: a
    C++ QSGSoftwareRenderableNode of its own, which Python owns, holding what
    this one holds.
    """
    return QSGSoftwareRenderableNode(self)

  def __deepcopy__(self, memo: dict) -> QSGSoftwareRenderableNode:
    """As '__copy__': C++ copies a QSGSoftwareRenderableNode whole."""
    return QSGSoftwareRenderableNode(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(NodeType, QSGNode)
  @overload(NodeType, NoneType)
  def __init__(self, type: NodeType, node: Optional[QSGNode]) -> None:
    """
    Notes what was given, for Qt's
    'QSGSoftwareRenderableNode::QSGSoftwareRenderableNode(NodeType type,
    QSGNode *node)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html

    Parameters
    ----------

    type : NodeType
      Passed on as its number.

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGSoftwareRenderableNode::QSGSoftwareRenderableNode(NodeType type,
    #      QSGNode *node)
    self._noteCreation(QSGSoftwareRenderableNode, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN25QSGSoftwareRenderableNodeC1ENS_8NodeTypeEP7QSGNode',
        type.value, self._addressOf(node, 'QSGNode'),
    ))

  @overload(THIS)
  def __init__(self, other: QSGSoftwareRenderableNode) -> None:
    """
    Notes what was given, for Qt's
    'QSGSoftwareRenderableNode::QSGSoftwareRenderableNode(const
    QSGSoftwareRenderableNode &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html

    Parameters
    ----------

    other : QSGSoftwareRenderableNode
      Passed on as a value: Qt reads the C++ QSGSoftwareRenderableNode, which
      stays Python's own.
    """
    #  QSGSoftwareRenderableNode::QSGSoftwareRenderableNode(const
    #      QSGSoftwareRenderableNode &other)
    self._noteCreation(QSGSoftwareRenderableNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QSGSoftwareRenderableNodeC1ERKS_',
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

  def update(self) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNode::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#update
    """
    #  void QSGSoftwareRenderableNode::update()
    self.uglySide.call('ritual_ZN25QSGSoftwareRenderableNode6updateEv')

  @overload(QPainter)
  @overload(NoneType)
  @overload(QPainter, bool)
  @overload(NoneType, bool)
  def renderNode(
      self,
      painter: Optional[QPainter],
      forceOpaquePainting: bool = False,
  ) -> QRegion:
    """
    Calls Qt's 'QRegion QSGSoftwareRenderableNode::renderNode(QPainter
    *painter, bool forceOpaquePainting)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#renderNode

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    forceOpaquePainting : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QSGSoftwareRenderableNode::renderNode(QPainter *painter, bool
    #      forceOpaquePainting)
    address = self.uglySide.call(
        'ritual_ZN25QSGSoftwareRenderableNode10renderNodeEP8QPainterb',
        self._addressOf(painter), forceOpaquePainting,
    )
    from ..QtGui import QRegion
    return QRegion._cuteOwning(address)

  def markGeometryDirty(self) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNode::markGeometryDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#markGeometryDirty
    """
    #  void QSGSoftwareRenderableNode::markGeometryDirty()
    self.uglySide.call(
        'ritual_ZN25QSGSoftwareRenderableNode17markGeometryDirtyEv',
    )

  def markMaterialDirty(self) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNode::markMaterialDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#markMaterialDirty
    """
    #  void QSGSoftwareRenderableNode::markMaterialDirty()
    self.uglySide.call(
        'ritual_ZN25QSGSoftwareRenderableNode17markMaterialDirtyEv',
    )

  @overload(QRegion)
  @overload(QRegion, bool)
  def addDirtyRegion(
      self,
      dirtyRegion: QRegion,
      forceDirty: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNode::addDirtyRegion(const QRegion
    &dirtyRegion, bool forceDirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#addDirtyRegion

    Parameters
    ----------

    dirtyRegion : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    forceDirty : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QSGSoftwareRenderableNode::addDirtyRegion(const QRegion
    #      &dirtyRegion, bool forceDirty)
    self.uglySide.call(
        'ritual_ZN25QSGSoftwareRenderableNode14addDirtyRegionERK7QRegionb',
        self._valueOf(dirtyRegion), forceDirty,
    )

  @overload(QRegion)
  def subtractDirtyRegion(self, dirtyRegion: QRegion) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNode::subtractDirtyRegion(const
    QRegion &dirtyRegion)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenode.html#subtractDirtyRegion

    Parameters
    ----------

    dirtyRegion : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  void QSGSoftwareRenderableNode::subtractDirtyRegion(const QRegion
    #      &dirtyRegion)
    self.uglySide.call(
        'ritual_ZN25QSGSoftwareRenderableNode19subtractDirtyRegionERK7QRegi'
        'on',
        self._valueOf(dirtyRegion),
    )


#  Qt's 'QList<QSGSoftwareRenderableNode *>': the list of
#  QSGSoftwareRenderableNode, which 'QList[QSGSoftwareRenderableNode]' gives.
#  It is made here, so that there is one as soon as there can be a
#  QSGSoftwareRenderableNode.
QList.createSpecialization(
    QSGSoftwareRenderableNode, 'address',
    make='ritual_list_make_QSGSoftwareRenderableNode_ptr',
    add='ritual_list_add_QSGSoftwareRenderableNode_ptr',
    size='ritual_list_size_QSGSoftwareRenderableNode_ptr',
    at='ritual_list_at_QSGSoftwareRenderableNode_ptr',
    drop='ritual_list_drop_QSGSoftwareRenderableNode_ptr',
)


#  Qt's 'QHash<QSGNode *, QSGSoftwareRenderableNode *>', which
#  'QHash[QSGNode, QSGSoftwareRenderableNode]' gives. It is completed here,
#  in the file of the class whose rituals it has.
from . import QSGNode
QHash.createSpecialization(
    QSGNode, QSGSoftwareRenderableNode, 'address',
    keyCrossing='address',
    make='ritual_map_make_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr',
    put='ritual_map_put_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr',
    size='ritual_map_size_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr',
    key='ritual_map_key_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr',
    value='ritual_map_value_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr',
    has='ritual_map_has_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr',
    get='ritual_map_get_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr',
    drop='ritual_map_drop_QHash_QSGNode_ptr_QSGSoftwareRenderableNode_ptr',
)
