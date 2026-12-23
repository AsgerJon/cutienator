"""
QRhiComputePipeline binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiComputePipeline in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteFlags, WAIT
from . import QRhiResource, QRhiShaderStage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The cute class this file names and is not built on. It is brought in by
#  the program that uses it, and a signature naming it waits until then; see
#  'WAIT'.
QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QRhiComputePipeline(QRhiResource):
  """
  The cute side of Qt's QRhiComputePipeline: a compute shader, which has the
  graphics card calculate and draws nothing, with the buffers and textures
  it reads and writes. 'QRhiCommandBuffer.setComputePipeline' says which one
  the 'dispatch' that follows runs.

  It is built on the cute 'QRhiResource', as Qt's QRhiComputePipeline is
  built on Qt's QRhiResource, and has everything that class has.

  An eldritch class: a program cannot make one by calling the class. Qt
  makes them, by 'QRhi.newComputePipeline()'. Python never removes the C++
  object by itself; see 'QRhiResource'.

  What exists
  -----------

  'flags', 'setFlags', 'shaderStage', 'setShaderStage',
  'shaderResourceBindings', 'setShaderResourceBindings' and 'create', and
  the enumerating class 'Flag'. Every function Qt's QRhiComputePipeline has
  is here.

  How a program calculates on the graphics card
  ---------------------------------------------

  Once, with 'rhi' a QRhi that answers True to
  'rhi.isFeatureSupported(QRhi.Feature.Compute)', and 'shader' a QShader of
  a compute shader that doubles 16 numbers of 4 bytes each, 4 at a time:

    numbers = rhi.newBuffer(
        QRhiBuffer.Type.Static, QRhiBuffer.UsageFlag.StorageBuffer, 64)
    numbers.create()
    bindings = rhi.newShaderResourceBindings()
    bindings.setBindings([QRhiShaderResourceBinding.bufferLoadStore(
        0, QRhiShaderResourceBinding.StageFlag.ComputeStage, numbers)])
    bindings.create()
    pipeline = rhi.newComputePipeline()
    pipeline.setShaderStage(
        QRhiShaderStage(QRhiShaderStage.Type.Compute, shader))
    pipeline.setShaderResourceBindings(bindings)
    pipeline.create()

  Then, as often as it wants, here with no window at all:

    before = rhi.nextResourceUpdateBatch()
    before.uploadStaticBuffer(numbers, bytes(range(64)))
    after = rhi.nextResourceUpdateBatch()
    result = QRhiReadbackResult()
    after.readBackBuffer(numbers, 0, 64, result)
    answer, cb = rhi.beginOffscreenFrame()
    cb.beginComputePass(before)
    cb.setComputePipeline(pipeline)
    cb.setShaderResources()
    cb.dispatch(4, 1, 1)
    cb.endComputePass(after)
    rhi.endOffscreenFrame()
    rhi.finish()
    doubled = bytes(result.data.data())

  What to expect
  --------------

  - 'create()' needs both the shader and the bindings, and the bindings
    'create()'d before. It refuses to go on without either, with
    'ValueError': not every backend of Qt looks, and the program ends.
  - The Null backend takes every call and calculates nothing: the buffer
    above comes back as it went.
  - Qt's tool 'qsb' bakes the shader, of a file ending in '.comp', and has
    to be told a form of OpenGL that has compute shaders, as
    'qsb --glsl "310 es,430" --hlsl 50 --msl 12 -o double.qsb double.comp'.
  - The order in a pass is as above: 'setComputePipeline' comes before
    'setShaderResources' and 'dispatch'. Where 'setShaderResources()' with
    nothing handed to it comes first, the program ends, as in C++.
  - The pipeline holds the address of its bindings and does not keep them
    alive. As in C++, the program removes the pipeline before them, each
    with 'deleteLater()', and running it after they went ends the program.
  - What is set after 'create()' has no effect until the next 'create()'.
  """

  class Flag(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QRhiComputePipeline::Flag' of Qt, with the 1 name Qt
    gives in it. Qt names the type of its combinations
    'QRhiComputePipeline::Flags'.
    """

    CompileShadersWithDebugInfo = 0x1

  Flags = Flag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiComputePipeline'

  #  A program may use a QRhiComputePipeline and may not make one: Qt's QRhi
  #  alone makes them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QRhiComputePipeline::flags() const'.

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QRhiComputePipeline::flags() const
    return QRhiComputePipeline.Flags(self.uglySide.call(
        'ritual_cute_rhi_compute_pipeline_flags',
    ))

  def shaderStage(self) -> QRhiShaderStage:
    """
    Calls Qt's 'QRhiShaderStage QRhiComputePipeline::shaderStage() const'.

    Returns
    -------

    QRhiShaderStage
      A new cute QRhiShaderStage around the copy Qt gave back. Python owns
      it: changing it changes nothing in the pipeline until it is handed to
      'setShaderStage'.
    """
    #  QRhiShaderStage QRhiComputePipeline::shaderStage() const
    address = self.uglySide.call(
        'ritual_cute_rhi_compute_pipeline_shader_stage')
    return QRhiShaderStage._cuteOwning(address)

  def shaderResourceBindings(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Calls Qt's 'QRhiShaderResourceBindings
    *QRhiComputePipeline::shaderResourceBindings() const'.

    Returns
    -------

    Optional[QRhiShaderResourceBindings]
      The cute QRhiShaderResourceBindings standing for the object the
      pipeline was given, or None.
    """
    #  QRhiShaderResourceBindings
    #      *QRhiComputePipeline::shaderResourceBindings() const
    address = self.uglySide.call(
        'ritual_cute_rhi_compute_pipeline_shader_resource_bindings')
    from . import QRhiShaderResourceBindings
    return self._giveHanded(
        'shaderResourceBindings', QRhiShaderResourceBindings, address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Flags)
  def setFlags(self, f: Flags) -> None:
    """Calls Qt's 'void QRhiComputePipeline::setFlags(Flags f)'."""
    #  void QRhiComputePipeline::setFlags(Flags f)
    self.uglySide.call(
        'ritual_cute_rhi_compute_pipeline_set_flags',
        self._namedNumber('f', f))

  @overload(QRhiShaderStage)
  def setShaderStage(self, stage: QRhiShaderStage) -> None:
    """
    Calls Qt's 'void QRhiComputePipeline::setShaderStage(const
    QRhiShaderStage &stage)': the shader that calculates. Its type has to be
    'QRhiShaderStage.Type.Compute' by the time of 'create()'.

    Parameters
    ----------

    stage : QRhiShaderStage
      Passed on as a value: the pipeline keeps a copy, and the C++
      QRhiShaderStage stays Python's own.
    """
    #  void QRhiComputePipeline::setShaderStage(const QRhiShaderStage
    #      &stage)
    self.uglySide.call(
        'ritual_cute_rhi_compute_pipeline_set_shader_stage',
        self._valueOf(stage))

  @overload(QRhiShaderResourceBindings)
  @overload(NoneType)
  def setShaderResourceBindings(
      self,
      srb: Optional[QRhiShaderResourceBindings],
  ) -> None:
    """
    Calls Qt's 'void QRhiComputePipeline::setShaderResourceBindings(
    QRhiShaderResourceBindings *srb)': what the shader reads and writes.
    'cb.setShaderResources()' uses them too; a pass may hand it other ones
    of the same layout.

    Parameters
    ----------

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object, which the pipeline does
      not keep alive. None is passed on as no object.
    """
    #  void QRhiComputePipeline::setShaderResourceBindings(
    #      QRhiShaderResourceBindings *srb)
    self.uglySide.call(
        'ritual_cute_rhi_compute_pipeline_set_shader_resource_bindings',
        self._addressOf(srb))
    self._noteHanded(shaderResourceBindings=srb)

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

  def create(self) -> bool:
    """
    Calls Qt's 'bool QRhiComputePipeline::create()': makes what the pipeline
    has on the graphics card, of everything it holds now. The shader and the
    bindings have to be set before, and the bindings 'create()'d.

    Returns
    -------

    bool
      Whether Qt made it. False, with Qt's warning, where the shader has no
      form the graphics API takes. The Null backend always answers True.

    Raises
    ------

    ValueError
      Where the stage is none of the type 'QRhiShaderStage.Type.Compute', as
      that of a pipeline just made, or where no bindings are set. Not every
      backend of Qt looks, and the program ends then, here or as the
      pipeline is run.

    RuntimeError
      The bindings it was handed were removed.
    """
    stage = self.shaderStage()
    if stage.type() is not QRhiShaderStage.Type.Compute:
      infoSpec = """QRhiComputePipeline.create: the pipeline has no compute
      shader, but a stage of the type '%s'. Hand 'setShaderStage' a
      'QRhiShaderStage(QRhiShaderStage.Type.Compute, shader)' before."""
      raise ValueError(' '.join((infoSpec % stage.type().name).split()))
    if self.shaderResourceBindings() is None:
      info = """QRhiComputePipeline.create: the pipeline has no bindings,
      which say what the shader reads and writes. Hand
      'setShaderResourceBindings' some before."""
      raise ValueError(' '.join(info.split()))
    #  bool QRhiComputePipeline::create()
    self._lookAtHanded()
    return self._noteMade(self.uglySide.call(
        'ritual_cute_rhi_compute_pipeline_create'))
