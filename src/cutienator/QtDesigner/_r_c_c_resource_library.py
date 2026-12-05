"""
RCCResourceLibrary binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/rcc_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means RCCResourceLibrary to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QIODevice, QString
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class RCCResourceLibrary(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's RCCResourceLibrary: a plain Python object standing in
  front of one C++ RCCResourceLibrary.

  C++ hands a RCCResourceLibrary around as a copy, so every C++
  RCCResourceLibrary behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's RCCResourceLibrary that has a ritual and that Python
  can call so far, 48 names in all: 'output', 'readFiles', 'setFormat',
  'format', 'setInputFiles', 'inputFiles', 'dataFiles', 'setVerbose',
  'verbose', 'setInitName', 'initName', 'setOutputName', 'outputName',
  'parseCompressionAlgorithm', 'setCompressionAlgorithm',
  'compressionAlgorithm', 'parseCompressionLevel', 'setCompressLevel',
  'compressLevel', 'setCompressThreshold', 'compressThreshold',
  'setResourceRoot', 'resourceRoot', 'setUseNameSpace', 'useNameSpace',
  'failedResources', 'formatVersion', 'setNoZstd', 'noZstd', 'reset',
  'interpretResourceFile', 'writeHeader', 'writeDataBlobs', 'writeDataNames',
  'writeDataStructure', 'writeInitializer', 'writeMangleNamespaceFunction',
  'writeAddNamespaceFunction', 'writeDecimal', 'writeHex', 'write2HexDigits',
  'writeNumber2', 'writeNumber4', 'writeNumber8', 'writeChar',
  'writeByteArray', 'write', 'writeString'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's RCCResourceLibrary that
  Python can read are attributes, 23 in all: 'm_zstdCCtx', 'm_strings',
  'm_root', 'm_fileNames', 'm_resourceRoot', 'm_initName', 'm_outputName',
  'm_format', 'm_verbose', 'm_compressionAlgo', 'm_compressLevel',
  'm_compressThreshold', 'm_treeOffset', 'm_namesOffset', 'm_dataOffset',
  'm_overallFlags', 'm_useNameSpace', 'm_failedResources', 'm_errorDevice',
  'm_outDevice', 'm_out', 'm_formatVersion', 'm_noZstd'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'RCCResourceLibrary::~RCCResourceLibrary()': the destructor: Python
    removes its C++ RCCResourceLibrary by it, and has no other use for it.
  - Qt's 'ResourceDataFileMap RCCResourceLibrary::resourceDataFileMap()
    const': gives a type Python has no way to take yet.
  - Qt's 'writes the data member ZSTD_CCtx * RCCResourceLibrary::m_zstdCCtx':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member RCCFileInfo * RCCResourceLibrary::m_root': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 54 functions Qt declares: 1 not a gap; 1 the compiler refuses its
  ritual as it would be written here; 1 leans on 'RCCResourceLibrary.

  What to expect
  --------------

  - The C++ RCCResourceLibrary is created at the first use, not by
    'RCCResourceLibrary(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a RCCResourceLibrary back gives a copy the ritual made
    for Python, in a new cute RCCResourceLibrary.
  - Each name of Qt's RCCResourceLibrary that has no cute function yet,
    'addFile', 'resourceDataFileMap', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside RCCResourceLibrary, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class CompressionAlgorithm(CuteNum, scoped=True):
    """
    The enum 'RCCResourceLibrary::CompressionAlgorithm' of Qt, with the 4
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    Zlib = Kee[int](0)
    Zstd = Kee[int](1)
    Best = Kee[int](99)
    NULL = Kee[int](-1)

  class Format(CuteNum):
    """
    The enum 'RCCResourceLibrary::Format' of Qt, with the 5 names Qt gives in
    it.
    """

    Binary = Kee[int](0)
    C_Code = Kee[int](1)
    Pass1 = Kee[int](2)
    Pass2 = Kee[int](3)
    Python_Code = Kee[int](4)

  #  The classes Qt writes inside RCCResourceLibrary, each a class in here as
  #  in C++.

  class Strings(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's RCCResourceLibrary::Strings: a plain Python object
    standing in front of one C++ RCCResourceLibrary::Strings.

    C++ hands a RCCResourceLibrary::Strings around as a copy, so every C++
    RCCResourceLibrary::Strings behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's RCCResourceLibrary::Strings yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    RCCResourceLibrary::Strings that Python can read are attributes, 10 in
    all: 'TAG_RCC', 'TAG_RESOURCE', 'TAG_FILE', 'ATTRIBUTE_LANG',
    'ATTRIBUTE_PREFIX', 'ATTRIBUTE_ALIAS', 'ATTRIBUTE_EMPTY',
    'ATTRIBUTE_THRESHOLD', 'ATTRIBUTE_COMPRESS', 'ATTRIBUTE_COMPRESSALGO';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'RCCResourceLibrary::Strings::~Strings()': the destructor: Python
      removes its C++ RCCResourceLibrary::Strings by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ RCCResourceLibrary::Strings is created at the first use, not by
      'RCCResourceLibrary::Strings(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a RCCResourceLibrary::Strings back gives a copy the
      ritual made for Python, in a new cute RCCResourceLibrary::Strings.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'RCCResourceLibrary::Strings'

    #  Qt's '~RCCResourceLibrary::Strings()'. Naming it makes this a value
    #  class: Python owns every C++ RCCResourceLibrary::Strings behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18RCCResourceLibrary7StringsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's RCCResourceLibrary::Strings, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    TAG_RCC = Field()
    TAG_RESOURCE = Field()
    TAG_FILE = Field()
    ATTRIBUTE_LANG = Field()
    ATTRIBUTE_PREFIX = Field()
    ATTRIBUTE_ALIAS = Field()
    ATTRIBUTE_EMPTY = Field()
    ATTRIBUTE_THRESHOLD = Field()
    ATTRIBUTE_COMPRESS = Field()
    ATTRIBUTE_COMPRESSALGO = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @TAG_RCC.GET
    def _getTAG_RCC(self) -> str:
      """
      Reads Qt's data member 'QString RCCResourceLibrary::Strings::TAG_RCC'.
      """
      #  reads the data member const QString
      #      RCCResourceLibrary::Strings::TAG_RCC
      return self.uglySide.call(
          'ritual_get_18RCCResourceLibrary7Strings7TAG_RCC',
      )

    @TAG_RESOURCE.GET
    def _getTAG_RESOURCE(self) -> str:
      """
      Reads Qt's data member 'QString
      RCCResourceLibrary::Strings::TAG_RESOURCE'.
      """
      #  reads the data member const QString
      #      RCCResourceLibrary::Strings::TAG_RESOURCE
      return self.uglySide.call(
          'ritual_get_18RCCResourceLibrary7Strings12TAG_RESOURCE',
      )

    @TAG_FILE.GET
    def _getTAG_FILE(self) -> str:
      """
      Reads Qt's data member 'QString RCCResourceLibrary::Strings::TAG_FILE'.
      """
      #  reads the data member const QString
      #      RCCResourceLibrary::Strings::TAG_FILE
      return self.uglySide.call(
          'ritual_get_18RCCResourceLibrary7Strings8TAG_FILE',
      )

    @ATTRIBUTE_LANG.GET
    def _getATTRIBUTE_LANG(self) -> str:
      """
      Reads Qt's data member 'QString
      RCCResourceLibrary::Strings::ATTRIBUTE_LANG'.
      """
      #  reads the data member const QString
      #      RCCResourceLibrary::Strings::ATTRIBUTE_LANG
      return self.uglySide.call(
          'ritual_get_18RCCResourceLibrary7Strings14ATTRIBUTE_LANG',
      )

    @ATTRIBUTE_PREFIX.GET
    def _getATTRIBUTE_PREFIX(self) -> str:
      """
      Reads Qt's data member 'QString
      RCCResourceLibrary::Strings::ATTRIBUTE_PREFIX'.
      """
      #  reads the data member const QString
      #      RCCResourceLibrary::Strings::ATTRIBUTE_PREFIX
      return self.uglySide.call(
          'ritual_get_18RCCResourceLibrary7Strings16ATTRIBUTE_PREFIX',
      )

    @ATTRIBUTE_ALIAS.GET
    def _getATTRIBUTE_ALIAS(self) -> str:
      """
      Reads Qt's data member 'QString
      RCCResourceLibrary::Strings::ATTRIBUTE_ALIAS'.
      """
      #  reads the data member const QString
      #      RCCResourceLibrary::Strings::ATTRIBUTE_ALIAS
      return self.uglySide.call(
          'ritual_get_18RCCResourceLibrary7Strings15ATTRIBUTE_ALIAS',
      )

    @ATTRIBUTE_EMPTY.GET
    def _getATTRIBUTE_EMPTY(self) -> str:
      """
      Reads Qt's data member 'QString
      RCCResourceLibrary::Strings::ATTRIBUTE_EMPTY'.
      """
      #  reads the data member const QString
      #      RCCResourceLibrary::Strings::ATTRIBUTE_EMPTY
      return self.uglySide.call(
          'ritual_get_18RCCResourceLibrary7Strings15ATTRIBUTE_EMPTY',
      )

    @ATTRIBUTE_THRESHOLD.GET
    def _getATTRIBUTE_THRESHOLD(self) -> str:
      """
      Reads Qt's data member 'QString
      RCCResourceLibrary::Strings::ATTRIBUTE_THRESHOLD'.
      """
      #  reads the data member const QString
      #      RCCResourceLibrary::Strings::ATTRIBUTE_THRESHOLD
      return self.uglySide.call(
          'ritual_get_18RCCResourceLibrary7Strings19ATTRIBUTE_THRESHOLD',
      )

    @ATTRIBUTE_COMPRESS.GET
    def _getATTRIBUTE_COMPRESS(self) -> str:
      """
      Reads Qt's data member 'QString
      RCCResourceLibrary::Strings::ATTRIBUTE_COMPRESS'.
      """
      #  reads the data member const QString
      #      RCCResourceLibrary::Strings::ATTRIBUTE_COMPRESS
      return self.uglySide.call(
          'ritual_get_18RCCResourceLibrary7Strings18ATTRIBUTE_COMPRESS',
      )

    @ATTRIBUTE_COMPRESSALGO.GET
    def _getATTRIBUTE_COMPRESSALGO(self) -> str:
      """
      Reads Qt's data member 'QString
      RCCResourceLibrary::Strings::ATTRIBUTE_COMPRESSALGO'.
      """
      #  reads the data member const QString
      #      RCCResourceLibrary::Strings::ATTRIBUTE_COMPRESSALGO
      return self.uglySide.call(
          'ritual_get_18RCCResourceLibrary7Strings22ATTRIBUTE_COMPRESSALGO',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Strings:
      """
      Gives a new RCCResourceLibrary::Strings made by Qt's copy constructor:
      a C++ RCCResourceLibrary::Strings of its own, which Python owns,
      holding what this one holds.
      """
      return RCCResourceLibrary.Strings(self)

    def __deepcopy__(self, memo: dict) -> Strings:
      """As '__copy__': C++ copies a RCCResourceLibrary::Strings whole."""
      return RCCResourceLibrary.Strings(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'RCCResourceLibrary::Strings::Strings()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/rccresourcelibrary-strings.html#Strings
      """
      #  RCCResourceLibrary::Strings::Strings()
      self._noteCreation(
          RCCResourceLibrary.Strings, lambda: Rituals.callFrom(
              'QtDesigner', 'ritual_ZN18RCCResourceLibrary7StringsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: RCCResourceLibrary.Strings) -> None:
      """
      Notes what was given, for Qt's
      'RCCResourceLibrary::Strings::Strings(const RCCResourceLibrary::Strings
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/rccresourcelibrary-strings.html#Strings

      Parameters
      ----------

      other : RCCResourceLibrary.Strings
        Passed on as a value: Qt reads the C++ RCCResourceLibrary::Strings,
        which stays Python's own.
      """
      #  RCCResourceLibrary::Strings::Strings(const
      #      RCCResourceLibrary::Strings &other)
      self._noteCreation(
          RCCResourceLibrary.Strings, lambda: Rituals.callFrom(
              'QtDesigner', 'ritual_ZN18RCCResourceLibrary7StringsC1ERKS0_',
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

  @staticmethod
  @overload(str, QString)
  @overload(str, NoneType)
  def parseCompressionAlgorithm(
      algo: str,
      errorMsg: Optional[QString],
  ) -> CompressionAlgorithm:
    """
    Calls Qt's 'CompressionAlgorithm
    RCCResourceLibrary::parseCompressionAlgorithm(QStringView algo, QString
    *errorMsg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#parseCompressionAlgorithm

    Parameters
    ----------

    algo : str
      Passed on as it is: a QString is made of it for the call.

    errorMsg : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    CompressionAlgorithm
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'CompressionAlgorithm(number)' gives.
    """
    #  CompressionAlgorithm
    #      RCCResourceLibrary::parseCompressionAlgorithm(QStringView algo,
    #      QString *errorMsg)
    return RCCResourceLibrary.CompressionAlgorithm(Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18RCCResourceLibrary25parseCompressionAlgorithmE11QString'
        'ViewP7QString',
        algo, CuteMixin._addressOf(errorMsg),
    ))

  @staticmethod
  @overload(CompressionAlgorithm, str, QString)
  @overload(CompressionAlgorithm, str, NoneType)
  def parseCompressionLevel(
      algo: CompressionAlgorithm,
      level: str,
      errorMsg: Optional[QString],
  ) -> int:
    """
    Calls Qt's 'int
    RCCResourceLibrary::parseCompressionLevel(CompressionAlgorithm algo,
    const QString &level, QString *errorMsg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#parseCompressionLevel

    Parameters
    ----------

    algo : CompressionAlgorithm
      Passed on as its number.

    level : str
      Passed on as it is: a QString is made of it for the call.

    errorMsg : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int RCCResourceLibrary::parseCompressionLevel(CompressionAlgorithm
    #      algo, const QString &level, QString *errorMsg)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18RCCResourceLibrary21parseCompressionLevelENS_20Compress'
        'ionAlgorithmERK7QStringPS1_',
        algo.value, level, CuteMixin._addressOf(errorMsg),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'RCCResourceLibrary'

  #  What C++ makes a RCCResourceLibrary of, unasked, where a
  #  RCCResourceLibrary is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  RCCResourceLibrary is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~RCCResourceLibrary()'. Naming it makes this a value class: Python
  #  owns every C++ RCCResourceLibrary behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18RCCResourceLibraryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's RCCResourceLibrary, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_zstdCCtx = Field()
  m_strings = Field()
  m_root = Field()
  m_fileNames = Field()
  m_resourceRoot = Field()
  m_initName = Field()
  m_outputName = Field()
  m_format = Field()
  m_verbose = Field()
  m_compressionAlgo = Field()
  m_compressLevel = Field()
  m_compressThreshold = Field()
  m_treeOffset = Field()
  m_namesOffset = Field()
  m_dataOffset = Field()
  m_overallFlags = Field()
  m_useNameSpace = Field()
  m_failedResources = Field()
  m_errorDevice = Field()
  m_outDevice = Field()
  m_out = Field()
  m_formatVersion = Field()
  m_noZstd = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_zstdCCtx.GET
  def _getM_zstdCCtx(self) -> Optional[int]:
    """
    Reads Qt's data member 'ZSTD_CCtx * RCCResourceLibrary::m_zstdCCtx'.
    """
    #  reads the data member ZSTD_CCtx * RCCResourceLibrary::m_zstdCCtx
    return self.uglySide.call('ritual_get_18RCCResourceLibrary10m_zstdCCtx')

  @m_strings.GET
  def _getM_strings(self) -> Strings:
    """
    Reads Qt's data member 'RCCResourceLibrary::Strings
    RCCResourceLibrary::m_strings'.
    """
    #  reads the data member const Strings RCCResourceLibrary::m_strings
    address = self.uglySide.call('ritual_get_18RCCResourceLibrary9m_strings')
    return RCCResourceLibrary.Strings._cuteOwning(address)

  @m_root.GET
  def _getM_root(self) -> Optional[int]:
    """
    Reads Qt's data member 'RCCFileInfo * RCCResourceLibrary::m_root'.
    """
    #  reads the data member RCCFileInfo * RCCResourceLibrary::m_root
    return self.uglySide.call('ritual_get_18RCCResourceLibrary6m_root')

  @m_fileNames.GET
  def _getM_fileNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList RCCResourceLibrary::m_fileNames' in
    place: what it gives stands for the member itself, and a change made
    through it changes this RCCResourceLibrary. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList RCCResourceLibrary::m_fileNames
    address = self.uglySide.call(
        'ritual_get_18RCCResourceLibrary11m_fileNames',
    )
    return QStringList._cuteInside(address, self)

  @m_resourceRoot.GET
  def _getM_resourceRoot(self) -> str:
    """
    Reads Qt's data member 'QString RCCResourceLibrary::m_resourceRoot'.
    """
    #  reads the data member QString RCCResourceLibrary::m_resourceRoot
    return self.uglySide.call(
        'ritual_get_18RCCResourceLibrary14m_resourceRoot',
    )

  @m_initName.GET
  def _getM_initName(self) -> str:
    """
    Reads Qt's data member 'QString RCCResourceLibrary::m_initName'.
    """
    #  reads the data member QString RCCResourceLibrary::m_initName
    return self.uglySide.call('ritual_get_18RCCResourceLibrary10m_initName')

  @m_outputName.GET
  def _getM_outputName(self) -> str:
    """
    Reads Qt's data member 'QString RCCResourceLibrary::m_outputName'.
    """
    #  reads the data member QString RCCResourceLibrary::m_outputName
    return self.uglySide.call(
        'ritual_get_18RCCResourceLibrary12m_outputName',
    )

  @m_format.GET
  def _getM_format(self) -> Format:
    """
    Reads Qt's data member 'RCCResourceLibrary::Format
    RCCResourceLibrary::m_format'.
    """
    #  reads the data member Format RCCResourceLibrary::m_format
    return RCCResourceLibrary.Format(self.uglySide.call(
        'ritual_get_18RCCResourceLibrary8m_format',
    ))

  @m_verbose.GET
  def _getM_verbose(self) -> bool:
    """
    Reads Qt's data member 'bool RCCResourceLibrary::m_verbose'.
    """
    #  reads the data member bool RCCResourceLibrary::m_verbose
    return self.uglySide.call('ritual_get_18RCCResourceLibrary9m_verbose')

  @m_compressionAlgo.GET
  def _getM_compressionAlgo(self) -> CompressionAlgorithm:
    """
    Reads Qt's data member 'RCCResourceLibrary::CompressionAlgorithm
    RCCResourceLibrary::m_compressionAlgo'.
    """
    #  reads the data member CompressionAlgorithm
    #      RCCResourceLibrary::m_compressionAlgo
    return RCCResourceLibrary.CompressionAlgorithm(self.uglySide.call(
        'ritual_get_18RCCResourceLibrary17m_compressionAlgo',
    ))

  @m_compressLevel.GET
  def _getM_compressLevel(self) -> int:
    """
    Reads Qt's data member 'int RCCResourceLibrary::m_compressLevel'.
    """
    #  reads the data member int RCCResourceLibrary::m_compressLevel
    return self.uglySide.call(
        'ritual_get_18RCCResourceLibrary15m_compressLevel',
    )

  @m_compressThreshold.GET
  def _getM_compressThreshold(self) -> int:
    """
    Reads Qt's data member 'int RCCResourceLibrary::m_compressThreshold'.
    """
    #  reads the data member int RCCResourceLibrary::m_compressThreshold
    return self.uglySide.call(
        'ritual_get_18RCCResourceLibrary19m_compressThreshold',
    )

  @m_treeOffset.GET
  def _getM_treeOffset(self) -> int:
    """
    Reads Qt's data member 'int RCCResourceLibrary::m_treeOffset'.
    """
    #  reads the data member int RCCResourceLibrary::m_treeOffset
    return self.uglySide.call(
        'ritual_get_18RCCResourceLibrary12m_treeOffset',
    )

  @m_namesOffset.GET
  def _getM_namesOffset(self) -> int:
    """
    Reads Qt's data member 'int RCCResourceLibrary::m_namesOffset'.
    """
    #  reads the data member int RCCResourceLibrary::m_namesOffset
    return self.uglySide.call(
        'ritual_get_18RCCResourceLibrary13m_namesOffset',
    )

  @m_dataOffset.GET
  def _getM_dataOffset(self) -> int:
    """
    Reads Qt's data member 'int RCCResourceLibrary::m_dataOffset'.
    """
    #  reads the data member int RCCResourceLibrary::m_dataOffset
    return self.uglySide.call(
        'ritual_get_18RCCResourceLibrary12m_dataOffset',
    )

  @m_overallFlags.GET
  def _getM_overallFlags(self) -> int:
    """
    Reads Qt's data member 'quint32 RCCResourceLibrary::m_overallFlags'.
    """
    #  reads the data member quint32 RCCResourceLibrary::m_overallFlags
    return self.uglySide.call(
        'ritual_get_18RCCResourceLibrary14m_overallFlags',
    )

  @m_useNameSpace.GET
  def _getM_useNameSpace(self) -> bool:
    """
    Reads Qt's data member 'bool RCCResourceLibrary::m_useNameSpace'.
    """
    #  reads the data member bool RCCResourceLibrary::m_useNameSpace
    return self.uglySide.call(
        'ritual_get_18RCCResourceLibrary14m_useNameSpace',
    )

  @m_failedResources.GET
  def _getM_failedResources(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    RCCResourceLibrary::m_failedResources' in place: what it gives stands for
    the member itself, and a change made through it changes this
    RCCResourceLibrary. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      RCCResourceLibrary::m_failedResources
    address = self.uglySide.call(
        'ritual_get_18RCCResourceLibrary17m_failedResources',
    )
    return QStringList._cuteInside(address, self)

  @m_errorDevice.GET
  def _getM_errorDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice * RCCResourceLibrary::m_errorDevice'.
    """
    #  reads the data member QIODevice * RCCResourceLibrary::m_errorDevice
    address = self.uglySide.call(
        'ritual_get_18RCCResourceLibrary13m_errorDevice',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @m_outDevice.GET
  def _getM_outDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice * RCCResourceLibrary::m_outDevice'.
    """
    #  reads the data member QIODevice * RCCResourceLibrary::m_outDevice
    address = self.uglySide.call(
        'ritual_get_18RCCResourceLibrary11m_outDevice',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @m_out.GET
  def _getM_out(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray RCCResourceLibrary::m_out' in place:
    what it gives stands for the member itself, and a change made through it
    changes this RCCResourceLibrary. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray RCCResourceLibrary::m_out
    address = self.uglySide.call('ritual_get_18RCCResourceLibrary5m_out')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_formatVersion.GET
  def _getM_formatVersion(self) -> int:
    """
    Reads Qt's data member 'quint8 RCCResourceLibrary::m_formatVersion'.
    """
    #  reads the data member quint8 RCCResourceLibrary::m_formatVersion
    return self.uglySide.call(
        'ritual_get_18RCCResourceLibrary15m_formatVersion',
    )

  @m_noZstd.GET
  def _getM_noZstd(self) -> bool:
    """
    Reads Qt's data member 'bool RCCResourceLibrary::m_noZstd'.
    """
    #  reads the data member bool RCCResourceLibrary::m_noZstd
    return self.uglySide.call('ritual_get_18RCCResourceLibrary8m_noZstd')

  def format(self) -> Format:
    """
    Calls Qt's 'Format RCCResourceLibrary::format() const'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#format

    Returns
    -------

    Format
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Format(number)' gives.
    """
    #  Format RCCResourceLibrary::format() const
    return RCCResourceLibrary.Format(self.uglySide.call(
        'ritual_ZNK18RCCResourceLibrary6formatEv',
    ))

  def inputFiles(self) -> QStringList:
    """
    Calls Qt's 'QStringList RCCResourceLibrary::inputFiles() const'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#inputFiles

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList RCCResourceLibrary::inputFiles() const
    address = self.uglySide.call(
        'ritual_ZNK18RCCResourceLibrary10inputFilesEv',
    )
    return QStringList._cuteOwning(address)

  def dataFiles(self) -> QStringList:
    """
    Calls Qt's 'QStringList RCCResourceLibrary::dataFiles() const'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#dataFiles

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList RCCResourceLibrary::dataFiles() const
    address = self.uglySide.call(
        'ritual_ZNK18RCCResourceLibrary9dataFilesEv',
    )
    return QStringList._cuteOwning(address)

  def verbose(self) -> bool:
    """
    Calls Qt's 'bool RCCResourceLibrary::verbose() const'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#verbose
    """
    #  bool RCCResourceLibrary::verbose() const
    return self.uglySide.call('ritual_ZNK18RCCResourceLibrary7verboseEv')

  def initName(self) -> str:
    """
    Calls Qt's 'QString RCCResourceLibrary::initName() const'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#initName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString RCCResourceLibrary::initName() const
    return self.uglySide.call('ritual_ZNK18RCCResourceLibrary8initNameEv')

  def outputName(self) -> str:
    """
    Calls Qt's 'QString RCCResourceLibrary::outputName() const'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#outputName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString RCCResourceLibrary::outputName() const
    return self.uglySide.call('ritual_ZNK18RCCResourceLibrary10outputNameEv')

  def compressionAlgorithm(self) -> CompressionAlgorithm:
    """
    Calls Qt's 'CompressionAlgorithm
    RCCResourceLibrary::compressionAlgorithm() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#compressionAlgorithm

    Returns
    -------

    CompressionAlgorithm
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'CompressionAlgorithm(number)' gives.
    """
    #  CompressionAlgorithm RCCResourceLibrary::compressionAlgorithm() const
    return RCCResourceLibrary.CompressionAlgorithm(self.uglySide.call(
        'ritual_ZNK18RCCResourceLibrary20compressionAlgorithmEv',
    ))

  def compressLevel(self) -> int:
    """
    Calls Qt's 'int RCCResourceLibrary::compressLevel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#compressLevel
    """
    #  int RCCResourceLibrary::compressLevel() const
    return self.uglySide.call(
        'ritual_ZNK18RCCResourceLibrary13compressLevelEv',
    )

  def compressThreshold(self) -> int:
    """
    Calls Qt's 'int RCCResourceLibrary::compressThreshold() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#compressThreshold
    """
    #  int RCCResourceLibrary::compressThreshold() const
    return self.uglySide.call(
        'ritual_ZNK18RCCResourceLibrary17compressThresholdEv',
    )

  def resourceRoot(self) -> str:
    """
    Calls Qt's 'QString RCCResourceLibrary::resourceRoot() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#resourceRoot

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString RCCResourceLibrary::resourceRoot() const
    return self.uglySide.call(
        'ritual_ZNK18RCCResourceLibrary12resourceRootEv',
    )

  def useNameSpace(self) -> bool:
    """
    Calls Qt's 'bool RCCResourceLibrary::useNameSpace() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#useNameSpace
    """
    #  bool RCCResourceLibrary::useNameSpace() const
    return self.uglySide.call(
        'ritual_ZNK18RCCResourceLibrary12useNameSpaceEv',
    )

  def failedResources(self) -> QStringList:
    """
    Calls Qt's 'QStringList RCCResourceLibrary::failedResources() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#failedResources

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList RCCResourceLibrary::failedResources() const
    address = self.uglySide.call(
        'ritual_ZNK18RCCResourceLibrary15failedResourcesEv',
    )
    return QStringList._cuteOwning(address)

  def formatVersion(self) -> int:
    """
    Calls Qt's 'int RCCResourceLibrary::formatVersion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#formatVersion
    """
    #  int RCCResourceLibrary::formatVersion() const
    return self.uglySide.call(
        'ritual_ZNK18RCCResourceLibrary13formatVersionEv',
    )

  def noZstd(self) -> bool:
    """
    Calls Qt's 'bool RCCResourceLibrary::noZstd() const'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#noZstd
    """
    #  bool RCCResourceLibrary::noZstd() const
    return self.uglySide.call('ritual_ZNK18RCCResourceLibrary6noZstdEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fileNames.SET
  def _setM_fileNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList RCCResourceLibrary::m_fileNames'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_fileNames', value, QStringList)
    #  writes the data member QStringList RCCResourceLibrary::m_fileNames
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary11m_fileNames', self._valueOf(value),
    )

  @m_resourceRoot.SET
  def _setM_resourceRoot(self, value: str) -> None:
    """
    Writes Qt's data member 'QString RCCResourceLibrary::m_resourceRoot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_resourceRoot', value, str)
    #  writes the data member QString RCCResourceLibrary::m_resourceRoot
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary14m_resourceRoot', value,
    )

  @m_initName.SET
  def _setM_initName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString RCCResourceLibrary::m_initName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_initName', value, str)
    #  writes the data member QString RCCResourceLibrary::m_initName
    self.uglySide.call('ritual_set_18RCCResourceLibrary10m_initName', value)

  @m_outputName.SET
  def _setM_outputName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString RCCResourceLibrary::m_outputName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_outputName', value, str)
    #  writes the data member QString RCCResourceLibrary::m_outputName
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary12m_outputName', value,
    )

  @m_format.SET
  def _setM_format(self, value: Format) -> None:
    """
    Writes Qt's data member 'RCCResourceLibrary::Format
    RCCResourceLibrary::m_format'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, RCCResourceLibrary.Format):
      raise TypeException('m_format', value, RCCResourceLibrary.Format)
    #  writes the data member Format RCCResourceLibrary::m_format
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary8m_format', value.value,
    )

  @m_verbose.SET
  def _setM_verbose(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool RCCResourceLibrary::m_verbose'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_verbose', value, bool)
    #  writes the data member bool RCCResourceLibrary::m_verbose
    self.uglySide.call('ritual_set_18RCCResourceLibrary9m_verbose', value)

  @m_compressionAlgo.SET
  def _setM_compressionAlgo(self, value: CompressionAlgorithm) -> None:
    """
    Writes Qt's data member 'RCCResourceLibrary::CompressionAlgorithm
    RCCResourceLibrary::m_compressionAlgo'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, RCCResourceLibrary.CompressionAlgorithm):
      raise TypeException(
          'm_compressionAlgo', value, RCCResourceLibrary.CompressionAlgorithm)
    #  writes the data member CompressionAlgorithm
    #      RCCResourceLibrary::m_compressionAlgo
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary17m_compressionAlgo', value.value,
    )

  @m_compressLevel.SET
  def _setM_compressLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int RCCResourceLibrary::m_compressLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_compressLevel', value, int)
    #  writes the data member int RCCResourceLibrary::m_compressLevel
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary15m_compressLevel', value,
    )

  @m_compressThreshold.SET
  def _setM_compressThreshold(self, value: int) -> None:
    """
    Writes Qt's data member 'int RCCResourceLibrary::m_compressThreshold'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_compressThreshold', value, int)
    #  writes the data member int RCCResourceLibrary::m_compressThreshold
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary19m_compressThreshold', value,
    )

  @m_treeOffset.SET
  def _setM_treeOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int RCCResourceLibrary::m_treeOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_treeOffset', value, int)
    #  writes the data member int RCCResourceLibrary::m_treeOffset
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary12m_treeOffset', value,
    )

  @m_namesOffset.SET
  def _setM_namesOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int RCCResourceLibrary::m_namesOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_namesOffset', value, int)
    #  writes the data member int RCCResourceLibrary::m_namesOffset
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary13m_namesOffset', value,
    )

  @m_dataOffset.SET
  def _setM_dataOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int RCCResourceLibrary::m_dataOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dataOffset', value, int)
    #  writes the data member int RCCResourceLibrary::m_dataOffset
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary12m_dataOffset', value,
    )

  @m_overallFlags.SET
  def _setM_overallFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 RCCResourceLibrary::m_overallFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_overallFlags', value, int)
    #  writes the data member quint32 RCCResourceLibrary::m_overallFlags
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary14m_overallFlags', value,
    )

  @m_useNameSpace.SET
  def _setM_useNameSpace(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool RCCResourceLibrary::m_useNameSpace'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useNameSpace', value, bool)
    #  writes the data member bool RCCResourceLibrary::m_useNameSpace
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary14m_useNameSpace', value,
    )

  @m_failedResources.SET
  def _setM_failedResources(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    RCCResourceLibrary::m_failedResources'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_failedResources', value, QStringList)
    #  writes the data member QStringList
    #      RCCResourceLibrary::m_failedResources
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary17m_failedResources',
        self._valueOf(value),
    )

  @m_errorDevice.SET
  def _setM_errorDevice(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice * RCCResourceLibrary::m_errorDevice'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('m_errorDevice', value, QIODevice, NoneType)
    #  writes the data member QIODevice * RCCResourceLibrary::m_errorDevice
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary13m_errorDevice',
        self._addressOf(value),
    )

  @m_outDevice.SET
  def _setM_outDevice(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice * RCCResourceLibrary::m_outDevice'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('m_outDevice', value, QIODevice, NoneType)
    #  writes the data member QIODevice * RCCResourceLibrary::m_outDevice
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary11m_outDevice',
        self._addressOf(value),
    )

  @m_out.SET
  def _setM_out(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray RCCResourceLibrary::m_out'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_out', value, QByteArray)
    #  writes the data member QByteArray RCCResourceLibrary::m_out
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary5m_out', self._valueOf(value),
    )

  @m_formatVersion.SET
  def _setM_formatVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 RCCResourceLibrary::m_formatVersion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_formatVersion', value, int)
    #  writes the data member quint8 RCCResourceLibrary::m_formatVersion
    self.uglySide.call(
        'ritual_set_18RCCResourceLibrary15m_formatVersion', value,
    )

  @m_noZstd.SET
  def _setM_noZstd(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool RCCResourceLibrary::m_noZstd'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_noZstd', value, bool)
    #  writes the data member bool RCCResourceLibrary::m_noZstd
    self.uglySide.call('ritual_set_18RCCResourceLibrary8m_noZstd', value)

  @overload(Format)
  def setFormat(self, f: Format) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::setFormat(Format f)'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#setFormat

    Parameters
    ----------

    f : Format
      Passed on as its number.
    """
    #  void RCCResourceLibrary::setFormat(Format f)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary9setFormatENS_6FormatE', f.value,
    )

  @overload(QStringList)
  def setInputFiles(self, files: QStringList) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::setInputFiles(const QStringList
    &files)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#setInputFiles

    Parameters
    ----------

    files : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void RCCResourceLibrary::setInputFiles(const QStringList &files)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary13setInputFilesERK5QListI7QStringE',
        self._valueOf(files),
    )

  @overload(bool)
  def setVerbose(self, b: bool) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::setVerbose(bool b)'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#setVerbose

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void RCCResourceLibrary::setVerbose(bool b)
    self.uglySide.call('ritual_ZN18RCCResourceLibrary10setVerboseEb', b)

  @overload(str)
  def setInitName(self, name: str) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::setInitName(const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#setInitName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void RCCResourceLibrary::setInitName(const QString &name)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary11setInitNameERK7QString', name,
    )

  @overload(str)
  def setOutputName(self, name: str) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::setOutputName(const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#setOutputName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void RCCResourceLibrary::setOutputName(const QString &name)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary13setOutputNameERK7QString', name,
    )

  @overload(CompressionAlgorithm)
  def setCompressionAlgorithm(self, algo: CompressionAlgorithm) -> None:
    """
    Calls Qt's 'void
    RCCResourceLibrary::setCompressionAlgorithm(CompressionAlgorithm algo)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#setCompressionAlgorithm

    Parameters
    ----------

    algo : CompressionAlgorithm
      Passed on as its number.
    """
    #  void RCCResourceLibrary::setCompressionAlgorithm(CompressionAlgorithm
    #      algo)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary23setCompressionAlgorithmENS_20Compre'
        'ssionAlgorithmE',
        algo.value,
    )

  @overload(int)
  def setCompressLevel(self, c: int) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::setCompressLevel(int c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#setCompressLevel

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void RCCResourceLibrary::setCompressLevel(int c)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary16setCompressLevelEi', c,
    )

  @overload(int)
  def setCompressThreshold(self, t: int) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::setCompressThreshold(int t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#setCompressThreshold

    Parameters
    ----------

    t : int
      Passed on as it is.
    """
    #  void RCCResourceLibrary::setCompressThreshold(int t)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary20setCompressThresholdEi', t,
    )

  @overload(str)
  def setResourceRoot(self, root: str) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::setResourceRoot(const QString
    &root)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#setResourceRoot

    Parameters
    ----------

    root : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void RCCResourceLibrary::setResourceRoot(const QString &root)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary15setResourceRootERK7QString', root,
    )

  @overload(bool)
  def setUseNameSpace(self, v: bool) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::setUseNameSpace(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#setUseNameSpace

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void RCCResourceLibrary::setUseNameSpace(bool v)
    self.uglySide.call('ritual_ZN18RCCResourceLibrary15setUseNameSpaceEb', v)

  @overload(bool)
  def setNoZstd(self, v: bool) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::setNoZstd(bool v)'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#setNoZstd

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void RCCResourceLibrary::setNoZstd(bool v)
    self.uglySide.call('ritual_ZN18RCCResourceLibrary9setNoZstdEb', v)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def __init__(self, formatVersion: int) -> None:
    """
    Notes what was given, for Qt's
    'RCCResourceLibrary::RCCResourceLibrary(quint8 formatVersion)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#RCCResourceLibrary

    Parameters
    ----------

    formatVersion : int
      Passed on as it is.
    """
    #  RCCResourceLibrary::RCCResourceLibrary(quint8 formatVersion)
    self._noteCreation(RCCResourceLibrary, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN18RCCResourceLibraryC1Eh', formatVersion,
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

  @overload(QIODevice, QIODevice, QIODevice)
  def output(
      self,
      outDevice: QIODevice,
      tempDevice: QIODevice,
      errorDevice: QIODevice,
  ) -> bool:
    """
    Calls Qt's 'bool RCCResourceLibrary::output(QIODevice &outDevice,
    QIODevice &tempDevice, QIODevice &errorDevice)'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#output

    Parameters
    ----------

    outDevice : QIODevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tempDevice : QIODevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    errorDevice : QIODevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool RCCResourceLibrary::output(QIODevice &outDevice, QIODevice
    #      &tempDevice, QIODevice &errorDevice)
    return self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary6outputER9QIODeviceS1_S1_',
        self._addressOf(outDevice), self._addressOf(tempDevice),
        self._addressOf(errorDevice),
    )

  @overload(bool, QIODevice)
  def readFiles(self, listMode: bool, errorDevice: QIODevice) -> bool:
    """
    Calls Qt's 'bool RCCResourceLibrary::readFiles(bool listMode, QIODevice
    &errorDevice)'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#readFiles

    Parameters
    ----------

    listMode : bool
      Passed on as it is.

    errorDevice : QIODevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool RCCResourceLibrary::readFiles(bool listMode, QIODevice
    #      &errorDevice)
    return self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary9readFilesEbR9QIODevice',
        listMode, self._addressOf(errorDevice),
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#reset
    """
    #  void RCCResourceLibrary::reset()
    self.uglySide.call('ritual_ZN18RCCResourceLibrary5resetEv')

  @overload(QIODevice, str)
  @overload(NoneType, str)
  @overload(QIODevice, str, str)
  @overload(NoneType, str, str)
  @overload(QIODevice, str, str, bool)
  @overload(NoneType, str, str, bool)
  def interpretResourceFile(
      self,
      inputDevice: Optional[QIODevice],
      file: str,
      currentPath: str = '',
      listMode: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool RCCResourceLibrary::interpretResourceFile(QIODevice
    *inputDevice, const QString &file, QString currentPath, bool listMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#interpretResourceFile

    Parameters
    ----------

    inputDevice : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    file : str
      Passed on as it is: a QString is made of it for the call.

    currentPath : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    listMode : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool RCCResourceLibrary::interpretResourceFile(QIODevice *inputDevice,
    #      const QString &file, QString currentPath, bool listMode)
    return self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary21interpretResourceFileEP9QIODeviceRK'
        '7QStringS2_b',
        self._addressOf(inputDevice), file, currentPath, listMode,
    )

  def writeHeader(self) -> bool:
    """
    Calls Qt's 'bool RCCResourceLibrary::writeHeader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#writeHeader
    """
    #  bool RCCResourceLibrary::writeHeader()
    return self.uglySide.call('ritual_ZN18RCCResourceLibrary11writeHeaderEv')

  def writeDataBlobs(self) -> bool:
    """
    Calls Qt's 'bool RCCResourceLibrary::writeDataBlobs()'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#writeDataBlobs
    """
    #  bool RCCResourceLibrary::writeDataBlobs()
    return self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary14writeDataBlobsEv',
    )

  def writeDataNames(self) -> bool:
    """
    Calls Qt's 'bool RCCResourceLibrary::writeDataNames()'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#writeDataNames
    """
    #  bool RCCResourceLibrary::writeDataNames()
    return self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary14writeDataNamesEv',
    )

  def writeDataStructure(self) -> bool:
    """
    Calls Qt's 'bool RCCResourceLibrary::writeDataStructure()'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#writeDataStructure
    """
    #  bool RCCResourceLibrary::writeDataStructure()
    return self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary18writeDataStructureEv',
    )

  def writeInitializer(self) -> bool:
    """
    Calls Qt's 'bool RCCResourceLibrary::writeInitializer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#writeInitializer
    """
    #  bool RCCResourceLibrary::writeInitializer()
    return self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary16writeInitializerEv',
    )

  @overload(QByteArray)
  def writeMangleNamespaceFunction(self, name: QByteArray) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::writeMangleNamespaceFunction(const
    QByteArray &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void RCCResourceLibrary::writeMangleNamespaceFunction(const QByteArray
    #      &name)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary28writeMangleNamespaceFunctionERK10QB'
        'yteArray',
        self._valueOf(name),
    )

  @overload(QByteArray)
  def writeAddNamespaceFunction(self, name: QByteArray) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::writeAddNamespaceFunction(const
    QByteArray &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#writeAddNamespaceFunction

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void RCCResourceLibrary::writeAddNamespaceFunction(const QByteArray
    #      &name)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary25writeAddNamespaceFunctionERK10QByte'
        'Array',
        self._valueOf(name),
    )

  @overload(int)
  def writeDecimal(self, value: int) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::writeDecimal(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#writeDecimal

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void RCCResourceLibrary::writeDecimal(int value)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary12writeDecimalEi', value,
    )

  @overload(int)
  def writeHex(self, number: int) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::writeHex(quint8 number)'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#writeHex

    Parameters
    ----------

    number : int
      Passed on as it is.
    """
    #  void RCCResourceLibrary::writeHex(quint8 number)
    self.uglySide.call('ritual_ZN18RCCResourceLibrary8writeHexEh', number)

  @overload(int)
  def write2HexDigits(self, number: int) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::write2HexDigits(quint8 number)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#write2HexDigits

    Parameters
    ----------

    number : int
      Passed on as it is.
    """
    #  void RCCResourceLibrary::write2HexDigits(quint8 number)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary15write2HexDigitsEh', number,
    )

  @overload(int)
  def writeNumber2(self, number: int) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::writeNumber2(quint16 number)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#writeNumber2

    Parameters
    ----------

    number : int
      Passed on as it is.
    """
    #  void RCCResourceLibrary::writeNumber2(quint16 number)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary12writeNumber2Et', number,
    )

  @overload(int)
  def writeNumber4(self, number: int) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::writeNumber4(quint32 number)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#writeNumber4

    Parameters
    ----------

    number : int
      Passed on as it is.
    """
    #  void RCCResourceLibrary::writeNumber4(quint32 number)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary12writeNumber4Ej', number,
    )

  @overload(int)
  def writeNumber8(self, number: int) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::writeNumber8(quint64 number)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#writeNumber8

    Parameters
    ----------

    number : int
      Passed on as it is.
    """
    #  void RCCResourceLibrary::writeNumber8(quint64 number)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary12writeNumber8Ey', number,
    )

  @overload(str)
  def writeChar(self, c: str) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::writeChar(char c)'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#writeChar

    Parameters
    ----------

    c : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.
    """
    #  void RCCResourceLibrary::writeChar(char c)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary9writeCharEc', c.encode('latin-1'),
    )

  @overload(QByteArray)
  def writeByteArray(self, other: QByteArray) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::writeByteArray(const QByteArray
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#writeByteArray

    Parameters
    ----------

    other : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void RCCResourceLibrary::writeByteArray(const QByteArray &a0)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary14writeByteArrayERK10QByteArray',
        self._valueOf(other),
    )

  @overload(bytes)
  def write(self, str: bytes) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::write(const char *a0, int len)'.

    Qt's own words: https://doc.qt.io/qt-6/rccresourcelibrary.html#write

    Parameters
    ----------

    str : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  void RCCResourceLibrary::write(const char *a0, int len)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary5writeEPKci', str, len(str),
    )

  @overload(str)
  @overload(NoneType)
  def writeString(self, s: Optional[str]) -> None:
    """
    Calls Qt's 'void RCCResourceLibrary::writeString(const char *s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/rccresourcelibrary.html#writeString

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void RCCResourceLibrary::writeString(const char *s)
    self.uglySide.call(
        'ritual_ZN18RCCResourceLibrary11writeStringEPKc', self._bytesOf(s),
    )

  @staticmethod
  def addFile(*__, **_) -> Never:
    """
    Qt's 'bool RCCResourceLibrary::addFile(const QString &alias, RCCFileInfo
    file)': the compiler refuses its ritual as it would be written here:
    argument type 'RCCFileInfo' is incomplete.
    """
    raise NotImplementedError(
        "'RCCResourceLibrary.addFile' has no cute function yet. Qt's 'bool "
        "RCCResourceLibrary::addFile(const QString &alias, RCCFileInfo "
        "file)': the compiler refuses its ritual as it would be written "
        "here: argument type 'RCCFileInfo' is incomplete.")

  @staticmethod
  def resourceDataFileMap(*__, **_) -> Never:
    """
    Qt's 'ResourceDataFileMap RCCResourceLibrary::resourceDataFileMap()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'RCCResourceLibrary.resourceDataFileMap' has no cute function yet. "
        "Qt's 'ResourceDataFileMap "
        "RCCResourceLibrary::resourceDataFileMap() const': gives a type "
        "Python has no way to take yet.")
