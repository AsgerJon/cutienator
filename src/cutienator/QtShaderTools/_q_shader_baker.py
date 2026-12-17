"""
QShaderBaker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QShaderBaker in
#  'rhi/qshaderbaker.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QShader, QShaderDescription, QShaderVersion

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Tuple

  from ..QtCore import QByteArray, QIODevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']


class QShaderBaker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QShaderBaker: it makes a QShader of the source of a
  shader while the program runs, as Qt's tool 'qsb' does before it. The
  source is written in the GLSL of Vulkan, whatever the QShader is for.

    baker = QShaderBaker()
    baker.setSourceString(b'#version 440 ...', QShader.Stage.FragmentStage)
    baker.setGeneratedShaders([
        (QShader.Source.SpirvShader, QShaderVersion(100)),
        (QShader.Source.GlslShader, QShaderVersion(330))])
    baker.setGeneratedShaderVariants([QShader.Variant.StandardShader])
    shader = baker.bake()
    if not shader.isValid():
      print(baker.errorMessage())

  A program makes one, and Python owns it: the C++ object is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes. One is
  used as often as a program likes, on the one thread it was first used on.

  What exists
  -----------

  Every function of Qt's QShaderBaker: 'setSourceFileName',
  'setSourceDevice', 'setSourceString', 'setGeneratedShaders',
  'setGeneratedShaderVariants', 'setPreamble',
  'setBatchableVertexShaderExtraInputLocation', 'setPerTargetCompilation',
  'setBreakOnShaderTranslationError', 'setTessellationMode',
  'setTessellationOutputVertexCount', 'setMultiViewCount',
  'setSpirvOptions', 'setGlslOptions', 'bake' and 'errorMessage'; and the
  enumerating classes 'SpirvOption' and 'GlslOption'.

  What to expect
  --------------

  - Both lists must be set: with no form or no variant asked for, 'bake'
    gives a QShader that is not valid, and 'errorMessage' gives '', as Qt
    counts that as no error.
  - Qt's baker writes SPIR-V, GLSL, HLSL and MSL. The other members of
    'QShader.Source' are made by the tool 'qsb' alone, and
    'setGeneratedShaders' refuses them, where Qt would go on without looking.
  - A source with '#extension GL_GOOGLE_include_directive : enable' may have
    lines as '#include "half.glsl"'. They are looked for beside the file the
    source is of, and read files of the computer: Qt advises against baking a
    source of somebody the program has no reason to trust.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.

  What is left out, and why
  -------------------------

  - Qt's 'QShaderBaker::GeneratedShader', its name for a pair of a
    'QShader.Source' and a QShaderVersion: in Python the pair is a tuple.
  - A copy: C++ cannot copy a QShaderBaker.
  """

  class SpirvOption(CuteFlags, scoped=True):
    """
    The flags enum 'QShaderBaker::SpirvOption' of Qt, with the 2 names Qt
    gives in it. Qt names the type of its combinations
    'QShaderBaker::SpirvOptions'.
    """

    GenerateFullDebugInfo = 0x1
    StripDebugAndVarInfo = 0x2

  SpirvOptions = SpirvOption

  class GlslOption(CuteFlags, scoped=True):
    """
    The flags enum 'QShaderBaker::GlslOption' of Qt, with the 1 name Qt gives
    in it. Qt names the type of its combinations 'QShaderBaker::GlslOptions'.
    """

    GlslEsFragDefaultFloatPrecisionMedium = 0x1

  GlslOptions = GlslOption

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShaderBaker'

  #  Qt's '~QShaderBaker()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ object behind a cute one, and
  #  removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_cute_shader_baker_drop'

  #  The languages Qt's baker writes, by the number of each.
  __baked_sources__ = (
      QShader.Source.SpirvShader, QShader.Source.GlslShader,
      QShader.Source.HlslShader, QShader.Source.MslShader)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def errorMessage(self) -> str:
    """
    Calls Qt's 'QString QShaderBaker::errorMessage() const': what was wrong
    the last time 'bake' ran, with the lines of the source, or '' where
    nothing was.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QShaderBaker::errorMessage() const
    return self.uglySide.call('ritual_cute_shader_baker_error_message')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setSourceFileName(self, fileName: str) -> None:
    """
    Calls Qt's 'void QShaderBaker::setSourceFileName(const QString
    &fileName)': reads the source now. The ending of the name says the stage:
    'vert', 'frag', 'tesc', 'tese', 'geom' or 'comp'; with another, Qt takes
    it for a vertex shader and warns.

    Where the file cannot be read, Qt says so in a warning alone and keeps
    the source it had.

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QShaderBaker::setSourceFileName(const QString &fileName)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_source_file_name', fileName)

  @overload(str, QShader.Stage)
  def setSourceFileName(self, fileName: str, stage: QShader.Stage) -> None:
    """
    Calls Qt's 'void QShaderBaker::setSourceFileName(const QString &fileName,
    QShader::Stage stage)': reads the source now, whatever the ending of the
    name.

    Where the file cannot be read, Qt says so in a warning alone and keeps
    the source it had.

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    stage : QShader.Stage
      Passed on as its number.
    """
    #  void QShaderBaker::setSourceFileName(const QString &fileName,
    #      QShader::Stage stage)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_source_file_name_of', fileName,
        stage.value)

  @overload(QIODevice, QShader.Stage)
  @overload(QIODevice, QShader.Stage, str)
  def setSourceDevice(
      self,
      device: QIODevice,
      stage: QShader.Stage,
      fileName: str = '',
  ) -> None:
    """
    Calls Qt's 'void QShaderBaker::setSourceDevice(QIODevice *device,
    QShader::Stage stage, const QString &fileName)': reads all there is in
    the device now, and has no use for it afterwards.

    Parameters
    ----------

    device : QIODevice
      Passed on as the address of its C++ object, which stays Python's own.
      It is opened for reading before. None is refused: Qt reads it without
      looking.

    stage : QShader.Stage
      Passed on as its number.

    fileName : str
      The file the source is of, for its '#include' lines: Qt looks for what
      they name beside that file, which has to exist. May be left out, as in
      Qt. No error shows the name, though Qt's documentation says so.
    """
    #  void QShaderBaker::setSourceDevice(QIODevice *device, QShader::Stage
    #      stage, const QString &fileName)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_source_device',
        self._lentAddressOf(device), stage.value, fileName)

  @overload(QByteArray, QShader.Stage)
  @overload(QByteArray, QShader.Stage, str)
  def setSourceString(
      self,
      sourceString: QByteArray,
      stage: QShader.Stage,
      fileName: str = '',
  ) -> None:
    """
    Calls Qt's 'void QShaderBaker::setSourceString(const QByteArray
    &sourceString, QShader::Stage stage, const QString &fileName)'.

    Parameters
    ----------

    sourceString : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. 'bytes' are taken too; a str is written 'text.encode()'.

    stage : QShader.Stage
      Passed on as its number.

    fileName : str
      The file the source is of, for its '#include' lines: Qt looks for what
      they name beside that file, which has to exist. May be left out, as in
      Qt. No error shows the name, though Qt's documentation says so.
    """
    #  void QShaderBaker::setSourceString(const QByteArray &sourceString,
    #      QShader::Stage stage, const QString &fileName)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_source_string',
        self._valueOf(sourceString), stage.value, fileName)

  @overload(list)
  def setGeneratedShaders(
      self,
      v: List[Tuple[QShader.Source, QShaderVersion]],
  ) -> None:
    """
    Calls Qt's 'void QShaderBaker::setGeneratedShaders(const
    QList<GeneratedShader> &v)': the forms 'bake' writes the shader in.

    Parameters
    ----------

    v : List[Tuple[QShader.Source, QShaderVersion]]
      A list of pairs, each a tuple of a language and its version. A number
      alone, as 330, is taken for 'QShaderVersion(330)', as in C++. Qt copies
      what they say.

    Raises
    ------

    TypeException
      Something in 'v' is no pair, or a pair holds something else.

    ValueError
      A pair does not hold two things, or names a language Qt's baker does
      not write, as 'DxbcShader': Qt would go on without looking.
    """
    Source = QShader.Source
    numbers = []
    for index, pair in enumerate(v):
      name = 'v[%d]' % index
      if not isinstance(pair, (tuple, list)):
        raise TypeException(name, pair, tuple)
      if len(pair) != 2:
        infoSpec = """'%s' holds %d things, where a language and its version
        are expected."""
        raise ValueError(' '.join((infoSpec % (name, len(pair))).split()))
      source, version = pair
      if not isinstance(source, Source):
        raise TypeException('%s[0]' % name, source, Source)
      if type(version) is int:
        version = QShaderVersion(version)
      if not isinstance(version, QShaderVersion):
        raise TypeException('%s[1]' % name, version, QShaderVersion)
      if not any(source is each for each in self.__baked_sources__):
        infoSpec = """Qt's QShaderBaker writes SPIR-V, GLSL, HLSL and MSL,
        not '%s', which '%s' asks for."""
        raise ValueError(' '.join((infoSpec % (source, name)).split()))
      numbers += (source.value, version.version(), version.flags().value)
    #  Held by a name until the ritual has run.
    held = QList[int](numbers)
    #  void QShaderBaker::setGeneratedShaders(const QList<GeneratedShader>
    #      &v)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_generated_shaders',
        self._valueOf(held))

  @overload(list)
  def setGeneratedShaderVariants(self, v: List[QShader.Variant]) -> None:
    """
    Calls Qt's 'void QShaderBaker::setGeneratedShaderVariants(const
    QList<QShader::Variant> &v)': most often '[QShader.Variant.
    StandardShader]'.

    Parameters
    ----------

    v : List[QShader.Variant]
      A list of members of 'QShader.Variant'. Qt copies it.

    Raises
    ------

    TypeException
      Something in 'v' is no member of 'QShader.Variant'.
    """
    Variant = QShader.Variant
    for index, each in enumerate(v):
      if not isinstance(each, Variant):
        raise TypeException('v[%d]' % index, each, Variant)
    #  Held by a name until the ritual has run.
    held = QList[int]([each.value for each in v])
    #  void QShaderBaker::setGeneratedShaderVariants(const
    #      QList<QShader::Variant> &v)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_generated_shader_variants',
        self._valueOf(held))

  @overload(QByteArray)
  def setPreamble(self, preamble: QByteArray) -> None:
    """
    Calls Qt's 'void QShaderBaker::setPreamble(const QByteArray &preamble)':
    lines read before the source and after its '#version', as
    b'#define SIZE 4'. The numbers of the lines in an error stay those of the
    source.

    Parameters
    ----------

    preamble : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. 'bytes' are taken too.
    """
    #  void QShaderBaker::setPreamble(const QByteArray &preamble)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_preamble', self._valueOf(preamble))

  @overload(int)
  def setBatchableVertexShaderExtraInputLocation(
      self,
      location: int,
  ) -> None:
    """
    Calls Qt's 'void QShaderBaker::
    setBatchableVertexShaderExtraInputLocation(int location)': where a
    'BatchableVertexShader' takes the input Qt adds to it; 7 where nothing is
    set.
    """
    #  void QShaderBaker::setBatchableVertexShaderExtraInputLocation(int
    #      location)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_batchable_location', location)

  @overload(bool)
  def setPerTargetCompilation(self, enable: bool) -> None:
    """
    Calls Qt's 'void QShaderBaker::setPerTargetCompilation(bool enable)': the
    source is read once for each form asked for, with 'QSHADER_GLSL',
    'QSHADER_HLSL' and their like defined for it. Off where nothing is set.
    """
    #  void QShaderBaker::setPerTargetCompilation(bool enable)
    self.uglySide.call('ritual_cute_shader_baker_set_per_target', enable)

  @overload(bool)
  def setBreakOnShaderTranslationError(self, enable: bool) -> None:
    """
    Calls Qt's 'void QShaderBaker::setBreakOnShaderTranslationError(bool
    enable)': whether 'bake' gives up where one of the forms cannot be
    written, as it does where nothing is set, or leaves that one out. Then
    the QShader is valid, and 'errorMessage' still says what was wrong.
    """
    #  void QShaderBaker::setBreakOnShaderTranslationError(bool enable)
    self.uglySide.call('ritual_cute_shader_baker_set_break_on_error', enable)

  @overload(QShaderDescription.TessellationMode)
  def setTessellationMode(
      self,
      mode: QShaderDescription.TessellationMode,
  ) -> None:
    """
    Calls Qt's 'void QShaderBaker::setTessellationMode(
    QShaderDescription::TessellationMode mode)': what MSL has to be told of a
    'TessellationControlStage'; triangles where nothing is set.
    """
    #  void QShaderBaker::setTessellationMode(
    #      QShaderDescription::TessellationMode mode)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_tessellation_mode', mode.value)

  @overload(int)
  def setTessellationOutputVertexCount(self, count: int) -> None:
    """
    Calls Qt's 'void QShaderBaker::setTessellationOutputVertexCount(int
    count)': what MSL has to be told of a 'TessellationEvaluationStage'; 3
    where nothing is set.
    """
    #  void QShaderBaker::setTessellationOutputVertexCount(int count)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_tessellation_count', count)

  @overload(int)
  def setMultiViewCount(self, count: int) -> None:
    """
    Calls Qt's 'void QShaderBaker::setMultiViewCount(int count)': how many
    views a shader drawing several at once has, where that is 2 or more.
    """
    #  void QShaderBaker::setMultiViewCount(int count)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_multi_view_count', count)

  @overload(SpirvOptions)
  def setSpirvOptions(self, options: SpirvOptions) -> None:
    """
    Calls Qt's 'void QShaderBaker::setSpirvOptions(SpirvOptions options)'.
    """
    #  void QShaderBaker::setSpirvOptions(SpirvOptions options)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_spirv_options', options.value)

  @overload(GlslOptions)
  def setGlslOptions(self, options: GlslOptions) -> None:
    """
    Calls Qt's 'void QShaderBaker::setGlslOptions(GlslOptions options)'.
    """
    #  void QShaderBaker::setGlslOptions(GlslOptions options)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_glsl_options', options.value)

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
    Notes what was given, for Qt's 'QShaderBaker::QShaderBaker()', which is
    called at the first use.
    """
    #  QShaderBaker::QShaderBaker()
    self._noteCreation(QShaderBaker, lambda: Rituals.callFrom(
        'QtShaderTools', 'ritual_cute_shader_baker_new',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def bake(self) -> QShader:
    """
    Calls Qt's 'QShader QShaderBaker::bake()': reads the source and writes
    it in each form and variant asked for. Qt calls it an expensive
    operation.

    Returns
    -------

    QShader
      A new cute QShader, which Python owns. It is not valid where something
      was wrong, and 'errorMessage' says what; nor where nothing was asked
      for, which is no error for Qt.
    """
    #  QShader QShaderBaker::bake()
    return QShader._cuteOwning(
        self.uglySide.call('ritual_cute_shader_baker_bake'))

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
