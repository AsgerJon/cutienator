"""
QRhiShaderResourceBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiShaderResourceBinding in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QRhiBuffer, QRhiSampler, QRhiTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple


class QRhiShaderResourceBinding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiShaderResourceBinding: one thing the shaders
  of a pipeline read or write, at one binding point: a buffer of
  numbers (a uniform buffer), a texture with its sampler, an image or a
  buffer a compute shader loads and stores.
  'QRhiShaderResourceBindings.setBindings' takes a list of them.

  A program makes one with the function named for what is bound, as in
  C++: 'QRhiShaderResourceBinding.uniformBuffer(0, StageFlag.VertexStage,
  buffer)'. 'QRhiShaderResourceBinding()' binds nothing. C++ hands one
  around as a copy, so every C++ object behind a cute one is Python's
  own: it is removed, by the ritual named in '__delete_ritual__', when
  the cute object goes.

  What exists
  -----------

  'uniformBuffer', 'uniformBufferWithDynamicOffset', 'sampledTexture',
  'sampledTextures', 'texture', 'textures', 'sampler', 'imageLoad',
  'imageStore', 'imageLoadStore', 'bufferLoad', 'bufferStore',
  'bufferLoadStore', 'serializeLayoutDescription',
  'isLayoutCompatible', '__eq__' and '__ne__', the number
  'LAYOUT_DESC_ENTRIES_PER_BINDING', and the enumerating classes 'Type'
  and 'StageFlag'. It can be made from Python, in 2 ways; see
  '__init__'.

  What to expect
  --------------

  - Each of the functions named for what is bound takes first 'binding',
    the number the shaders have for the binding point, and 'stage', the
    stages whose shaders see it; then the buffer, texture or sampler,
    passed on as the address of its C++ object, which the binding does
    not keep alive: once the program has removed it, the bindings it is
    in are refused, with 'RuntimeError', where Qt would read it. Each
    gives a new cute QRhiShaderResourceBinding, which Python owns.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++; None in the place of a buffer, texture or sampler
    is refused too.
  - 'sampledTextures' and 'textures', for an array in a shader, as
    GLSL's 'uniform sampler2D maps[8]', take a list of Python where C++
    takes a number and the address of an array: 'sampledTextures' a
    list of pairs '(texture, sampler)', which stand for Qt's struct
    'QRhiShaderResourceBinding::TextureAndSampler', and 'textures' a
    list of textures. Qt takes from 1 to 16 elements, one for each
    element of the shader's array; any other number is refused with
    'ValueError'.
  - 'serializeLayoutDescription' takes a list of Python of bindings,
    where C++ takes the addresses of the first of a row of them and of
    the end of the row, and something to write to. It gives the numbers
    as a new QList['quint32']: four for each binding, as
    'LAYOUT_DESC_ENTRIES_PER_BINDING' says.

  What is left out, and why
  -------------------------

  - What a binding holds cannot be read back: Qt keeps it in a struct
    behind a function it marks internal.
  """

  class Type(CuteNum):
    """
    The enum 'QRhiShaderResourceBinding::Type' of Qt, with the 10 names
    Qt gives in it.
    """

    UniformBuffer = Kee[int](0)
    SampledTexture = Kee[int](1)
    Texture = Kee[int](2)
    Sampler = Kee[int](3)
    ImageLoad = Kee[int](4)
    ImageStore = Kee[int](5)
    ImageLoadStore = Kee[int](6)
    BufferLoad = Kee[int](7)
    BufferStore = Kee[int](8)
    BufferLoadStore = Kee[int](9)

  class StageFlag(CuteFlags):
    """
    The flags enum 'QRhiShaderResourceBinding::StageFlag' of Qt, with
    the 6 names Qt gives in it. Qt names the type of its combinations
    'QRhiShaderResourceBinding::StageFlags'.
    """

    VertexStage = 0x1
    TessellationControlStage = 0x2
    TessellationEvaluationStage = 0x4
    GeometryStage = 0x8
    FragmentStage = 0x10
    ComputeStage = 0x20

  StageFlags = StageFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _made(
      ritual: str, binding: int, stage: StageFlags, *args: Any,
      pieces: Tuple[Any, ...] = ()) -> QRhiShaderResourceBinding:
    """
    Gives the new cute binding around the one a ritual of Qt's functions
    named for what is bound made, which Python owns. A buffer, a texture or a
    sampler among 'args' is handed over by its address. The binding holds the
    cute object of each, and of those of 'pieces', whose addresses are in an
    array: Qt reads them as the shaders run, and does not look whether they
    are there; see 'CuteMixin._lookAtHanded'.
    """
    cute = [one for one in args if isinstance(one, CuteMixin)]
    address = Rituals.callFrom(
        'QtGui', ritual, binding, CuteMixin._namedNumber('stage', stage),
        *(CuteMixin._addressOf(one) if isinstance(one, CuteMixin) else one
          for one in args))
    made = QRhiShaderResourceBinding._cuteOwning(address)
    made._noteHanded(pieces=(*cute, *pieces))
    return made

  @staticmethod
  def _arrayCount(name: str, count: int) -> int:
    """Gives 'count' back where Qt takes an array of that many textures,
    from 1 to 16, and raises 'ValueError' for any other number: Qt
    copies them into an array of 16, and does not look."""
    if 1 <= count <= 16:
      return count
    infoSpec = """QRhiShaderResourceBinding.%s takes from 1 to 16
    elements, one for each element of the shader's array, and was
    handed %d."""
    raise ValueError(' '.join((infoSpec % (name, count)).split()))

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer)
  def uniformBuffer(
      binding: int,
      stage: StageFlags,
      buf: QRhiBuffer,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::uniformBuffer(int binding, StageFlags
    stage, QRhiBuffer *buf)': the whole of a buffer of the usage
    'UniformBuffer', which the shaders read as a uniform block."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::uniformBuffer(int binding, StageFlags
    #      stage, QRhiBuffer *buf)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_uniform_buffer', binding, stage, buf)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer, int, int)
  def uniformBuffer(
      binding: int,
      stage: StageFlags,
      buf: QRhiBuffer,
      offset: int,
      size: int,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::uniformBuffer(int binding, StageFlags
    stage, QRhiBuffer *buf, quint32 offset, quint32 size)': 'size' bytes
    of a uniform buffer from 'offset' on."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::uniformBuffer(int binding, StageFlags
    #      stage, QRhiBuffer *buf, quint32 offset, quint32 size)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_uniform_buffer_range', binding, stage, buf,
        offset, size)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer, int)
  def uniformBufferWithDynamicOffset(
      binding: int,
      stage: StageFlags,
      buf: QRhiBuffer,
      size: int,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::uniformBufferWithDynamicOffset(int
    binding, StageFlags stage, QRhiBuffer *buf, quint32 size)': 'size'
    bytes of a uniform buffer from an offset each draw says anew, in
    'QRhiCommandBuffer.setShaderResources'."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::uniformBufferWithDynamicOffset(int
    #      binding, StageFlags stage, QRhiBuffer *buf, quint32 size)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_uniform_buffer_dynamic', binding, stage,
        buf, size)

  @staticmethod
  @overload(int, StageFlags, QRhiTexture, QRhiSampler)
  def sampledTexture(
      binding: int,
      stage: StageFlags,
      tex: QRhiTexture,
      sampler: QRhiSampler,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::sampledTexture(int binding, StageFlags
    stage, QRhiTexture *tex, QRhiSampler *sampler)': a texture with the
    sampler it is read by, which the shaders see as one, as GLSL's
    'sampler2D'."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::sampledTexture(int binding,
    #      StageFlags stage, QRhiTexture *tex, QRhiSampler *sampler)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_sampled_texture', binding, stage, tex,
        sampler)

  @staticmethod
  @overload(int, StageFlags, list)
  def sampledTextures(
      binding: int,
      stage: StageFlags,
      texSamplers: List[Tuple[QRhiTexture, QRhiSampler]],
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::sampledTextures(int binding, StageFlags
    stage, int count, const TextureAndSampler *texSamplers)': an array
    of textures, each with the sampler it is read by, which the shaders
    see as one array, as GLSL's 'uniform sampler2D maps[8]'.

    Parameters
    ----------

    texSamplers : List[Tuple[QRhiTexture, QRhiSampler]]
      A list of Python of pairs, a texture and its sampler, one pair for
      each element of the shader's array: from 1 to 16. Each is passed
      on as the address of its C++ object, which the binding does not
      keep alive.

    Raises
    ------

    TypeException
      An element is no pair of a QRhiTexture and a QRhiSampler. Nothing
      reaches C++ then.

    ValueError
      The list is empty or has more than 16 pairs.
    """
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::sampledTextures(int binding,
    #      StageFlags stage, int count, const TextureAndSampler
    #      *texSamplers)
    textures, samplers = [], []
    for pair in texSamplers:
      if not isinstance(pair, (tuple, list)) or len(pair) != 2:
        raise TypeException('pair', pair, tuple)
      tex, sampler = pair
      if not isinstance(tex, QRhiTexture):
        raise TypeException('tex', tex, QRhiTexture)
      if not isinstance(sampler, QRhiSampler):
        raise TypeException('sampler', sampler, QRhiSampler)
      textures.append(CuteMixin._addressOf(tex))
      samplers.append(CuteMixin._addressOf(sampler))
    count = QRhiShaderResourceBinding._arrayCount(
        'sampledTextures', len(textures))
    #  Held by a name until the ritual has run: Qt copies both arrays
    #  before it returns.
    textureArray = (ctypes.c_void_p * count)(*textures)
    samplerArray = (ctypes.c_void_p * count)(*samplers)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_sampled_textures', binding, stage, count,
        ctypes.addressof(textureArray), ctypes.addressof(samplerArray),
        pieces=(*(one for pair in texSamplers for one in pair),))

  @staticmethod
  @overload(int, StageFlags, QRhiTexture)
  def texture(
      binding: int,
      stage: StageFlags,
      tex: QRhiTexture,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::texture(int binding, StageFlags stage,
    QRhiTexture *tex)': a texture without a sampler, for shaders that
    have the two apart."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::texture(int binding, StageFlags stage,
    #      QRhiTexture *tex)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_texture', binding, stage, tex)

  @staticmethod
  @overload(int, StageFlags, list)
  def textures(
      binding: int,
      stage: StageFlags,
      tex: List[QRhiTexture],
  ) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::textures(int binding, StageFlags stage,
    int count, QRhiTexture **tex)': an array of textures without
    samplers, for shaders that have the two apart.

    Parameters
    ----------

    tex : List[QRhiTexture]
      A list of Python of textures, one for each element of the
      shader's array: from 1 to 16. Each is passed on as the address of
      its C++ object, which the binding does not keep alive.

    Raises
    ------

    TypeException
      An element is no QRhiTexture. Nothing reaches C++ then.

    ValueError
      The list is empty or has more than 16 textures.
    """
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::textures(int binding, StageFlags
    #      stage, int count, QRhiTexture **tex)
    addresses = []
    for item in tex:
      if not isinstance(item, QRhiTexture):
        raise TypeException('tex', item, QRhiTexture)
      addresses.append(CuteMixin._addressOf(item))
    count = QRhiShaderResourceBinding._arrayCount(
        'textures', len(addresses))
    #  Held by a name until the ritual has run: Qt copies the array
    #  before it returns.
    held = (ctypes.c_void_p * count)(*addresses)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_textures', binding, stage, count,
        ctypes.addressof(held), pieces=(*tex,))

  @staticmethod
  @overload(int, StageFlags, QRhiSampler)
  def sampler(
      binding: int,
      stage: StageFlags,
      sampler: QRhiSampler,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::sampler(int binding, StageFlags stage,
    QRhiSampler *sampler)': a sampler without a texture, for shaders
    that have the two apart."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::sampler(int binding, StageFlags stage,
    #      QRhiSampler *sampler)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_sampler', binding, stage, sampler)

  @staticmethod
  @overload(int, StageFlags, QRhiTexture, int)
  def imageLoad(
      binding: int,
      stage: StageFlags,
      tex: QRhiTexture,
      level: int,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::imageLoad(int binding, StageFlags stage,
    QRhiTexture *tex, int level)': one level of a texture as an image
    the shaders read pixel by pixel."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::imageLoad(int binding, StageFlags
    #      stage, QRhiTexture *tex, int level)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_image_load', binding, stage, tex, level)

  @staticmethod
  @overload(int, StageFlags, QRhiTexture, int)
  def imageStore(
      binding: int,
      stage: StageFlags,
      tex: QRhiTexture,
      level: int,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::imageStore(int binding, StageFlags stage,
    QRhiTexture *tex, int level)': one level of a texture as an image
    the shaders write pixel by pixel."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::imageStore(int binding, StageFlags
    #      stage, QRhiTexture *tex, int level)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_image_store', binding, stage, tex, level)

  @staticmethod
  @overload(int, StageFlags, QRhiTexture, int)
  def imageLoadStore(
      binding: int,
      stage: StageFlags,
      tex: QRhiTexture,
      level: int,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::imageLoadStore(int binding, StageFlags
    stage, QRhiTexture *tex, int level)': one level of a texture as an
    image the shaders read and write pixel by pixel."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::imageLoadStore(int binding,
    #      StageFlags stage, QRhiTexture *tex, int level)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_image_load_store', binding, stage, tex,
        level)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer)
  def bufferLoad(
      binding: int,
      stage: StageFlags,
      buf: QRhiBuffer,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::bufferLoad(int binding, StageFlags stage,
    QRhiBuffer *buf)': the whole of a buffer of the usage
    'StorageBuffer', which the shaders read."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::bufferLoad(int binding, StageFlags
    #      stage, QRhiBuffer *buf)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_buffer_load', binding, stage, buf)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer, int, int)
  def bufferLoad(
      binding: int,
      stage: StageFlags,
      buf: QRhiBuffer,
      offset: int,
      size: int,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::bufferLoad(int binding, StageFlags stage,
    QRhiBuffer *buf, quint32 offset, quint32 size)': 'size' bytes of a
    storage buffer from 'offset' on, which the shaders read."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::bufferLoad(int binding, StageFlags
    #      stage, QRhiBuffer *buf, quint32 offset, quint32 size)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_buffer_load_range', binding, stage, buf,
        offset, size)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer)
  def bufferStore(
      binding: int,
      stage: StageFlags,
      buf: QRhiBuffer,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::bufferStore(int binding, StageFlags stage,
    QRhiBuffer *buf)': the whole of a storage buffer, which the shaders
    write."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::bufferStore(int binding, StageFlags
    #      stage, QRhiBuffer *buf)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_buffer_store', binding, stage, buf)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer, int, int)
  def bufferStore(
      binding: int,
      stage: StageFlags,
      buf: QRhiBuffer,
      offset: int,
      size: int,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::bufferStore(int binding, StageFlags stage,
    QRhiBuffer *buf, quint32 offset, quint32 size)': 'size' bytes of a
    storage buffer from 'offset' on, which the shaders write."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::bufferStore(int binding, StageFlags
    #      stage, QRhiBuffer *buf, quint32 offset, quint32 size)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_buffer_store_range', binding, stage, buf,
        offset, size)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer)
  def bufferLoadStore(
      binding: int,
      stage: StageFlags,
      buf: QRhiBuffer,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::bufferLoadStore(int binding, StageFlags
    stage, QRhiBuffer *buf)': the whole of a storage buffer, which the
    shaders read and write."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::bufferLoadStore(int binding,
    #      StageFlags stage, QRhiBuffer *buf)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_buffer_load_store', binding, stage, buf)

  @staticmethod
  @overload(int, StageFlags, QRhiBuffer, int, int)
  def bufferLoadStore(
      binding: int,
      stage: StageFlags,
      buf: QRhiBuffer,
      offset: int,
      size: int,
  ) -> QRhiShaderResourceBinding:
    """Calls Qt's 'static QRhiShaderResourceBinding
    QRhiShaderResourceBinding::bufferLoadStore(int binding, StageFlags
    stage, QRhiBuffer *buf, quint32 offset, quint32 size)': 'size' bytes
    of a storage buffer from 'offset' on, which the shaders read and
    write."""
    #  static QRhiShaderResourceBinding
    #      QRhiShaderResourceBinding::bufferLoadStore(int binding,
    #      StageFlags stage, QRhiBuffer *buf, quint32 offset, quint32 size)
    return QRhiShaderResourceBinding._made(
        'ritual_cute_rhi_binding_buffer_load_store_range', binding, stage,
        buf, offset, size)

  @staticmethod
  @overload(list)
  def serializeLayoutDescription(
      bindings: List[QRhiShaderResourceBinding],
  ) -> QList['quint32']:
    """
    Calls Qt's 'template<typename Output> static void
    QRhiShaderResourceBinding::serializeLayoutDescription(const
    QRhiShaderResourceBinding *first, const QRhiShaderResourceBinding
    *last, Output dst)': the numbers that describe the layout of a list
    of bindings, four for each: its binding point, its stages, its type
    and the size of its array. Two lists give the same numbers exactly
    when each binding of one is layout compatible with the binding at
    its place in the other.
    'QRhiShaderResourceBindings.serializedLayoutDescription' gives the
    same numbers for an object made with these bindings.

    Parameters
    ----------

    bindings : List[QRhiShaderResourceBinding]
      A list of Python, where C++ takes the addresses of the first of a
      row of bindings and of the end of the row. Qt reads a copy of
      each element, which stays Python's own.

    Returns
    -------

    QList['quint32']
      A new cute list of the numbers, where C++ takes something to
      write them to. Python owns it.

    Raises
    ------

    TypeException
      An element is no QRhiShaderResourceBinding. Nothing reaches C++
      then.
    """
    #  template<typename Output> static void
    #      QRhiShaderResourceBinding::serializeLayoutDescription(const
    #      QRhiShaderResourceBinding *first, const
    #      QRhiShaderResourceBinding *last, Output dst)
    addresses = []
    for item in bindings:
      if not isinstance(item, QRhiShaderResourceBinding):
        raise TypeException('binding', item, QRhiShaderResourceBinding)
      addresses.append(CuteMixin._valueOf(item, 'QRhiShaderResourceBinding'))
    #  Held by a name until the ritual has run.
    held = (ctypes.c_void_p * len(addresses))(*addresses)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_binding_serialize_layout_description',
        ctypes.addressof(held), len(held))
    return QList['quint32']._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiShaderResourceBinding'

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_binding_drop'

  #  Qt's 'static constexpr int
  #  QRhiShaderResourceBinding::LAYOUT_DESC_ENTRIES_PER_BINDING': how
  #  many numbers 'serializeLayoutDescription' gives for one binding.
  LAYOUT_DESC_ENTRIES_PER_BINDING = 4

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiShaderResourceBinding:
    """
    Gives a new QRhiShaderResourceBinding made by C++'s copy constructor: a
    C++ object of its own, which Python owns, holding what this one holds.
    """
    return QRhiShaderResourceBinding(self)

  def __deepcopy__(self, memo: dict) -> QRhiShaderResourceBinding:
    """As '__copy__': C++ copies a QRhiShaderResourceBinding whole."""
    return QRhiShaderResourceBinding(self)

  @overload(THIS)
  def __eq__(self, rhs: QRhiShaderResourceBinding) -> bool:
    """
    Calls Qt's 'bool operator==(const QRhiShaderResourceBinding &a, const
    QRhiShaderResourceBinding &b)': whether both bind the same thing at the
    same binding point for the same stages.
    """
    #  bool operator==(const QRhiShaderResourceBinding &a, const
    #      QRhiShaderResourceBinding &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_binding_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QRhiShaderResourceBinding) -> bool:
    """
    Calls Qt's 'bool operator!=(const QRhiShaderResourceBinding &a, const
    QRhiShaderResourceBinding &b)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QRhiShaderResourceBinding &a, const
    #      QRhiShaderResourceBinding &b)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_binding_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiShaderResourceBinding::QRhiShaderResourceBinding()', which is
    called at the first use: a binding of nothing.
    """
    #  QRhiShaderResourceBinding::QRhiShaderResourceBinding()
    self._noteCreation(QRhiShaderResourceBinding, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_binding_new',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiShaderResourceBinding) -> None:
    """
    Calls C++'s copy constructor of QRhiShaderResourceBinding at once, as
    C++ does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiShaderResourceBinding
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QRhiShaderResourceBinding::QRhiShaderResourceBinding(const
    #      QRhiShaderResourceBinding &other)
    self._noteCreation(QRhiShaderResourceBinding, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_binding_copy', self._valueOf(other),
    ))
    self._getUglySide()
    self.__handed_in__ = other.__handed_in__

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

  @overload(THIS)
  def isLayoutCompatible(self, other: QRhiShaderResourceBinding) -> bool:
    """
    Calls Qt's 'bool QRhiShaderResourceBinding::isLayoutCompatible(const
    QRhiShaderResourceBinding &other) const': whether both are of the
    same type at the same binding point for the same stages, whatever
    buffer or texture each names.

    Parameters
    ----------

    other : QRhiShaderResourceBinding
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  bool QRhiShaderResourceBinding::isLayoutCompatible(const
    #      QRhiShaderResourceBinding &other) const
    return self.uglySide.call(
        'ritual_cute_rhi_binding_is_layout_compatible',
        self._valueOf(other))
