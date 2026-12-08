"""
Qt3DRender::Render::UniformBlockValueBuilder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/uniformblockbuilder_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::UniformBlockValueBuilder to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class UniformBlockValueBuilder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::UniformBlockValueBuilder: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::UniformBlockValueBuilder.

  C++ hands a Qt3DRender::Render::UniformBlockValueBuilder around as a copy,
  so every C++ Qt3DRender::Render::UniformBlockValueBuilder behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::UniformBlockValueBuilder that
  has a ritual and that Python can call so far, 2 names in all:
  'buildActiveUniformNameValueMapHelper',
  'buildActiveUniformNameValueMapStructHelper'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::UniformBlockValueBuilder that Python can read are
  attributes, 4 in all: 'activeUniformNamesToValue', 'm_shaderDataManager',
  'm_textureManager', 'm_viewMatrix'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::Render::UniformBlockValueBuilder::UniformBlockValueBuilder(
    const std::vector<int> &uniformNamesIds, ShaderDataManager
    *shaderDataManager, TextureManager *textureManager, const Matrix4x4
    &matrix)': names 'std::vector<int>', which has no cute class yet.
  - Qt's
    'Qt3DRender::Render::UniformBlockValueBuilder::~UniformBlockValueBuilder(
    )': the destructor: Python removes its C++
    Qt3DRender::Render::UniformBlockValueBuilder by it, and has no other use
    for it.
  - Qt's 'reads the data member const std::vector<int> &
    Qt3DRender::Render::UniformBlockValueBuilder::m_uniformNamesIds': gives
    'std::vector<int>', which has no cute class yet.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::UniformBlockValueBuilder is created at the
    first use, not by 'Qt3DRender::Render::UniformBlockValueBuilder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::UniformBlockValueBuilder back
    gives a copy the ritual made for Python, in a new cute
    Qt3DRender::Render::UniformBlockValueBuilder.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::UniformBlockValueBuilder'

  #  Qt's '~Qt3DRender::Render::UniformBlockValueBuilder()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DRender::Render::UniformBlockValueBuilder behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN10Qt3DRender6Render24UniformBlockValueBuilderD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::UniformBlockValueBuilder,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  activeUniformNamesToValue = Field()
  m_shaderDataManager = Field()
  m_textureManager = Field()
  m_viewMatrix = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @activeUniformNamesToValue.GET
  def _getActiveUniformNamesToValue(self) -> QHash[int, QVariant]:
    """
    Reads Qt's data member 'Qt3DRender::Render::UniformBlockValueBuilderHash
    Qt3DRender::Render::UniformBlockValueBuilder::activeUniformNamesToValue'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Render::UniformBlockValueBuilder. It
    keeps this object alive while it is held.
    """
    #  reads the data member UniformBlockValueBuilderHash
    #      Qt3DRender::Render::UniformBlockValueBuilder::
    #      activeUniformNamesToValue
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render24UniformBlockValueBuilder25activeUn'
        'iformNamesToValue',
    )
    from ..QtCore import QVariant
    return QHash[int, QVariant]._cuteInside(address, self)

  @m_shaderDataManager.GET
  def _getM_shaderDataManager(
      self,
  ) -> Optional[Qt3DRender.Render.ShaderDataManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::ShaderDataManager *
    Qt3DRender::Render::UniformBlockValueBuilder::m_shaderDataManager'.
    """
    #  reads the data member ShaderDataManager *
    #      Qt3DRender::Render::UniformBlockValueBuilder::m_shaderDataManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render24UniformBlockValueBuilder19m_shader'
        'DataManager',
    )
    return Qt3DRender.Render.ShaderDataManager._cuteAt(address)

  @m_textureManager.GET
  def _getM_textureManager(
      self,
  ) -> Optional[Qt3DRender.Render.TextureManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::TextureManager *
    Qt3DRender::Render::UniformBlockValueBuilder::m_textureManager'.
    """
    #  reads the data member TextureManager *
    #      Qt3DRender::Render::UniformBlockValueBuilder::m_textureManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render24UniformBlockValueBuilder16m_textur'
        'eManager',
    )
    return Qt3DRender.Render.TextureManager._cuteAt(address)

  @m_viewMatrix.GET
  def _getM_viewMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'const Matrix4x4 &
    Qt3DRender::Render::UniformBlockValueBuilder::m_viewMatrix'.
    """
    #  reads the data member const Matrix4x4 &
    #      Qt3DRender::Render::UniformBlockValueBuilder::m_viewMatrix
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render24UniformBlockValueBuilder12m_viewMa'
        'trix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @activeUniformNamesToValue.SET
  def _setActiveUniformNamesToValue(
      self,
      value: QHash[int, QVariant],
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::UniformBlockValueBuilderHash
    Qt3DRender::Render::UniformBlockValueBuilder::activeUniformNamesToValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QHash[int, QVariant](value)
    if not isinstance(value, QHash[int, QVariant]):
      raise TypeException(
          'activeUniformNamesToValue', value, QHash[int, QVariant])
    #  writes the data member UniformBlockValueBuilderHash
    #      Qt3DRender::Render::UniformBlockValueBuilder::
    #      activeUniformNamesToValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render24UniformBlockValueBuilder25activeUn'
        'iformNamesToValue',
        self._valueOf(value),
    )

  @m_shaderDataManager.SET
  def _setM_shaderDataManager(
      self,
      value: Qt3DRender.Render.ShaderDataManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ShaderDataManager *
    Qt3DRender::Render::UniformBlockValueBuilder::m_shaderDataManager'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.ShaderDataManager, NoneType)):
      raise TypeException(
          'm_shaderDataManager', value, Qt3DRender.Render.ShaderDataManager, NoneType)
    #  writes the data member ShaderDataManager *
    #      Qt3DRender::Render::UniformBlockValueBuilder::m_shaderDataManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render24UniformBlockValueBuilder19m_shader'
        'DataManager',
        self._addressOf(value),
    )

  @m_textureManager.SET
  def _setM_textureManager(
      self,
      value: Qt3DRender.Render.TextureManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::TextureManager *
    Qt3DRender::Render::UniformBlockValueBuilder::m_textureManager'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.TextureManager, NoneType)):
      raise TypeException(
          'm_textureManager', value, Qt3DRender.Render.TextureManager, NoneType)
    #  writes the data member TextureManager *
    #      Qt3DRender::Render::UniformBlockValueBuilder::m_textureManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render24UniformBlockValueBuilder16m_textur'
        'eManager',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> UniformBlockValueBuilder:
    """
    Gives a new Qt3DRender::Render::UniformBlockValueBuilder made by Qt's
    copy constructor: a C++ Qt3DRender::Render::UniformBlockValueBuilder of
    its own, which Python owns, holding what this one holds.
    """
    return UniformBlockValueBuilder(self)

  def __deepcopy__(self, memo: dict) -> UniformBlockValueBuilder:
    """As '__copy__': C++ copies a Qt3DRender::Render::UniformBlockValueBuilder whole."""
    return UniformBlockValueBuilder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: UniformBlockValueBuilder) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::UniformBlockValueBuilder::UniformBlockValueBuilder(
    const Qt3DRender::Render::UniformBlockValueBuilder &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-uniformblockvaluebuilder.html

    Parameters
    ----------

    other : UniformBlockValueBuilder
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::UniformBlockValueBuilder, which stays Python's own.
    """
    #  Qt3DRender::Render::UniformBlockValueBuilder::
    #      UniformBlockValueBuilder(const
    #      Qt3DRender::Render::UniformBlockValueBuilder &other)
    self._noteCreation(UniformBlockValueBuilder, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render24UniformBlockValueBuilderC1ERKS1_',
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

  @overload(
      WAIT['Qt3DRender.Render.ShaderData'], str, int, int,
      Qt3DRender.Render.ShaderData.PropertyValue,
  )
  @overload(WAIT['Qt3DRender.Render.ShaderData'], str, int, int, NoneType)
  @overload(
      NoneType, str, int, int, Qt3DRender.Render.ShaderData.PropertyValue,
  )
  @overload(NoneType, str, int, int, NoneType)
  def buildActiveUniformNameValueMapHelper(
      self,
      currentShaderData: Optional[Qt3DRender.Render.ShaderData],
      blockName: str,
      propertyInBlockNameId: int,
      propertyNameId: int,
      value: Optional[Qt3DRender.Render.ShaderData.PropertyValue],
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::UniformBlockValueBuilder::
    buildActiveUniformNameValueMapHelper(const ShaderData *currentShaderData,
    const QString &blockName, const int propertyInBlockNameId, const int
    propertyNameId, const ShaderData::PropertyValue *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-uniformblockvaluebuilder.html

    Parameters
    ----------

    currentShaderData : Optional[Qt3DRender.Render.ShaderData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    blockName : str
      Passed on as it is: a QString is made of it for the call.

    propertyInBlockNameId : int
      Passed on as it is.

    propertyNameId : int
      Passed on as it is.

    value : Optional[Qt3DRender.Render.ShaderData.PropertyValue]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::UniformBlockValueBuilder::
    #      buildActiveUniformNameValueMapHelper(const ShaderData
    #      *currentShaderData, const QString &blockName, const int
    #      propertyInBlockNameId, const int propertyNameId, const
    #      ShaderData::PropertyValue *value)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render24UniformBlockValueBuilder36buildActiv'
        'eUniformNameValueMapHelperEPKNS0_10ShaderDataERK7QStringiiPKNS2_13'
        'PropertyValueE',
        self._addressOf(currentShaderData), blockName, propertyInBlockNameId,
        propertyNameId, self._addressOf(value),
    )

  @overload(WAIT['Qt3DRender.Render.ShaderData'], str)
  @overload(NoneType, str)
  @overload(WAIT['Qt3DRender.Render.ShaderData'], str, str)
  @overload(NoneType, str, str)
  def buildActiveUniformNameValueMapStructHelper(
      self,
      rShaderData: Optional[Qt3DRender.Render.ShaderData],
      blockName: str,
      qmlPropertyName: str = '',
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::UniformBlockValueBuilder::
    buildActiveUniformNameValueMapStructHelper(ShaderData *rShaderData, const
    QString &blockName, const QString &qmlPropertyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-uniformblockvaluebuilder.html

    Parameters
    ----------

    rShaderData : Optional[Qt3DRender.Render.ShaderData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    blockName : str
      Passed on as it is: a QString is made of it for the call.

    qmlPropertyName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void Qt3DRender::Render::UniformBlockValueBuilder::
    #      buildActiveUniformNameValueMapStructHelper(ShaderData
    #      *rShaderData, const QString &blockName, const QString
    #      &qmlPropertyName)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render24UniformBlockValueBuilder42buildActiv'
        'eUniformNameValueMapStructHelperEPNS0_10ShaderDataERK7QStringS6_',
        self._addressOf(rShaderData), blockName, qmlPropertyName,
    )
