"""
The 15 enums Qt writes at the top of QtQuick3DUtils, inside no class and no
namespace, each a class here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class HandleType(CuteNum, scoped=True):
  """
  The enum 'HandleType' of Qt, with the 2 names Qt gives in it. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  Layer = Kee[int](0)
  Node = Kee[int](1)


class QSSGCameraId(CuteNum, scoped=True):
  """
  The enum 'QSSGCameraId' of Qt, with the 1 names Qt gives in it. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  Invalid = Kee[int](0)


class QSSGCullFaceMode(CuteNum, scoped=True):
  """
  The enum 'QSSGCullFaceMode' of Qt, with the 5 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Unknown = Kee[int](0)
  Back = Kee[int](1)
  Front = Kee[int](2)
  Disabled = Kee[int](3)
  FrontAndBack = Kee[int](4)


class QSSGDepthDrawMode(CuteNum, scoped=True):
  """
  The enum 'QSSGDepthDrawMode' of Qt, with the 4 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  OpaqueOnly = Kee[int](0)
  Always = Kee[int](1)
  Never = Kee[int](2)
  OpaquePrePass = Kee[int](3)


class QSSGExtensionId(CuteNum, scoped=True):
  """
  The enum 'QSSGExtensionId' of Qt, with the 1 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Invalid = Kee[int](0)


class QSSGNodeId(CuteNum, scoped=True):
  """
  The enum 'QSSGNodeId' of Qt, with the 1 names Qt gives in it. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  Invalid = Kee[int](0)


class QSSGRenderComponentType(CuteNum, scoped=True):
  """
  The enum 'QSSGRenderComponentType' of Qt, with the 11 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  UnsignedInt8 = Kee[int](1)
  Int8 = Kee[int](2)
  UnsignedInt16 = Kee[int](3)
  Int16 = Kee[int](4)
  UnsignedInt32 = Kee[int](5)
  Int32 = Kee[int](6)
  UnsignedInt64 = Kee[int](7)
  Int64 = Kee[int](8)
  Float16 = Kee[int](9)
  Float32 = Kee[int](10)
  Float64 = Kee[int](11)


class QSSGRenderDrawMode(CuteNum, scoped=True):
  """
  The enum 'QSSGRenderDrawMode' of Qt, with the 7 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Points = Kee[int](1)
  LineStrip = Kee[int](2)
  LineLoop = Kee[int](3)
  Lines = Kee[int](4)
  TriangleStrip = Kee[int](5)
  TriangleFan = Kee[int](6)
  Triangles = Kee[int](7)


class QSSGRenderSamplerType(CuteNum, scoped=True):
  """
  The enum 'QSSGRenderSamplerType' of Qt, with the 7 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  Unknown = Kee[int](0)
  Sampler2D = Kee[int](1)
  Sampler2DArray = Kee[int](2)
  Sampler3D = Kee[int](3)
  SamplerCube = Kee[int](4)
  SamplerCubeArray = Kee[int](5)
  SamplerBuffer = Kee[int](6)


class QSSGRenderTextureCoordOp(CuteNum, scoped=True):
  """
  The enum 'QSSGRenderTextureCoordOp' of Qt, with the 4 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  Unknown = Kee[int](0)
  ClampToEdge = Kee[int](1)
  MirroredRepeat = Kee[int](2)
  Repeat = Kee[int](3)


class QSSGRenderTextureCubeFace(CuteNum, scoped=True):
  """
  The enum 'QSSGRenderTextureCubeFace' of Qt, with the 6 names Qt gives in
  it. C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  PosX = Kee[int](0)
  NegX = Kee[int](1)
  PosY = Kee[int](2)
  NegY = Kee[int](3)
  PosZ = Kee[int](4)
  NegZ = Kee[int](5)


class QSSGRenderTextureFilterOp(CuteNum, scoped=True):
  """
  The enum 'QSSGRenderTextureFilterOp' of Qt, with the 3 names Qt gives in
  it. C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  NULL = Kee[int](0)
  Nearest = Kee[int](1)
  Linear = Kee[int](2)


class QSSGRenderTextureTypeValue(CuteNum, scoped=True):
  """
  The enum 'QSSGRenderTextureTypeValue' of Qt, with the 9 names Qt gives in
  it. C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  Unknown = Kee[int](0)
  Diffuse = Kee[int](1)
  Specular = Kee[int](2)
  Environment = Kee[int](3)
  Bump = Kee[int](4)
  Normal = Kee[int](5)
  Emissive = Kee[int](6)
  Anisotropy = Kee[int](7)
  Translucent = Kee[int](8)


class QSSGRenderWinding(CuteNum, scoped=True):
  """
  The enum 'QSSGRenderWinding' of Qt, with the 2 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Clockwise = Kee[int](1)
  CounterClockwise = Kee[int](2)


class QSSGResourceId(CuteNum, scoped=True):
  """
  The enum 'QSSGResourceId' of Qt, with the 1 names Qt gives in it. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  Invalid = Kee[int](0)
