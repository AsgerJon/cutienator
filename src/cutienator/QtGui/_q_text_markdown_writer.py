"""
QTextMarkdownWriter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextmarkdownwriter_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTextMarkdownWriter to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QTextDocument

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QAbstractItemModel, QTextStream
  from . import QTextBlock, QTextFrame, QTextList
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractItemModel = WAIT['QAbstractItemModel']
  QTextBlock = WAIT['QTextBlock']
  QTextFrame = WAIT['QTextFrame']
  QTextList = WAIT['QTextList']
  QTextStream = WAIT['QTextStream']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextMarkdownWriter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextMarkdownWriter: a plain Python object standing
  in front of one C++ QTextMarkdownWriter.

  C++ hands a QTextMarkdownWriter around as a copy, so every C++
  QTextMarkdownWriter behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextMarkdownWriter that has a ritual and that
  Python can call so far, 7 names in all: 'writeAll', 'writeTable',
  'writeBlock', 'writeFrame', 'writeFrontMatter', 'listInfo',
  'setLinePrefixForBlockQuote'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QTextMarkdownWriter that Python can
  read are attributes, 10 in all: 'm_stream', 'm_features', 'm_linePrefix',
  'm_codeBlockFence', 'm_wrappedLineIndent', 'm_lastListIndent',
  'm_doubleNewlineWritten', 'm_linePrefixWritten', 'm_indentedCodeBlock',
  'm_fencedCodeBlock'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextMarkdownWriter::~QTextMarkdownWriter()': the destructor:
    Python removes its C++ QTextMarkdownWriter by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QTextMarkdownWriter is created at the first use, not by
    'QTextMarkdownWriter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextMarkdownWriter back gives a copy the ritual made
    for Python, in a new cute QTextMarkdownWriter.
  """

  #  The classes Qt writes inside QTextMarkdownWriter, each a class in here
  #  as in C++.

  class ListInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTextMarkdownWriter::ListInfo: a plain Python
    object standing in front of one C++ QTextMarkdownWriter::ListInfo.

    C++ hands a QTextMarkdownWriter::ListInfo around as a copy, so every C++
    QTextMarkdownWriter::ListInfo behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QTextMarkdownWriter::ListInfo yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QTextMarkdownWriter::ListInfo that Python can read are attributes, 1 in
    all: 'loose'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTextMarkdownWriter::ListInfo::~ListInfo()': the destructor:
      Python removes its C++ QTextMarkdownWriter::ListInfo by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QTextMarkdownWriter::ListInfo is created at the first use, not
      by 'QTextMarkdownWriter::ListInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextMarkdownWriter::ListInfo back gives a copy the
      ritual made for Python, in a new cute QTextMarkdownWriter::ListInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextMarkdownWriter::ListInfo'

    #  Qt's '~QTextMarkdownWriter::ListInfo()'. Naming it makes this a value
    #  class: Python owns every C++ QTextMarkdownWriter::ListInfo behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QTextMarkdownWriter8ListInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTextMarkdownWriter::ListInfo, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    loose = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @loose.GET
    def _getLoose(self) -> bool:
      """
      Reads Qt's data member 'bool QTextMarkdownWriter::ListInfo::loose'.
      """
      #  reads the data member bool QTextMarkdownWriter::ListInfo::loose
      return self.uglySide.call(
          'ritual_get_19QTextMarkdownWriter8ListInfo5loose',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @loose.SET
    def _setLoose(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QTextMarkdownWriter::ListInfo::loose'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('loose', value, bool)
      #  writes the data member bool QTextMarkdownWriter::ListInfo::loose
      self.uglySide.call(
          'ritual_set_19QTextMarkdownWriter8ListInfo5loose', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ListInfo:
      """
      Gives a new QTextMarkdownWriter::ListInfo made by Qt's copy
      constructor: a C++ QTextMarkdownWriter::ListInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QTextMarkdownWriter.ListInfo(self)

    def __deepcopy__(self, memo: dict) -> ListInfo:
      """As '__copy__': C++ copies a QTextMarkdownWriter::ListInfo whole."""
      return QTextMarkdownWriter.ListInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QTextMarkdownWriter::ListInfo::ListInfo()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextmarkdownwriter-listinfo.html#ListInfo
      """
      #  QTextMarkdownWriter::ListInfo::ListInfo()
      self._noteCreation(
          QTextMarkdownWriter.ListInfo, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN19QTextMarkdownWriter8ListInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QTextMarkdownWriter.ListInfo) -> None:
      """
      Notes what was given, for Qt's
      'QTextMarkdownWriter::ListInfo::ListInfo(const
      QTextMarkdownWriter::ListInfo &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextmarkdownwriter-listinfo.html#ListInfo

      Parameters
      ----------

      other : QTextMarkdownWriter.ListInfo
        Passed on as a value: Qt reads the C++ QTextMarkdownWriter::ListInfo,
        which stays Python's own.
      """
      #  QTextMarkdownWriter::ListInfo::ListInfo(const
      #      QTextMarkdownWriter::ListInfo &other)
      self._noteCreation(
          QTextMarkdownWriter.ListInfo, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN19QTextMarkdownWriter8ListInfoC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextMarkdownWriter'

  #  Qt's '~QTextMarkdownWriter()'. Naming it makes this a value class:
  #  Python owns every C++ QTextMarkdownWriter behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QTextMarkdownWriterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextMarkdownWriter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_stream = Field()
  m_features = Field()
  m_linePrefix = Field()
  m_codeBlockFence = Field()
  m_wrappedLineIndent = Field()
  m_lastListIndent = Field()
  m_doubleNewlineWritten = Field()
  m_linePrefixWritten = Field()
  m_indentedCodeBlock = Field()
  m_fencedCodeBlock = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_stream.GET
  def _getM_stream(self) -> Optional[QTextStream]:
    """
    Reads Qt's data member 'QTextStream & QTextMarkdownWriter::m_stream'.
    """
    #  reads the data member QTextStream & QTextMarkdownWriter::m_stream
    address = self.uglySide.call('ritual_get_19QTextMarkdownWriter8m_stream')
    from ..QtCore import QTextStream
    return QTextStream._cuteAt(address)

  @m_features.GET
  def _getM_features(self) -> QTextDocument.MarkdownFeatures:
    """
    Reads Qt's data member 'QTextDocument::MarkdownFeatures
    QTextMarkdownWriter::m_features'.
    """
    #  reads the data member QTextDocument::MarkdownFeatures
    #      QTextMarkdownWriter::m_features
    return QTextDocument.MarkdownFeatures(self.uglySide.call(
        'ritual_get_19QTextMarkdownWriter10m_features',
    ))

  @m_linePrefix.GET
  def _getM_linePrefix(self) -> str:
    """
    Reads Qt's data member 'QString QTextMarkdownWriter::m_linePrefix'.
    """
    #  reads the data member QString QTextMarkdownWriter::m_linePrefix
    return self.uglySide.call(
        'ritual_get_19QTextMarkdownWriter12m_linePrefix',
    )

  @m_codeBlockFence.GET
  def _getM_codeBlockFence(self) -> str:
    """
    Reads Qt's data member 'QString QTextMarkdownWriter::m_codeBlockFence'.
    """
    #  reads the data member QString QTextMarkdownWriter::m_codeBlockFence
    return self.uglySide.call(
        'ritual_get_19QTextMarkdownWriter16m_codeBlockFence',
    )

  @m_wrappedLineIndent.GET
  def _getM_wrappedLineIndent(self) -> int:
    """
    Reads Qt's data member 'int QTextMarkdownWriter::m_wrappedLineIndent'.
    """
    #  reads the data member int QTextMarkdownWriter::m_wrappedLineIndent
    return self.uglySide.call(
        'ritual_get_19QTextMarkdownWriter19m_wrappedLineIndent',
    )

  @m_lastListIndent.GET
  def _getM_lastListIndent(self) -> int:
    """
    Reads Qt's data member 'int QTextMarkdownWriter::m_lastListIndent'.
    """
    #  reads the data member int QTextMarkdownWriter::m_lastListIndent
    return self.uglySide.call(
        'ritual_get_19QTextMarkdownWriter16m_lastListIndent',
    )

  @m_doubleNewlineWritten.GET
  def _getM_doubleNewlineWritten(self) -> bool:
    """
    Reads Qt's data member 'bool
    QTextMarkdownWriter::m_doubleNewlineWritten'.
    """
    #  reads the data member bool QTextMarkdownWriter::m_doubleNewlineWritten
    return self.uglySide.call(
        'ritual_get_19QTextMarkdownWriter22m_doubleNewlineWritten',
    )

  @m_linePrefixWritten.GET
  def _getM_linePrefixWritten(self) -> bool:
    """
    Reads Qt's data member 'bool QTextMarkdownWriter::m_linePrefixWritten'.
    """
    #  reads the data member bool QTextMarkdownWriter::m_linePrefixWritten
    return self.uglySide.call(
        'ritual_get_19QTextMarkdownWriter19m_linePrefixWritten',
    )

  @m_indentedCodeBlock.GET
  def _getM_indentedCodeBlock(self) -> bool:
    """
    Reads Qt's data member 'bool QTextMarkdownWriter::m_indentedCodeBlock'.
    """
    #  reads the data member bool QTextMarkdownWriter::m_indentedCodeBlock
    return self.uglySide.call(
        'ritual_get_19QTextMarkdownWriter19m_indentedCodeBlock',
    )

  @m_fencedCodeBlock.GET
  def _getM_fencedCodeBlock(self) -> bool:
    """
    Reads Qt's data member 'bool QTextMarkdownWriter::m_fencedCodeBlock'.
    """
    #  reads the data member bool QTextMarkdownWriter::m_fencedCodeBlock
    return self.uglySide.call(
        'ritual_get_19QTextMarkdownWriter17m_fencedCodeBlock',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_features.SET
  def _setM_features(self, value: QTextDocument.MarkdownFeatures) -> None:
    """
    Writes Qt's data member 'QTextDocument::MarkdownFeatures
    QTextMarkdownWriter::m_features'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTextDocument.MarkdownFeatures):
      raise TypeException(
          'm_features', value, QTextDocument.MarkdownFeatures)
    #  writes the data member QTextDocument::MarkdownFeatures
    #      QTextMarkdownWriter::m_features
    self.uglySide.call(
        'ritual_set_19QTextMarkdownWriter10m_features', value.value,
    )

  @m_linePrefix.SET
  def _setM_linePrefix(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextMarkdownWriter::m_linePrefix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_linePrefix', value, str)
    #  writes the data member QString QTextMarkdownWriter::m_linePrefix
    self.uglySide.call(
        'ritual_set_19QTextMarkdownWriter12m_linePrefix', value,
    )

  @m_codeBlockFence.SET
  def _setM_codeBlockFence(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextMarkdownWriter::m_codeBlockFence'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_codeBlockFence', value, str)
    #  writes the data member QString QTextMarkdownWriter::m_codeBlockFence
    self.uglySide.call(
        'ritual_set_19QTextMarkdownWriter16m_codeBlockFence', value,
    )

  @m_wrappedLineIndent.SET
  def _setM_wrappedLineIndent(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextMarkdownWriter::m_wrappedLineIndent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_wrappedLineIndent', value, int)
    #  writes the data member int QTextMarkdownWriter::m_wrappedLineIndent
    self.uglySide.call(
        'ritual_set_19QTextMarkdownWriter19m_wrappedLineIndent', value,
    )

  @m_lastListIndent.SET
  def _setM_lastListIndent(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextMarkdownWriter::m_lastListIndent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lastListIndent', value, int)
    #  writes the data member int QTextMarkdownWriter::m_lastListIndent
    self.uglySide.call(
        'ritual_set_19QTextMarkdownWriter16m_lastListIndent', value,
    )

  @m_doubleNewlineWritten.SET
  def _setM_doubleNewlineWritten(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QTextMarkdownWriter::m_doubleNewlineWritten'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_doubleNewlineWritten', value, bool)
    #  writes the data member bool
    #      QTextMarkdownWriter::m_doubleNewlineWritten
    self.uglySide.call(
        'ritual_set_19QTextMarkdownWriter22m_doubleNewlineWritten', value,
    )

  @m_linePrefixWritten.SET
  def _setM_linePrefixWritten(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextMarkdownWriter::m_linePrefixWritten'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_linePrefixWritten', value, bool)
    #  writes the data member bool QTextMarkdownWriter::m_linePrefixWritten
    self.uglySide.call(
        'ritual_set_19QTextMarkdownWriter19m_linePrefixWritten', value,
    )

  @m_indentedCodeBlock.SET
  def _setM_indentedCodeBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextMarkdownWriter::m_indentedCodeBlock'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_indentedCodeBlock', value, bool)
    #  writes the data member bool QTextMarkdownWriter::m_indentedCodeBlock
    self.uglySide.call(
        'ritual_set_19QTextMarkdownWriter19m_indentedCodeBlock', value,
    )

  @m_fencedCodeBlock.SET
  def _setM_fencedCodeBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextMarkdownWriter::m_fencedCodeBlock'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_fencedCodeBlock', value, bool)
    #  writes the data member bool QTextMarkdownWriter::m_fencedCodeBlock
    self.uglySide.call(
        'ritual_set_19QTextMarkdownWriter17m_fencedCodeBlock', value,
    )

  @overload(int)
  def setLinePrefixForBlockQuote(self, level: int) -> None:
    """
    Calls Qt's 'void QTextMarkdownWriter::setLinePrefixForBlockQuote(int
    level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownwriter.html

    Parameters
    ----------

    level : int
      Passed on as it is.
    """
    #  void QTextMarkdownWriter::setLinePrefixForBlockQuote(int level)
    self.uglySide.call(
        'ritual_ZN19QTextMarkdownWriter26setLinePrefixForBlockQuoteEi',
        level,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextMarkdownWriter:
    """
    Gives a new QTextMarkdownWriter made by Qt's copy constructor: a C++
    QTextMarkdownWriter of its own, which Python owns, holding what this one
    holds.
    """
    return QTextMarkdownWriter(self)

  def __deepcopy__(self, memo: dict) -> QTextMarkdownWriter:
    """As '__copy__': C++ copies a QTextMarkdownWriter whole."""
    return QTextMarkdownWriter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTextStream, QTextDocument.MarkdownFeatures)
  def __init__(
      self,
      stream: QTextStream,
      features: QTextDocument.MarkdownFeatures,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QTextMarkdownWriter::QTextMarkdownWriter(QTextStream &stream,
    QTextDocument::MarkdownFeatures features)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownwriter.html#QTextMarkdownWriter

    Parameters
    ----------

    stream : QTextStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    features : QTextDocument.MarkdownFeatures
      Passed on as its number.
    """
    #  QTextMarkdownWriter::QTextMarkdownWriter(QTextStream &stream,
    #      QTextDocument::MarkdownFeatures features)
    self._noteCreation(QTextMarkdownWriter, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN19QTextMarkdownWriterC1ER11QTextStream6QFlagsIN13QTextDoc'
        'ument15MarkdownFeatureEE',
        self._addressOf(stream), features.value,
    ))

  @overload(THIS)
  def __init__(self, other: QTextMarkdownWriter) -> None:
    """
    Notes what was given, for Qt's
    'QTextMarkdownWriter::QTextMarkdownWriter(const QTextMarkdownWriter
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownwriter.html#QTextMarkdownWriter

    Parameters
    ----------

    other : QTextMarkdownWriter
      Passed on as a value: Qt reads the C++ QTextMarkdownWriter, which stays
      Python's own.
    """
    #  QTextMarkdownWriter::QTextMarkdownWriter(const QTextMarkdownWriter
    #      &other)
    self._noteCreation(QTextMarkdownWriter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QTextMarkdownWriterC1ERKS_',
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

  @overload(QTextDocument)
  @overload(NoneType)
  def writeAll(self, document: Optional[QTextDocument]) -> bool:
    """
    Calls Qt's 'bool QTextMarkdownWriter::writeAll(const QTextDocument
    *document)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextmarkdownwriter.html#writeAll

    Parameters
    ----------

    document : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QTextMarkdownWriter::writeAll(const QTextDocument *document)
    return self.uglySide.call(
        'ritual_ZN19QTextMarkdownWriter8writeAllEPK13QTextDocument',
        self._addressOf(document),
    )

  @overload(QAbstractItemModel)
  @overload(NoneType)
  def writeTable(self, table: Optional[QAbstractItemModel]) -> None:
    """
    Calls Qt's 'void QTextMarkdownWriter::writeTable(const QAbstractItemModel
    *table)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownwriter.html#writeTable

    Parameters
    ----------

    table : Optional[QAbstractItemModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextMarkdownWriter::writeTable(const QAbstractItemModel *table)
    self.uglySide.call(
        'ritual_ZN19QTextMarkdownWriter10writeTableEPK18QAbstractItemModel',
        self._addressOf(table),
    )

  @overload(QTextBlock, bool, bool, bool)
  def writeBlock(
      self,
      block: QTextBlock,
      table: bool,
      ignoreFormat: bool,
      ignoreEmpty: bool,
  ) -> int:
    """
    Calls Qt's 'int QTextMarkdownWriter::writeBlock(const QTextBlock &block,
    bool table, bool ignoreFormat, bool ignoreEmpty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownwriter.html#writeBlock

    Parameters
    ----------

    block : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.

    table : bool
      Passed on as it is.

    ignoreFormat : bool
      Passed on as it is.

    ignoreEmpty : bool
      Passed on as it is.
    """
    #  int QTextMarkdownWriter::writeBlock(const QTextBlock &block, bool
    #      table, bool ignoreFormat, bool ignoreEmpty)
    return self.uglySide.call(
        'ritual_ZN19QTextMarkdownWriter10writeBlockERK10QTextBlockbbb',
        self._valueOf(block), table, ignoreFormat, ignoreEmpty,
    )

  @overload(QTextFrame)
  @overload(NoneType)
  def writeFrame(self, frame: Optional[QTextFrame]) -> None:
    """
    Calls Qt's 'void QTextMarkdownWriter::writeFrame(const QTextFrame
    *frame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownwriter.html#writeFrame

    Parameters
    ----------

    frame : Optional[QTextFrame]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextMarkdownWriter::writeFrame(const QTextFrame *frame)
    self.uglySide.call(
        'ritual_ZN19QTextMarkdownWriter10writeFrameEPK10QTextFrame',
        self._addressOf(frame),
    )

  @overload(str)
  def writeFrontMatter(self, fm: str) -> None:
    """
    Calls Qt's 'void QTextMarkdownWriter::writeFrontMatter(const QString
    &fm)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownwriter.html#writeFrontMatter

    Parameters
    ----------

    fm : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextMarkdownWriter::writeFrontMatter(const QString &fm)
    self.uglySide.call(
        'ritual_ZN19QTextMarkdownWriter16writeFrontMatterERK7QString', fm,
    )

  @overload(QTextList)
  @overload(NoneType)
  def listInfo(self, list: Optional[QTextList]) -> ListInfo:
    """
    Calls Qt's 'ListInfo QTextMarkdownWriter::listInfo(QTextList *list)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextmarkdownwriter.html#listInfo

    Parameters
    ----------

    list : Optional[QTextList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    ListInfo
      A new cute QTextMarkdownWriter::ListInfo around the copy Qt gave back.
      Python owns it.
    """
    #  ListInfo QTextMarkdownWriter::listInfo(QTextList *list)
    address = self.uglySide.call(
        'ritual_ZN19QTextMarkdownWriter8listInfoEP9QTextList',
        self._addressOf(list),
    )
    return QTextMarkdownWriter.ListInfo._cuteOwning(address)
