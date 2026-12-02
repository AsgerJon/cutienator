"""
The 13 enums Qt writes at the top of QtQuick3DRuntimeRender, inside no class
and no namespace, each a class here. Also the 2 names Qt has for the
combinations of a flags enum among them, each holding the class of that enum.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteFlags, CuteNum


class AllocateBufferFlagValues(CuteNum, scoped=True):
  """
  The enum 'AllocateBufferFlagValues' of Qt, with the 2 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  NULL = Kee[int](0)
  SceneLifetime = Kee[int](1)


class CommandType(CuteNum, scoped=True):
  """
  The enum 'CommandType' of Qt, with the 17 names Qt gives in it. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  Unknown = Kee[int](0)
  AllocateBuffer = Kee[int](1)
  AllocateTexture = Kee[int](2)
  BindTarget = Kee[int](3)
  BindBuffer = Kee[int](4)
  BindShader = Kee[int](5)
  ApplyInstanceValue = Kee[int](6)
  ApplyBufferValue = Kee[int](7)
  Render = Kee[int](8)
  ApplyValue = Kee[int](9)
  RenderablesFilter = Kee[int](10)
  PipelineStateOverride = Kee[int](11)
  ColorAttachment = Kee[int](12)
  DepthStencilAttachment = Kee[int](13)
  DepthTextureAttachment = Kee[int](14)
  AddShaderDefine = Kee[int](15)
  SubRenderPass = Kee[int](16)


class QSSGLayerRenderPreparationResultFlag(CuteNum, scoped=True):
  """
  The enum 'QSSGLayerRenderPreparationResultFlag' of Qt, with the 12 names Qt
  gives in it. C++ keeps these names inside the enum, so the class that holds
  the enum does not have them.
  """

  WasLayerDataDirty = Kee[int](1)
  WasDirty = Kee[int](2)
  RequiresDepthTexture = Kee[int](4)
  RequiresSsaoPass = Kee[int](8)
  RequiresShadowMapPass = Kee[int](16)
  RequiresScreenTexture = Kee[int](32)
  RequiresMipmapsForScreenTexture = Kee[int](64)
  MaterialHasCustomBlendMode = Kee[int](128)
  RequiresDepthTextureMS = Kee[int](256)
  RequiresNormalTexture = Kee[int](512)
  RequiresMotionVectorPass = Kee[int](1024)
  RequiresSkyMaterialPass = Kee[int](2048)


class QSSGLightmapIODataTag(CuteNum, scoped=True):
  """
  The enum 'QSSGLightmapIODataTag' of Qt, with the 10 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  Unset = Kee[int](0)
  Mask = Kee[int](1)
  Texture_Final = Kee[int](2)
  Texture_Direct = Kee[int](3)
  Texture_Indirect = Kee[int](4)
  Metadata = Kee[int](5)
  Mesh = Kee[int](6)
  SceneMetadata = Kee[int](7)
  OriginalScale = Kee[int](8)
  Count = Kee[int](9)


class QSSGPrepContextId(CuteNum, scoped=True):
  """
  The enum 'QSSGPrepContextId' of Qt, with the 1 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Invalid = Kee[int](0)


class QSSGPrepResultId(CuteNum, scoped=True):
  """
  The enum 'QSSGPrepResultId' of Qt, with the 1 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Invalid = Kee[int](0)


class QSSGRenderBasisPlanes(CuteNum, scoped=True):
  """
  The enum 'QSSGRenderBasisPlanes' of Qt, with the 3 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  XY = Kee[int](0)
  YZ = Kee[int](1)
  XZ = Kee[int](2)


class QSSGRenderImageTextureFlagValue(CuteNum, scoped=True):
  """
  The enum 'QSSGRenderImageTextureFlagValue' of Qt, with the 4 names Qt gives
  in it. C++ keeps these names inside the enum, so the class that holds the
  enum does not have them.
  """

  HasTransparency = Kee[int](1)
  RGBE8 = Kee[int](2)
  Linear = Kee[int](4)
  PreMultipliedAlpha = Kee[int](8)


class QSSGRenderableObjectFlag(CuteNum, scoped=True):
  """
  The enum 'QSSGRenderableObjectFlag' of Qt, with the 23 names Qt gives in
  it. C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  HasTransparency = Kee[int](1)
  CompletelyTransparent = Kee[int](2)
  Dirty = Kee[int](4)
  CastsShadows = Kee[int](8)
  ReceivesShadows = Kee[int](16)
  HasAttributePosition = Kee[int](32)
  HasAttributeNormal = Kee[int](64)
  HasAttributeTexCoord0 = Kee[int](128)
  HasAttributeTexCoord1 = Kee[int](256)
  HasAttributeTangent = Kee[int](512)
  HasAttributeBinormal = Kee[int](1024)
  HasAttributeColor = Kee[int](2048)
  HasAttributeJointAndWeight = Kee[int](4096)
  IsPointsTopology = Kee[int](8192)
  HasAttributeMorphTarget = Kee[int](16384)
  RequiresScreenTexture = Kee[int](32768)
  ReceivesReflections = Kee[int](65536)
  UsedInBakedLighting = Kee[int](131072)
  RendersWithLightmap = Kee[int](262144)
  HasAttributeTexCoordLightmap = Kee[int](524288)
  CastsReflections = Kee[int](1048576)
  RequiresNormalTexture = Kee[int](2097152)
  IsMotionVectorParticipant = Kee[int](4194304)


class QSSGRenderablesFilter(CuteFlags, number='unsigned int', scoped=True):
  """
  The flags enum 'QSSGRenderablesFilter' of Qt, with the 3 names Qt gives in
  it. Qt names the type of its combinations 'QSSGRenderablesFilters'. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Opaque = 0x1
  Transparent = 0x2
  All = 0x3

QSSGRenderablesFilters = QSSGRenderablesFilter


class QSSGRenderablesId(CuteNum, scoped=True):
  """
  The enum 'QSSGRenderablesId' of Qt, with the 1 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Invalid = Kee[int](0)


class QSSGRhiSamplerBindingHints(CuteNum, scoped=True):
  """
  The enum 'QSSGRhiSamplerBindingHints' of Qt, with the 11 names Qt gives in
  it. C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  LightProbe = Kee[int](64)
  ScreenTexture = Kee[int](65)
  DepthTexture = Kee[int](66)
  AoTexture = Kee[int](67)
  LightmapTexture = Kee[int](68)
  DepthTextureArray = Kee[int](69)
  ScreenTextureArray = Kee[int](70)
  AoTextureArray = Kee[int](71)
  NormalTexture = Kee[int](72)
  MotionVectorTexture = Kee[int](73)
  BindingMapSize = Kee[int](74)


class QSSGShaderGeneratorStage(CuteFlags, scoped=True):
  """
  The flags enum 'QSSGShaderGeneratorStage' of Qt, with the 4 names Qt gives
  in it. Qt names the type of its combinations
  'QSSGShaderGeneratorStageFlags'. C++ keeps these names inside the enum, so
  the class that holds the enum does not have them.
  """

  NULL = 0x0
  Vertex = 0x1
  Fragment = 0x2
  StageCount = 0x2

QSSGShaderGeneratorStageFlags = QSSGShaderGeneratorStage
