"""
QSSGRenderGraphObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGRenderGraphObject in
#  'ssg/qssgrendergraphobject.h', a folder of headers ClassGenerator writes
#  no class file for.
from __future__ import annotations

from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteMixin, CuteNum, MetaCute


class QSSGRenderGraphObject(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderGraphObject: what Qt Quick 3D draws for an
  object of a 3D scene. Qt makes one for each object, and hands it to
  'updateSpatialNode' of that object as it brings the scene up to date.

  An eldritch class: a program cannot make one. It makes a
  QSSGRenderExtension, which is built on this class, to draw into the scene
  itself.

  What exists
  -----------

  'type', 'flags', 'hasGraphicsResources', and nine functions called on the
  class that say what an object of a type is: 'isNodeType', 'isLight',
  'isCamera', 'isMaterial', 'isTexture', 'isRenderable', 'isResource',
  'isExtension', 'isUserType'.

  What is left out
  ----------------

  'profilingId', a number Qt's own profiler of QML gives the object, which
  Qt declares only where it is built with that profiler.
  """

  class BaseType(CuteNum):
    """
    The enum 'QSSGRenderGraphObject::BaseType' of Qt, with the 9 names Qt
    gives in it: the sorts of object a 3D scene is made of. Each is one bit
    of the numbers of 'Type'.
    """

    Node = Kee[int](0x1000)
    Light = Kee[int](0x2000)
    Camera = Kee[int](0x4000)
    Renderable = Kee[int](0x8000)
    Resource = Kee[int](0x10000)
    Material = Kee[int](0x20000)
    Texture = Kee[int](0x40000)
    Extension = Kee[int](0x80000)
    User = Kee[int](0x80000000)

  class Type(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderGraphObject::Type' of Qt, with the 38 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them. A type of the program is a member without a
    name; see 'QSSGRenderExtension.__init__'.
    """

    Unknown = Kee[int](0)
    Node = Kee[int](0x1000)
    Root = Kee[int](0x1001)
    Layer = Kee[int](0x1002)
    Joint = Kee[int](0x1003)
    Skeleton = Kee[int](0x1004)
    ImportScene = Kee[int](0x1005)
    ReflectionProbe = Kee[int](0x1006)
    SceneRoot = Kee[int](0x1007)
    DirectionalLight = Kee[int](0x3000)
    PointLight = Kee[int](0x3001)
    SpotLight = Kee[int](0x3002)
    OrthographicCamera = Kee[int](0x5000)
    PerspectiveCamera = Kee[int](0x5001)
    CustomFrustumCamera = Kee[int](0x5002)
    CustomCamera = Kee[int](0x5003)
    Model = Kee[int](0x9000)
    Item2D = Kee[int](0x9001)
    Particles = Kee[int](0x9002)
    SceneEnvironment = Kee[int](0x10000)
    Effect = Kee[int](0x10001)
    Geometry = Kee[int](0x10002)
    TextureData = Kee[int](0x10003)
    MorphTarget = Kee[int](0x10004)
    ModelInstance = Kee[int](0x10005)
    ModelBlendParticle = Kee[int](0x10006)
    ResourceLoader = Kee[int](0x10007)
    RenderPass = Kee[int](0x10008)
    SkyMaterial = Kee[int](0x10009)
    DefaultMaterial = Kee[int](0x30000)
    PrincipledMaterial = Kee[int](0x30001)
    CustomMaterial = Kee[int](0x30002)
    SpecularGlossyMaterial = Kee[int](0x30003)
    Skin = Kee[int](0x30004)
    Image2D = Kee[int](0x50000)
    ImageCube = Kee[int](0x50001)
    RenderExtension = Kee[int](0x80000)
    TextureProvider = Kee[int](0x80001)

  class Flags(CuteFlags, number='unsigned int', scoped=True):
    """
    The enum 'QSSGRenderGraphObject::Flags' of Qt, with the 2 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    HasGraphicsResources = 0x1
    InternallyReserved = 0xffff0000

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(Type)
  def isNodeType(type: Type) -> bool:
    """Qt's 'bool QSSGRenderGraphObject::isNodeType(Type type)': whether an
    object of the type has a place in the scene, as a model has."""
    return True if type.value & 0x1000 else False

  @staticmethod
  @overload(Type)
  def isLight(type: Type) -> bool:
    """Qt's 'bool QSSGRenderGraphObject::isLight(Type type)'."""
    return True if type.value & 0x2000 else False

  @staticmethod
  @overload(Type)
  def isCamera(type: Type) -> bool:
    """Qt's 'bool QSSGRenderGraphObject::isCamera(Type type)'."""
    return True if type.value & 0x4000 else False

  @staticmethod
  @overload(Type)
  def isMaterial(type: Type) -> bool:
    """Qt's 'bool QSSGRenderGraphObject::isMaterial(Type type)'."""
    return True if type.value & 0x20000 else False

  @staticmethod
  @overload(Type)
  def isTexture(type: Type) -> bool:
    """Qt's 'bool QSSGRenderGraphObject::isTexture(Type type)'."""
    return True if type.value & 0x40000 else False

  @staticmethod
  @overload(Type)
  def isRenderable(type: Type) -> bool:
    """Qt's 'bool QSSGRenderGraphObject::isRenderable(Type type)': whether
    an object of the type is drawn itself, as a model is."""
    return True if type.value & 0x8000 else False

  @staticmethod
  @overload(Type)
  def isResource(type: Type) -> bool:
    """Qt's 'bool QSSGRenderGraphObject::isResource(Type type)': whether an
    object of the type is what others are drawn with, as a material is."""
    return True if type.value & 0x10000 else False

  @staticmethod
  @overload(Type)
  def isExtension(type: Type) -> bool:
    """Qt's 'bool QSSGRenderGraphObject::isExtension(Type type)'."""
    return True if type.value & 0x80000 else False

  @staticmethod
  @overload(Type)
  def isUserType(type: Type) -> bool:
    """Qt's 'bool QSSGRenderGraphObject::isUserType(Type type)': whether the
    type is one of a program."""
    return True if type.value & 0x80000000 else False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderGraphObject'

  #  A program may use a QSSGRenderGraphObject and may not make one: Qt
  #  declares its constructors protected. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  type = Field()
  flags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'const Type QSSGRenderGraphObject::type'. A type
    of a program is a member without a name.
    """
    #  reads the data member const Type QSSGRenderGraphObject::type
    return QSSGRenderGraphObject.Type(
        self.uglySide.call('ritual_cute_render_graph_object_type'))

  @flags.GET
  def _getFlags(self) -> Flags:
    """Reads Qt's data member 'FlagT QSSGRenderGraphObject::flags'."""
    #  reads the data member FlagT QSSGRenderGraphObject::flags
    return QSSGRenderGraphObject.Flags(
        self.uglySide.call('ritual_cute_render_graph_object_flags'))

  def hasGraphicsResources(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderGraphObject::hasGraphicsResources() const':
    whether Qt removes the object only after a frame, on the thread it draws
    on, so that what the object draws with can go with it.
    """
    #  bool QSSGRenderGraphObject::hasGraphicsResources() const
    return self.uglySide.call(
        'ritual_cute_render_graph_object_has_graphics_resources')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flags.SET
  def _setFlags(self, value: Flags) -> None:
    """
    Writes Qt's data member 'FlagT QSSGRenderGraphObject::flags'.

    Raises
    ------

    TypeException
      What is given is no 'Flags'.

    ValueError
      The value changes a flag Qt keeps to itself, those of
      'Flags.InternallyReserved', or takes 'Flags.HasGraphicsResources'
      away: Qt would remove the object while it is drawn with.
    """
    Flags = QSSGRenderGraphObject.Flags
    if not isinstance(value, Flags):
      raise TypeException('flags', value, Flags)
    before = self._getFlags()
    changed = before.value ^ value.value
    lost = before.value & ~value.value
    if changed & 0xffff0000 or lost & Flags.HasGraphicsResources.value:
      infoSpec = """The flags of a QSSGRenderGraphObject cannot go from %s
      to %s: 'InternallyReserved' names flags Qt keeps to itself, and
      'HasGraphicsResources' stays once it is set."""
      raise ValueError(' '.join((infoSpec % (before, value)).split()))
    #  writes the data member FlagT QSSGRenderGraphObject::flags
    self.uglySide.call(
        'ritual_cute_render_graph_object_set_flags', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
