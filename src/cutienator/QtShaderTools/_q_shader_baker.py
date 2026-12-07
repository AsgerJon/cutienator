"""
QShaderBaker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtShaderTools/6.12.0/QtShaderTools/rhi/qshaderbaker.h, Qt 6.12.0. Changes
#  made here are lost, save 'setGeneratedShaders', written by hand on
#  2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QShader, QShaderDescription

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from ..QtCore import QByteArray, QIODevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QShaderBaker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QShaderBaker: a plain Python object standing in front
  of one C++ QShaderBaker.

  What exists
  -----------

  Every function of Qt's QShaderBaker that has a ritual and that Python can
  call so far, 16 names in all: 'setSourceFileName', 'setSourceDevice',
  'setSourceString', 'setGeneratedShaders', 'setGeneratedShaderVariants',
  'setPreamble', 'setBatchableVertexShaderExtraInputLocation',
  'setPerTargetCompilation', 'setBreakOnShaderTranslationError',
  'setTessellationMode', 'setTessellationOutputVertexCount',
  'setMultiViewCount', 'setSpirvOptions', 'setGlslOptions', 'bake',
  'errorMessage'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QShaderBaker that Python can read are attributes, 1 in
  all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QShaderBaker::~QShaderBaker()': the destructor: Python never
    removes a C++ QShaderBaker.
  - Qt's 'writes the data member QShaderBakerPrivate * QShaderBaker::d': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 21 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QShaderBaker is created at the first use, not by
    'QShaderBaker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QShaderBaker.
  """

  #  The enums Qt writes inside QShaderBaker, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class GlslOption(CuteFlags, scoped=True):
    """
    The flags enum 'QShaderBaker::GlslOption' of Qt, with the 1 names Qt
    gives in it. Qt names the type of its combinations
    'QShaderBaker::GlslOptions'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    GlslEsFragDefaultFloatPrecisionMedium = 0x1

  GlslOptions = GlslOption

  class SpirvOption(CuteFlags, scoped=True):
    """
    The flags enum 'QShaderBaker::SpirvOption' of Qt, with the 2 names Qt
    gives in it. Qt names the type of its combinations
    'QShaderBaker::SpirvOptions'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    GenerateFullDebugInfo = 0x1
    StripDebugAndVarInfo = 0x2

  SpirvOptions = SpirvOption

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShaderBaker'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QShaderBaker, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QShaderBakerPrivate * QShaderBaker::d'.
    """
    #  reads the data member QShaderBakerPrivate * QShaderBaker::d
    return self.uglySide.call('ritual_get_12QShaderBaker1d')

  def errorMessage(self) -> str:
    """
    Calls Qt's 'QString QShaderBaker::errorMessage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderbaker.html#errorMessage

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QShaderBaker::errorMessage() const
    return self.uglySide.call('ritual_ZNK12QShaderBaker12errorMessageEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setSourceFileName(self, fileName: str) -> None:
    """
    Calls Qt's 'void QShaderBaker::setSourceFileName(const QString
    &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderbaker.html#setSourceFileName

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QShaderBaker::setSourceFileName(const QString &fileName)
    self.uglySide.call(
        'ritual_ZN12QShaderBaker17setSourceFileNameERK7QString', fileName,
    )

  @overload(str, QShader.Stage)
  def setSourceFileName(self, fileName: str, stage: QShader.Stage) -> None:
    """
    Calls Qt's 'void QShaderBaker::setSourceFileName(const QString &fileName,
    QShader::Stage stage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderbaker.html#setSourceFileName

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
        'ritual_ZN12QShaderBaker17setSourceFileNameERK7QStringN7QShader5Sta'
        'geE',
        fileName, stage.value,
    )

  @overload(QIODevice, QShader.Stage)
  @overload(NoneType, QShader.Stage)
  @overload(QIODevice, QShader.Stage, str)
  @overload(NoneType, QShader.Stage, str)
  def setSourceDevice(
      self,
      device: Optional[QIODevice],
      stage: QShader.Stage,
      fileName: str = '',
  ) -> None:
    """
    Calls Qt's 'void QShaderBaker::setSourceDevice(QIODevice *device,
    QShader::Stage stage, const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderbaker.html#setSourceDevice

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stage : QShader.Stage
      Passed on as its number.

    fileName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QShaderBaker::setSourceDevice(QIODevice *device, QShader::Stage
    #      stage, const QString &fileName)
    self.uglySide.call(
        'ritual_ZN12QShaderBaker15setSourceDeviceEP9QIODeviceN7QShader5Stag'
        'eERK7QString',
        self._addressOf(device), stage.value, fileName,
    )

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

    Qt's own words: https://doc.qt.io/qt-6/qshaderbaker.html#setSourceString

    Parameters
    ----------

    sourceString : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    stage : QShader.Stage
      Passed on as its number.

    fileName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QShaderBaker::setSourceString(const QByteArray &sourceString,
    #      QShader::Stage stage, const QString &fileName)
    self.uglySide.call(
        'ritual_ZN12QShaderBaker15setSourceStringERK10QByteArrayN7QShader5S'
        'tageERK7QString',
        self._valueOf(sourceString), stage.value, fileName,
    )

  @overload(QList[QShader.Variant])
  def setGeneratedShaderVariants(self, v: QList[QShader.Variant]) -> None:
    """
    Calls Qt's 'void QShaderBaker::setGeneratedShaderVariants(const
    QList<QShader::Variant> &v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderbaker.html#setGeneratedShaderVariants

    Parameters
    ----------

    v : QList[QShader.Variant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QShaderBaker::setGeneratedShaderVariants(const
    #      QList<QShader::Variant> &v)
    self.uglySide.call(
        'ritual_ZN12QShaderBaker26setGeneratedShaderVariantsERK5QListIN7QSh'
        'ader7VariantEE',
        self._valueOf(v),
    )

  @overload(QByteArray)
  def setPreamble(self, preamble: QByteArray) -> None:
    """
    Calls Qt's 'void QShaderBaker::setPreamble(const QByteArray &preamble)'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderbaker.html#setPreamble

    Parameters
    ----------

    preamble : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QShaderBaker::setPreamble(const QByteArray &preamble)
    self.uglySide.call(
        'ritual_ZN12QShaderBaker11setPreambleERK10QByteArray',
        self._valueOf(preamble),
    )

  @overload(int)
  def setBatchableVertexShaderExtraInputLocation(
      self,
      location: int,
  ) -> None:
    """
    Calls Qt's 'void
    QShaderBaker::setBatchableVertexShaderExtraInputLocation(int location)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderbaker.html

    Parameters
    ----------

    location : int
      Passed on as it is.
    """
    #  void QShaderBaker::setBatchableVertexShaderExtraInputLocation(int
    #      location)
    self.uglySide.call(
        'ritual_ZN12QShaderBaker42setBatchableVertexShaderExtraInputLocatio'
        'nEi',
        location,
    )

  @overload(bool)
  def setPerTargetCompilation(self, enable: bool) -> None:
    """
    Calls Qt's 'void QShaderBaker::setPerTargetCompilation(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderbaker.html#setPerTargetCompilation

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QShaderBaker::setPerTargetCompilation(bool enable)
    self.uglySide.call(
        'ritual_ZN12QShaderBaker23setPerTargetCompilationEb', enable,
    )

  @overload(bool)
  def setBreakOnShaderTranslationError(self, enable: bool) -> None:
    """
    Calls Qt's 'void QShaderBaker::setBreakOnShaderTranslationError(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderbaker.html#setBreakOnShaderTranslationError

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QShaderBaker::setBreakOnShaderTranslationError(bool enable)
    self.uglySide.call(
        'ritual_ZN12QShaderBaker32setBreakOnShaderTranslationErrorEb',
        enable,
    )

  @overload(QShaderDescription.TessellationMode)
  def setTessellationMode(
      self,
      mode: QShaderDescription.TessellationMode,
  ) -> None:
    """
    Calls Qt's 'void
    QShaderBaker::setTessellationMode(QShaderDescription::TessellationMode
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderbaker.html#setTessellationMode

    Parameters
    ----------

    mode : QShaderDescription.TessellationMode
      Passed on as its number.
    """
    #  void QShaderBaker::setTessellationMode(QShaderDescription::
    #      TessellationMode mode)
    self.uglySide.call(
        'ritual_ZN12QShaderBaker19setTessellationModeEN18QShaderDescription'
        '16TessellationModeE',
        mode.value,
    )

  @overload(int)
  def setTessellationOutputVertexCount(self, count: int) -> None:
    """
    Calls Qt's 'void QShaderBaker::setTessellationOutputVertexCount(int
    count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderbaker.html#setTessellationOutputVertexCount

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QShaderBaker::setTessellationOutputVertexCount(int count)
    self.uglySide.call(
        'ritual_ZN12QShaderBaker32setTessellationOutputVertexCountEi', count,
    )

  @overload(int)
  def setMultiViewCount(self, count: int) -> None:
    """
    Calls Qt's 'void QShaderBaker::setMultiViewCount(int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderbaker.html#setMultiViewCount

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QShaderBaker::setMultiViewCount(int count)
    self.uglySide.call('ritual_ZN12QShaderBaker17setMultiViewCountEi', count)

  @overload(SpirvOptions)
  def setSpirvOptions(self, options: SpirvOptions) -> None:
    """
    Calls Qt's 'void QShaderBaker::setSpirvOptions(SpirvOptions options)'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderbaker.html#setSpirvOptions

    Parameters
    ----------

    options : SpirvOptions
      Passed on as its number.
    """
    #  void QShaderBaker::setSpirvOptions(SpirvOptions options)
    self.uglySide.call(
        'ritual_ZN12QShaderBaker15setSpirvOptionsE6QFlagsINS_11SpirvOptionE'
        'E',
        options.value,
    )

  @overload(GlslOptions)
  def setGlslOptions(self, options: GlslOptions) -> None:
    """
    Calls Qt's 'void QShaderBaker::setGlslOptions(GlslOptions options)'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderbaker.html#setGlslOptions

    Parameters
    ----------

    options : GlslOptions
      Passed on as its number.
    """
    #  void QShaderBaker::setGlslOptions(GlslOptions options)
    self.uglySide.call(
        'ritual_ZN12QShaderBaker14setGlslOptionsE6QFlagsINS_10GlslOptionEE',
        options.value,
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
    Notes what was given, for Qt's 'QShaderBaker::QShaderBaker()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qshaderbaker.html#QShaderBaker
    """
    #  QShaderBaker::QShaderBaker()
    self._noteCreation(QShaderBaker, lambda: Rituals.callFrom(
        'QtShaderTools', 'ritual_ZN12QShaderBakerC1Ev',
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

  def bake(self) -> QShader:
    """
    Calls Qt's 'QShader QShaderBaker::bake()'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderbaker.html#bake

    Returns
    -------

    QShader
      A new cute QShader around the copy Qt gave back. Python owns it.
    """
    #  QShader QShaderBaker::bake()
    address = self.uglySide.call('ritual_ZN12QShaderBaker4bakeEv')
    return QShader._cuteOwning(address)

  @overload(object)
  def setGeneratedShaders(self, v: Any) -> None:
    """
    Calls Qt's 'void QShaderBaker::setGeneratedShaders(const
    QList<GeneratedShader> &v)': the shaders to make, each a pair of the
    source to make and its version, as
    'baker.setGeneratedShaders([(QShader.Source.SpirvShader, 100),
    (QShader.Source.GlslShader, QShaderVersion(330))])'. Written by hand on
    2026-12-07: a GeneratedShader is Qt's 'std::pair<QShader::Source,
    QShaderVersion>', and a list of std::pair has no cute class, so the
    pairs are any sequences of two, and they go to a ritual written by hand
    as two lists, of which it makes Qt's list of pairs.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderbaker.html#setGeneratedShaders

    Parameters
    ----------

    v : Iterable[Sequence[Any]]
      The pairs: any iterable, of which each element is any sequence of
      two, as a tuple or a list: a member of 'QShader.Source', and a
      QShaderVersion or a whole number, which C++ makes a QShaderVersion
      of itself, as 'QShaderVersion(330)'.

    Raises
    ------

    TypeError
      'v' is no iterable; or an element is no sequence of two (a str or
      bytes included); or a source is no member of 'QShader.Source' (a
      number included, which C++ takes for no member); or a version is
      neither a QShaderVersion nor a whole number (a bool included). Nothing
      reaches C++ then, and the baker stays as it was.

    OverflowError
      A version given as a whole number does not fit in C's int.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from collections.abc import Sequence as SequenceType
    from ..QtGui import QShaderVersion
    try:
      pairs = iter(v)
    except TypeError as typeError:
      infoSpec = """Qt's 'QShaderBaker::setGeneratedShaders' takes a list
      of pairs of a QShader.Source and a QShaderVersion, and a '%s' is
      none."""
      info = infoSpec % type(v).__name__
      raise TypeError(' '.join(info.split())) from typeError
    sources, versions = [], []
    for index, pair in enumerate(pairs):
      if isinstance(pair, (str, bytes, bytearray)) or not isinstance(
          pair, SequenceType) or len(pair) != 2:
        infoSpec = """Qt's 'QShaderBaker::setGeneratedShaders' takes
        pairs, each a sequence of a QShader.Source and a QShaderVersion:
        %r, at place %d, is none."""
        raise TypeError(' '.join((infoSpec % (pair, index)).split()))
      source, version = pair
      if not isinstance(source, QShader.Source):
        infoSpec = """Qt's 'QShaderBaker::setGeneratedShaders' takes a
        member of QShader.Source first in each pair, not a '%s', at place
        %d."""
        info = infoSpec % (type(source).__name__, index)
        raise TypeError(' '.join(info.split()))
      if isinstance(version, int) and not isinstance(version, bool):
        if not -2 ** 31 <= version < 2 ** 31:
          infoSpec = """Qt's 'QShaderBaker::setGeneratedShaders' takes a
          version number that fits in C's int, and %d, at place %d, does
          not."""
          raise OverflowError(
              ' '.join((infoSpec % (version, index)).split()))
        version = QShaderVersion(version)
      if not isinstance(version, QShaderVersion):
        infoSpec = """Qt's 'QShaderBaker::setGeneratedShaders' takes a
        QShaderVersion, or a whole number C++ makes one of, second in each
        pair, not a '%s', at place %d."""
        info = infoSpec % (type(version).__name__, index)
        raise TypeError(' '.join(info.split()))
      sources.append(source.value)
      versions.append(version)
    #  Held by a name until the ritual has run: a list made in the call
    #  would go, and take its C++ list with it, before Qt reads it.
    sourceList = QList[int](sources)
    versionList = QList[QShaderVersion](versions)
    #  void QShaderBaker::setGeneratedShaders(const QList<GeneratedShader>
    #      &v)
    self.uglySide.call(
        'ritual_cute_shader_baker_set_generated_shaders',
        self._valueOf(sourceList), self._valueOf(versionList),
    )
