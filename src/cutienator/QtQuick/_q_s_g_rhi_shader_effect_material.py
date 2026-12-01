"""
QSGRhiShaderEffectMaterial binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgrhishadereffectnode_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGRhiShaderEffectMaterial to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QList
from . import QSGMaterial, QSGRendererInterface, QSGShaderEffectNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSGMaterialShader, QSGMaterialType

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGRhiShaderEffectMaterial(QSGMaterial):
  """
  The cute side of Qt's QSGRhiShaderEffectMaterial: a plain Python object
  standing in front of one C++ QSGRhiShaderEffectMaterial.

  It is built on the cute 'QSGMaterial', as Qt's QSGRhiShaderEffectMaterial
  is built on Qt's QSGMaterial, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGRhiShaderEffectMaterial that has a ritual and
  that Python can call so far, 5 names in all: 'compare', 'type',
  'createShader', 'updateTextureProviders', 'usesSubRectUniform'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QSGRhiShaderEffectMaterial that Python
  can read are attributes, 12 in all: 'm_node', 'm_materialType',
  'm_materialTypeCacheKey', 'm_linker', 'm_textureProviders',
  'm_geometryUsesTextureSubRect', 'm_cullMode', 'm_hasCustomVertexShader',
  'm_hasCustomFragmentShader', 'm_vertexShader', 'm_fragmentShader',
  'm_dummyTexture'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member void *
    QSGRhiShaderEffectMaterial::m_materialTypeCacheKey': a data member of a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QSGRhiShaderEffectMaterial.

  What to expect
  --------------

  - The C++ QSGRhiShaderEffectMaterial is created at the first use, not by
    'QSGRhiShaderEffectMaterial(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGRhiShaderEffectMaterial.
  - Each name of Qt's QSGRhiShaderEffectMaterial that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGRhiShaderEffectMaterial'

  #  A C++ QSGRhiShaderEffectMaterial Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGRhiShaderEffectMaterial'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGRhiShaderEffectMaterial, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_node = Field()
  m_materialType = Field()
  m_materialTypeCacheKey = Field()
  m_linker = Field()
  m_textureProviders = Field()
  m_geometryUsesTextureSubRect = Field()
  m_cullMode = Field()
  m_hasCustomVertexShader = Field()
  m_hasCustomFragmentShader = Field()
  m_vertexShader = Field()
  m_fragmentShader = Field()
  m_dummyTexture = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_node.GET
  def _getM_node(self) -> Optional[QSGRhiShaderEffectNode]:
    """
    Reads Qt's data member 'QSGRhiShaderEffectNode *
    QSGRhiShaderEffectMaterial::m_node'.
    """
    #  reads the data member QSGRhiShaderEffectNode *
    #      QSGRhiShaderEffectMaterial::m_node
    address = self.uglySide.call(
        'ritual_get_26QSGRhiShaderEffectMaterial6m_node',
    )
    from . import QSGRhiShaderEffectNode
    return QSGRhiShaderEffectNode._cuteAt(address)

  @m_materialType.GET
  def _getM_materialType(self) -> Optional[QSGMaterialType]:
    """
    Reads Qt's data member 'QSGMaterialType *
    QSGRhiShaderEffectMaterial::m_materialType'.
    """
    #  reads the data member QSGMaterialType *
    #      QSGRhiShaderEffectMaterial::m_materialType
    address = self.uglySide.call(
        'ritual_get_26QSGRhiShaderEffectMaterial14m_materialType',
    )
    from . import QSGMaterialType
    return QSGMaterialType._cuteAt(address)

  @m_materialTypeCacheKey.GET
  def _getM_materialTypeCacheKey(self) -> Optional[int]:
    """
    Reads Qt's data member 'void *
    QSGRhiShaderEffectMaterial::m_materialTypeCacheKey'.
    """
    #  reads the data member void *
    #      QSGRhiShaderEffectMaterial::m_materialTypeCacheKey
    return self.uglySide.call(
        'ritual_get_26QSGRhiShaderEffectMaterial22m_materialTypeCacheKey',
    )

  @m_linker.GET
  def _getM_linker(self) -> QSGRhiShaderLinker:
    """
    Reads Qt's data member 'QSGRhiShaderLinker
    QSGRhiShaderEffectMaterial::m_linker' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGRhiShaderEffectMaterial. It keeps this object alive while it is held.
    """
    #  reads the data member QSGRhiShaderLinker
    #      QSGRhiShaderEffectMaterial::m_linker
    address = self.uglySide.call(
        'ritual_get_26QSGRhiShaderEffectMaterial8m_linker',
    )
    from . import QSGRhiShaderLinker
    return QSGRhiShaderLinker._cuteInside(address, self)

  @m_textureProviders.GET
  def _getM_textureProviders(self) -> QList[QSGTextureProvider]:
    """
    Reads Qt's data member 'QList<QSGTextureProvider *>
    QSGRhiShaderEffectMaterial::m_textureProviders' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGRhiShaderEffectMaterial. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSGTextureProvider *>
    #      QSGRhiShaderEffectMaterial::m_textureProviders
    address = self.uglySide.call(
        'ritual_get_26QSGRhiShaderEffectMaterial18m_textureProviders',
    )
    from . import QSGTextureProvider
    return QList[QSGTextureProvider]._cuteInside(address, self)

  @m_geometryUsesTextureSubRect.GET
  def _getM_geometryUsesTextureSubRect(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGRhiShaderEffectMaterial::m_geometryUsesTextureSubRect'.
    """
    #  reads the data member bool
    #      QSGRhiShaderEffectMaterial::m_geometryUsesTextureSubRect
    return self.uglySide.call(
        'ritual_get_26QSGRhiShaderEffectMaterial28m_geometryUsesTextureSubR'
        'ect',
    )

  @m_cullMode.GET
  def _getM_cullMode(self) -> QSGShaderEffectNode.CullMode:
    """
    Reads Qt's data member 'QSGShaderEffectNode::CullMode
    QSGRhiShaderEffectMaterial::m_cullMode'.
    """
    #  reads the data member QSGShaderEffectNode::CullMode
    #      QSGRhiShaderEffectMaterial::m_cullMode
    return QSGShaderEffectNode.CullMode(self.uglySide.call(
        'ritual_get_26QSGRhiShaderEffectMaterial10m_cullMode',
    ))

  @m_hasCustomVertexShader.GET
  def _getM_hasCustomVertexShader(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGRhiShaderEffectMaterial::m_hasCustomVertexShader'.
    """
    #  reads the data member bool
    #      QSGRhiShaderEffectMaterial::m_hasCustomVertexShader
    return self.uglySide.call(
        'ritual_get_26QSGRhiShaderEffectMaterial23m_hasCustomVertexShader',
    )

  @m_hasCustomFragmentShader.GET
  def _getM_hasCustomFragmentShader(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGRhiShaderEffectMaterial::m_hasCustomFragmentShader'.
    """
    #  reads the data member bool
    #      QSGRhiShaderEffectMaterial::m_hasCustomFragmentShader
    return self.uglySide.call(
        'ritual_get_26QSGRhiShaderEffectMaterial25m_hasCustomFragmentShader',
    )

  @m_vertexShader.GET
  def _getM_vertexShader(self) -> QShader:
    """
    Reads Qt's data member 'QShader
    QSGRhiShaderEffectMaterial::m_vertexShader' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGRhiShaderEffectMaterial. It keeps this object alive while it is held.
    """
    #  reads the data member QShader
    #      QSGRhiShaderEffectMaterial::m_vertexShader
    address = self.uglySide.call(
        'ritual_get_26QSGRhiShaderEffectMaterial14m_vertexShader',
    )
    from ..QtGui import QShader
    return QShader._cuteInside(address, self)

  @m_fragmentShader.GET
  def _getM_fragmentShader(self) -> QShader:
    """
    Reads Qt's data member 'QShader
    QSGRhiShaderEffectMaterial::m_fragmentShader' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGRhiShaderEffectMaterial. It keeps this object alive while it is held.
    """
    #  reads the data member QShader
    #      QSGRhiShaderEffectMaterial::m_fragmentShader
    address = self.uglySide.call(
        'ritual_get_26QSGRhiShaderEffectMaterial16m_fragmentShader',
    )
    from ..QtGui import QShader
    return QShader._cuteInside(address, self)

  @m_dummyTexture.GET
  def _getM_dummyTexture(self) -> Optional[QSGPlainTexture]:
    """
    Reads Qt's data member 'QSGPlainTexture *
    QSGRhiShaderEffectMaterial::m_dummyTexture'.
    """
    #  reads the data member QSGPlainTexture *
    #      QSGRhiShaderEffectMaterial::m_dummyTexture
    address = self.uglySide.call(
        'ritual_get_26QSGRhiShaderEffectMaterial14m_dummyTexture',
    )
    from . import QSGPlainTexture
    return QSGPlainTexture._cuteAt(address)

  @overload(QSGMaterial)
  @overload(NoneType)
  def compare(self, other: Optional[QSGMaterial]) -> int:
    """
    Calls Qt's 'int QSGRhiShaderEffectMaterial::compare(const QSGMaterial
    *other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhishadereffectmaterial.html#compare

    Parameters
    ----------

    other : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QSGRhiShaderEffectMaterial::compare(const QSGMaterial *other)
    #      const
    ritual = 'ritual_ZNK26QSGRhiShaderEffectMaterial7compareEPK11QSGMaterial'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK26QSGRhiShaderEffectMaterial7compareEPK11QSGMateri'
          'al')
    return self.uglySide.call(ritual, self._addressOf(other))

  def type(self) -> Optional[QSGMaterialType]:
    """
    Calls Qt's 'QSGMaterialType *QSGRhiShaderEffectMaterial::type() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhishadereffectmaterial.html#type

    Returns
    -------

    Optional[QSGMaterialType]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterialType *QSGRhiShaderEffectMaterial::type() const
    ritual = 'ritual_ZNK26QSGRhiShaderEffectMaterial4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK26QSGRhiShaderEffectMaterial4typeEv'
    address = self.uglySide.call(ritual)
    from . import QSGMaterialType
    return QSGMaterialType._cuteAt(address)

  @overload(QSGRendererInterface.RenderMode)
  def createShader(
      self,
      renderMode: QSGRendererInterface.RenderMode,
  ) -> Optional[QSGMaterialShader]:
    """
    Calls Qt's 'QSGMaterialShader
    *QSGRhiShaderEffectMaterial::createShader(QSGRendererInterface::
    RenderMode renderMode) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhishadereffectmaterial.html#createShader

    Parameters
    ----------

    renderMode : QSGRendererInterface.RenderMode
      Passed on as its number.

    Returns
    -------

    Optional[QSGMaterialShader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterialShader
    #      *QSGRhiShaderEffectMaterial::createShader(QSGRendererInterface::
    #      RenderMode renderMode) const
    ritual = (
        'ritual_ZNK26QSGRhiShaderEffectMaterial12createShaderEN20QSGRendere'
        'rInterface10RenderModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK26QSGRhiShaderEffectMaterial12createShaderEN20QSGR'
          'endererInterface10RenderModeE')
    address = self.uglySide.call(ritual, renderMode.value)
    from . import QSGMaterialShader
    return QSGMaterialShader._cuteAt(address)

  @overload(int)
  def usesSubRectUniform(self, binding: int) -> bool:
    """
    Calls Qt's 'bool QSGRhiShaderEffectMaterial::usesSubRectUniform(int
    binding) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhishadereffectmaterial.html#usesSubRectUniform

    Parameters
    ----------

    binding : int
      Passed on as it is.
    """
    #  bool QSGRhiShaderEffectMaterial::usesSubRectUniform(int binding) const
    return self.uglySide.call(
        'ritual_ZNK26QSGRhiShaderEffectMaterial18usesSubRectUniformEi',
        binding,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_node.SET
  def _setM_node(self, value: QSGRhiShaderEffectNode) -> None:
    """
    Writes Qt's data member 'QSGRhiShaderEffectNode *
    QSGRhiShaderEffectMaterial::m_node'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGRhiShaderEffectNode
    if not isinstance(value, (QSGRhiShaderEffectNode, NoneType)):
      raise TypeException('m_node', value, QSGRhiShaderEffectNode, NoneType)
    #  writes the data member QSGRhiShaderEffectNode *
    #      QSGRhiShaderEffectMaterial::m_node
    self.uglySide.call(
        'ritual_set_26QSGRhiShaderEffectMaterial6m_node',
        self._addressOf(value),
    )

  @m_materialType.SET
  def _setM_materialType(self, value: QSGMaterialType) -> None:
    """
    Writes Qt's data member 'QSGMaterialType *
    QSGRhiShaderEffectMaterial::m_materialType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSGMaterialType
    if not isinstance(value, (QSGMaterialType, NoneType)):
      raise TypeException('m_materialType', value, QSGMaterialType, NoneType)
    #  writes the data member QSGMaterialType *
    #      QSGRhiShaderEffectMaterial::m_materialType
    self.uglySide.call(
        'ritual_set_26QSGRhiShaderEffectMaterial14m_materialType',
        self._addressOf(value),
    )

  @m_linker.SET
  def _setM_linker(self, value: QSGRhiShaderLinker) -> None:
    """
    Writes Qt's data member 'QSGRhiShaderLinker
    QSGRhiShaderEffectMaterial::m_linker'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGRhiShaderLinker
    if not isinstance(value, QSGRhiShaderLinker):
      raise TypeException('m_linker', value, QSGRhiShaderLinker)
    #  writes the data member QSGRhiShaderLinker
    #      QSGRhiShaderEffectMaterial::m_linker
    self.uglySide.call(
        'ritual_set_26QSGRhiShaderEffectMaterial8m_linker',
        self._valueOf(value),
    )

  @m_textureProviders.SET
  def _setM_textureProviders(self, value: QList[QSGTextureProvider]) -> None:
    """
    Writes Qt's data member 'QList<QSGTextureProvider *>
    QSGRhiShaderEffectMaterial::m_textureProviders'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSGTextureProvider
    if isinstance(value, (list, tuple)):
      value = QList[QSGTextureProvider](value)
    if not isinstance(value, QList[QSGTextureProvider]):
      raise TypeException(
          'm_textureProviders', value, QList[QSGTextureProvider])
    #  writes the data member QList<QSGTextureProvider *>
    #      QSGRhiShaderEffectMaterial::m_textureProviders
    self.uglySide.call(
        'ritual_set_26QSGRhiShaderEffectMaterial18m_textureProviders',
        self._valueOf(value),
    )

  @m_geometryUsesTextureSubRect.SET
  def _setM_geometryUsesTextureSubRect(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGRhiShaderEffectMaterial::m_geometryUsesTextureSubRect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_geometryUsesTextureSubRect', value, bool)
    #  writes the data member bool
    #      QSGRhiShaderEffectMaterial::m_geometryUsesTextureSubRect
    self.uglySide.call(
        'ritual_set_26QSGRhiShaderEffectMaterial28m_geometryUsesTextureSubR'
        'ect',
        value,
    )

  @m_cullMode.SET
  def _setM_cullMode(self, value: QSGShaderEffectNode.CullMode) -> None:
    """
    Writes Qt's data member 'QSGShaderEffectNode::CullMode
    QSGRhiShaderEffectMaterial::m_cullMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGShaderEffectNode.CullMode):
      raise TypeException('m_cullMode', value, QSGShaderEffectNode.CullMode)
    #  writes the data member QSGShaderEffectNode::CullMode
    #      QSGRhiShaderEffectMaterial::m_cullMode
    self.uglySide.call(
        'ritual_set_26QSGRhiShaderEffectMaterial10m_cullMode', value.value,
    )

  @m_hasCustomVertexShader.SET
  def _setM_hasCustomVertexShader(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGRhiShaderEffectMaterial::m_hasCustomVertexShader'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasCustomVertexShader', value, bool)
    #  writes the data member bool
    #      QSGRhiShaderEffectMaterial::m_hasCustomVertexShader
    self.uglySide.call(
        'ritual_set_26QSGRhiShaderEffectMaterial23m_hasCustomVertexShader',
        value,
    )

  @m_hasCustomFragmentShader.SET
  def _setM_hasCustomFragmentShader(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGRhiShaderEffectMaterial::m_hasCustomFragmentShader'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasCustomFragmentShader', value, bool)
    #  writes the data member bool
    #      QSGRhiShaderEffectMaterial::m_hasCustomFragmentShader
    self.uglySide.call(
        'ritual_set_26QSGRhiShaderEffectMaterial25m_hasCustomFragmentShader',
        value,
    )

  @m_vertexShader.SET
  def _setM_vertexShader(self, value: QShader) -> None:
    """
    Writes Qt's data member 'QShader
    QSGRhiShaderEffectMaterial::m_vertexShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QShader
    if not isinstance(value, QShader):
      raise TypeException('m_vertexShader', value, QShader)
    #  writes the data member QShader
    #      QSGRhiShaderEffectMaterial::m_vertexShader
    self.uglySide.call(
        'ritual_set_26QSGRhiShaderEffectMaterial14m_vertexShader',
        self._valueOf(value),
    )

  @m_fragmentShader.SET
  def _setM_fragmentShader(self, value: QShader) -> None:
    """
    Writes Qt's data member 'QShader
    QSGRhiShaderEffectMaterial::m_fragmentShader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QShader
    if not isinstance(value, QShader):
      raise TypeException('m_fragmentShader', value, QShader)
    #  writes the data member QShader
    #      QSGRhiShaderEffectMaterial::m_fragmentShader
    self.uglySide.call(
        'ritual_set_26QSGRhiShaderEffectMaterial16m_fragmentShader',
        self._valueOf(value),
    )

  @m_dummyTexture.SET
  def _setM_dummyTexture(self, value: QSGPlainTexture) -> None:
    """
    Writes Qt's data member 'QSGPlainTexture *
    QSGRhiShaderEffectMaterial::m_dummyTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSGPlainTexture
    if not isinstance(value, (QSGPlainTexture, NoneType)):
      raise TypeException('m_dummyTexture', value, QSGPlainTexture, NoneType)
    #  writes the data member QSGPlainTexture *
    #      QSGRhiShaderEffectMaterial::m_dummyTexture
    self.uglySide.call(
        'ritual_set_26QSGRhiShaderEffectMaterial14m_dummyTexture',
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
    Qt's 'QSGRhiShaderEffectMaterial::QSGRhiShaderEffectMaterial(
    QSGRhiShaderEffectNode *node)': leans on
    'QSGRhiShaderEffectMaterial::~QSGRhiShaderEffectMaterial()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QSGRhiShaderEffectMaterial.__init__' has no cute function yet. "
        "Qt's "
        "'QSGRhiShaderEffectMaterial::QSGRhiShaderEffectMaterial(QSGRhiShade"
        "rEffectNode *node)': leans on "
        "'QSGRhiShaderEffectMaterial::~QSGRhiShaderEffectMaterial()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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

  @overload(bool)
  def updateTextureProviders(self, layoutChange: bool) -> None:
    """
    Calls Qt's 'void QSGRhiShaderEffectMaterial::updateTextureProviders(bool
    layoutChange)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhishadereffectmaterial.html

    Parameters
    ----------

    layoutChange : bool
      Passed on as it is.
    """
    #  void QSGRhiShaderEffectMaterial::updateTextureProviders(bool
    #      layoutChange)
    self.uglySide.call(
        'ritual_ZN26QSGRhiShaderEffectMaterial22updateTextureProvidersEb',
        layoutChange,
    )
