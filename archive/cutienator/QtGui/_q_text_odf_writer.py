"""
QTextOdfWriter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextodfwriter_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTextOdfWriter to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QIODevice, QXmlStreamWriter
  from . import QTextBlock, QTextBlockFormat, QTextCharFormat, QTextDocument
  from . import QTextFormat, QTextFragment, QTextFrame, QTextFrameFormat
  from . import QTextListFormat, QTextTableCellFormat, QTextTableFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']
  QTextBlock = WAIT['QTextBlock']
  QTextBlockFormat = WAIT['QTextBlockFormat']
  QTextCharFormat = WAIT['QTextCharFormat']
  QTextDocument = WAIT['QTextDocument']
  QTextFormat = WAIT['QTextFormat']
  QTextFragment = WAIT['QTextFragment']
  QTextFrame = WAIT['QTextFrame']
  QTextFrameFormat = WAIT['QTextFrameFormat']
  QTextListFormat = WAIT['QTextListFormat']
  QTextTableCellFormat = WAIT['QTextTableCellFormat']
  QTextTableFormat = WAIT['QTextTableFormat']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextOdfWriter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextOdfWriter: a plain Python object standing in
  front of one C++ QTextOdfWriter.

  C++ hands a QTextOdfWriter around as a copy, so every C++ QTextOdfWriter
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextOdfWriter that has a ritual and that Python can
  call so far, 14 names in all: 'setCreateArchive', 'createArchive',
  'writeBlock', 'writeFormats', 'writeBlockFormat', 'writeCharacterFormat',
  'writeListFormat', 'writeFrameFormat', 'writeTableFormat',
  'writeTableCellFormat', 'writeFrame', 'writeInlineCharacter',
  'mergeFormats', 'tableCellStyleElement'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QTextOdfWriter that Python
  can read are attributes, 15 in all: 'officeNS', 'textNS', 'styleNS',
  'foNS', 'tableNS', 'drawNS', 'xlinkNS', 'svgNS', 'defaultImageResolution',
  'm_document', 'm_device', 'm_strategy', 'm_createArchive',
  'm_tableFormatsWithBorders', 'm_tableFormatsWithColWidthConstraints'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextOdfWriter::~QTextOdfWriter()': the destructor: Python removes
    its C++ QTextOdfWriter by it, and has no other use for it.
  - Qt's 'writes the data member QOutputStrategy *
    QTextOdfWriter::m_strategy': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  1 of the 18 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QTextOdfWriter is created at the first use, not by
    'QTextOdfWriter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextOdfWriter back gives a copy the ritual made for
    Python, in a new cute QTextOdfWriter.
  - Each name of Qt's QTextOdfWriter that has no cute function yet,
    'writeAll', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QTextTableCellFormat, QTextTableFormat)
  def mergeFormats(
      cell: QTextTableCellFormat,
      table: QTextTableFormat,
  ) -> QTextTableCellFormat:
    """
    Calls Qt's 'QTextTableCellFormat QTextOdfWriter::mergeFormats(const
    QTextTableCellFormat &cell, const QTextTableFormat &table)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextodfwriter.html#mergeFormats

    Parameters
    ----------

    cell : QTextTableCellFormat
      Passed on as a value: Qt reads the C++ QTextTableCellFormat, which
      stays Python's own.

    table : QTextTableFormat
      Passed on as a value: Qt reads the C++ QTextTableFormat, which stays
      Python's own.

    Returns
    -------

    QTextTableCellFormat
      A new cute QTextTableCellFormat around the copy Qt gave back. Python
      owns it.
    """
    #  QTextTableCellFormat QTextOdfWriter::mergeFormats(const
    #      QTextTableCellFormat &cell, const QTextTableFormat &table)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN14QTextOdfWriter12mergeFormatsERK20QTextTableCellFormatRK'
        '16QTextTableFormat',
        CuteMixin._valueOf(cell), CuteMixin._valueOf(table),
    )
    from . import QTextTableCellFormat
    return QTextTableCellFormat._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextOdfWriter'

  #  Qt's '~QTextOdfWriter()'. Naming it makes this a value class: Python
  #  owns every C++ QTextOdfWriter behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QTextOdfWriterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextOdfWriter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  officeNS = Field()
  textNS = Field()
  styleNS = Field()
  foNS = Field()
  tableNS = Field()
  drawNS = Field()
  xlinkNS = Field()
  svgNS = Field()
  defaultImageResolution = Field()
  m_document = Field()
  m_device = Field()
  m_strategy = Field()
  m_createArchive = Field()
  m_tableFormatsWithBorders = Field()
  m_tableFormatsWithColWidthConstraints = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @officeNS.GET
  def _getOfficeNS(self) -> str:
    """
    Reads Qt's data member 'QString QTextOdfWriter::officeNS'.
    """
    #  reads the data member const QString QTextOdfWriter::officeNS
    return self.uglySide.call('ritual_get_14QTextOdfWriter8officeNS')

  @textNS.GET
  def _getTextNS(self) -> str:
    """
    Reads Qt's data member 'QString QTextOdfWriter::textNS'.
    """
    #  reads the data member const QString QTextOdfWriter::textNS
    return self.uglySide.call('ritual_get_14QTextOdfWriter6textNS')

  @styleNS.GET
  def _getStyleNS(self) -> str:
    """
    Reads Qt's data member 'QString QTextOdfWriter::styleNS'.
    """
    #  reads the data member const QString QTextOdfWriter::styleNS
    return self.uglySide.call('ritual_get_14QTextOdfWriter7styleNS')

  @foNS.GET
  def _getFoNS(self) -> str:
    """
    Reads Qt's data member 'QString QTextOdfWriter::foNS'.
    """
    #  reads the data member const QString QTextOdfWriter::foNS
    return self.uglySide.call('ritual_get_14QTextOdfWriter4foNS')

  @tableNS.GET
  def _getTableNS(self) -> str:
    """
    Reads Qt's data member 'QString QTextOdfWriter::tableNS'.
    """
    #  reads the data member const QString QTextOdfWriter::tableNS
    return self.uglySide.call('ritual_get_14QTextOdfWriter7tableNS')

  @drawNS.GET
  def _getDrawNS(self) -> str:
    """
    Reads Qt's data member 'QString QTextOdfWriter::drawNS'.
    """
    #  reads the data member const QString QTextOdfWriter::drawNS
    return self.uglySide.call('ritual_get_14QTextOdfWriter6drawNS')

  @xlinkNS.GET
  def _getXlinkNS(self) -> str:
    """
    Reads Qt's data member 'QString QTextOdfWriter::xlinkNS'.
    """
    #  reads the data member const QString QTextOdfWriter::xlinkNS
    return self.uglySide.call('ritual_get_14QTextOdfWriter7xlinkNS')

  @svgNS.GET
  def _getSvgNS(self) -> str:
    """
    Reads Qt's data member 'QString QTextOdfWriter::svgNS'.
    """
    #  reads the data member const QString QTextOdfWriter::svgNS
    return self.uglySide.call('ritual_get_14QTextOdfWriter5svgNS')

  @defaultImageResolution.GET
  def _getDefaultImageResolution(self) -> int:
    """
    Reads Qt's data member 'int QTextOdfWriter::defaultImageResolution'.
    """
    #  reads the data member const int QTextOdfWriter::defaultImageResolution
    return self.uglySide.call(
        'ritual_get_14QTextOdfWriter22defaultImageResolution',
    )

  @m_document.GET
  def _getM_document(self) -> Optional[QTextDocument]:
    """
    Reads Qt's data member 'const QTextDocument *
    QTextOdfWriter::m_document'.
    """
    #  reads the data member const QTextDocument * QTextOdfWriter::m_document
    address = self.uglySide.call('ritual_get_14QTextOdfWriter10m_document')
    from . import QTextDocument
    return QTextDocument._cuteAt(address)

  @m_device.GET
  def _getM_device(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice * QTextOdfWriter::m_device'.
    """
    #  reads the data member QIODevice * QTextOdfWriter::m_device
    address = self.uglySide.call('ritual_get_14QTextOdfWriter8m_device')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @m_strategy.GET
  def _getM_strategy(self) -> Optional[int]:
    """
    Reads Qt's data member 'QOutputStrategy * QTextOdfWriter::m_strategy'.
    """
    #  reads the data member QOutputStrategy * QTextOdfWriter::m_strategy
    return self.uglySide.call('ritual_get_14QTextOdfWriter10m_strategy')

  @m_createArchive.GET
  def _getM_createArchive(self) -> bool:
    """
    Reads Qt's data member 'bool QTextOdfWriter::m_createArchive'.
    """
    #  reads the data member bool QTextOdfWriter::m_createArchive
    return self.uglySide.call('ritual_get_14QTextOdfWriter15m_createArchive')

  @m_tableFormatsWithBorders.GET
  def _getM_tableFormatsWithBorders(self) -> QSet[int]:
    """
    Reads Qt's data member 'QSet<int>
    QTextOdfWriter::m_tableFormatsWithBorders' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QTextOdfWriter. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<int>
    #      QTextOdfWriter::m_tableFormatsWithBorders
    address = self.uglySide.call(
        'ritual_get_14QTextOdfWriter25m_tableFormatsWithBorders',
    )
    return QSet[int]._cuteInside(address, self)

  @m_tableFormatsWithColWidthConstraints.GET
  def _getM_tableFormatsWithColWidthConstraints(self) -> QSet[int]:
    """
    Reads Qt's data member 'QSet<int>
    QTextOdfWriter::m_tableFormatsWithColWidthConstraints' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QTextOdfWriter. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<int>
    #      QTextOdfWriter::m_tableFormatsWithColWidthConstraints
    address = self.uglySide.call(
        'ritual_get_14QTextOdfWriter37m_tableFormatsWithColWidthConstraints',
    )
    return QSet[int]._cuteInside(address, self)

  def createArchive(self) -> bool:
    """
    Calls Qt's 'bool QTextOdfWriter::createArchive() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextodfwriter.html#createArchive
    """
    #  bool QTextOdfWriter::createArchive() const
    return self.uglySide.call('ritual_ZNK14QTextOdfWriter13createArchiveEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_document.SET
  def _setM_document(self, value: QTextDocument) -> None:
    """
    Writes Qt's data member 'const QTextDocument *
    QTextOdfWriter::m_document'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QTextDocument
    if not isinstance(value, (QTextDocument, NoneType)):
      raise TypeException('m_document', value, QTextDocument, NoneType)
    #  writes the data member const QTextDocument *
    #      QTextOdfWriter::m_document
    self.uglySide.call(
        'ritual_set_14QTextOdfWriter10m_document', self._addressOf(value),
    )

  @m_device.SET
  def _setM_device(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice * QTextOdfWriter::m_device'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('m_device', value, QIODevice, NoneType)
    #  writes the data member QIODevice * QTextOdfWriter::m_device
    self.uglySide.call(
        'ritual_set_14QTextOdfWriter8m_device', self._addressOf(value),
    )

  @m_createArchive.SET
  def _setM_createArchive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextOdfWriter::m_createArchive'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_createArchive', value, bool)
    #  writes the data member bool QTextOdfWriter::m_createArchive
    self.uglySide.call('ritual_set_14QTextOdfWriter15m_createArchive', value)

  @m_tableFormatsWithBorders.SET
  def _setM_tableFormatsWithBorders(self, value: QSet[int]) -> None:
    """
    Writes Qt's data member 'QSet<int>
    QTextOdfWriter::m_tableFormatsWithBorders'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[int](value)
    if not isinstance(value, QSet[int]):
      raise TypeException('m_tableFormatsWithBorders', value, QSet[int])
    #  writes the data member QSet<int>
    #      QTextOdfWriter::m_tableFormatsWithBorders
    self.uglySide.call(
        'ritual_set_14QTextOdfWriter25m_tableFormatsWithBorders',
        self._valueOf(value),
    )

  @m_tableFormatsWithColWidthConstraints.SET
  def _setM_tableFormatsWithColWidthConstraints(
      self,
      value: QSet[int],
  ) -> None:
    """
    Writes Qt's data member 'QSet<int>
    QTextOdfWriter::m_tableFormatsWithColWidthConstraints'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[int](value)
    if not isinstance(value, QSet[int]):
      raise TypeException(
          'm_tableFormatsWithColWidthConstraints', value, QSet[int])
    #  writes the data member QSet<int>
    #      QTextOdfWriter::m_tableFormatsWithColWidthConstraints
    self.uglySide.call(
        'ritual_set_14QTextOdfWriter37m_tableFormatsWithColWidthConstraints',
        self._valueOf(value),
    )

  @overload(bool)
  def setCreateArchive(self, on: bool) -> None:
    """
    Calls Qt's 'void QTextOdfWriter::setCreateArchive(bool on)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextodfwriter.html#setCreateArchive

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QTextOdfWriter::setCreateArchive(bool on)
    self.uglySide.call('ritual_ZN14QTextOdfWriter16setCreateArchiveEb', on)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextOdfWriter:
    """
    Gives a new QTextOdfWriter made by Qt's copy constructor: a C++
    QTextOdfWriter of its own, which Python owns, holding what this one
    holds.
    """
    return QTextOdfWriter(self)

  def __deepcopy__(self, memo: dict) -> QTextOdfWriter:
    """As '__copy__': C++ copies a QTextOdfWriter whole."""
    return QTextOdfWriter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTextDocument, QIODevice)
  @overload(QTextDocument, NoneType)
  def __init__(
      self,
      document: QTextDocument,
      device: Optional[QIODevice],
  ) -> None:
    """
    Notes what was given, for Qt's 'QTextOdfWriter::QTextOdfWriter(const
    QTextDocument &document, QIODevice *device)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextodfwriter.html#QTextOdfWriter

    Parameters
    ----------

    document : QTextDocument
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QTextOdfWriter::QTextOdfWriter(const QTextDocument &document,
    #      QIODevice *device)
    self._noteCreation(QTextOdfWriter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QTextOdfWriterC1ERK13QTextDocumentP9QIODevice',
        self._addressOf(document), self._addressOf(device),
    ))

  @overload(THIS)
  def __init__(self, other: QTextOdfWriter) -> None:
    """
    Notes what was given, for Qt's 'QTextOdfWriter::QTextOdfWriter(const
    QTextOdfWriter &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextodfwriter.html#QTextOdfWriter

    Parameters
    ----------

    other : QTextOdfWriter
      Passed on as a value: Qt reads the C++ QTextOdfWriter, which stays
      Python's own.
    """
    #  QTextOdfWriter::QTextOdfWriter(const QTextOdfWriter &other)
    self._noteCreation(QTextOdfWriter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QTextOdfWriterC1ERKS_', self._valueOf(other),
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

  @overload(QXmlStreamWriter, QTextBlock)
  def writeBlock(self, writer: QXmlStreamWriter, block: QTextBlock) -> None:
    """
    Calls Qt's 'void QTextOdfWriter::writeBlock(QXmlStreamWriter &writer,
    const QTextBlock &block)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextodfwriter.html#writeBlock

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    block : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.
    """
    #  void QTextOdfWriter::writeBlock(QXmlStreamWriter &writer, const
    #      QTextBlock &block)
    self.uglySide.call(
        'ritual_ZN14QTextOdfWriter10writeBlockER16QXmlStreamWriterRK10QText'
        'Block',
        self._addressOf(writer), self._valueOf(block),
    )

  @overload(QXmlStreamWriter, QSet[int])
  def writeFormats(
      self,
      writer: QXmlStreamWriter,
      formatIds: QSet[int],
  ) -> None:
    """
    Calls Qt's 'void QTextOdfWriter::writeFormats(QXmlStreamWriter &writer,
    const QSet<int> &formatIds) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextodfwriter.html#writeFormats

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    formatIds : QSet[int]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QTextOdfWriter::writeFormats(QXmlStreamWriter &writer, const
    #      QSet<int> &formatIds) const
    self.uglySide.call(
        'ritual_ZNK14QTextOdfWriter12writeFormatsER16QXmlStreamWriterRK4QSe'
        'tIiE',
        self._addressOf(writer), self._valueOf(formatIds),
    )

  @overload(QXmlStreamWriter, QTextBlockFormat, int)
  def writeBlockFormat(
      self,
      writer: QXmlStreamWriter,
      format: QTextBlockFormat,
      formatIndex: int,
  ) -> None:
    """
    Calls Qt's 'void QTextOdfWriter::writeBlockFormat(QXmlStreamWriter
    &writer, const QTextBlockFormat &format, int formatIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextodfwriter.html#writeBlockFormat

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    format : QTextBlockFormat
      Passed on as a value: Qt reads the C++ QTextBlockFormat, which stays
      Python's own.

    formatIndex : int
      Passed on as it is.
    """
    #  void QTextOdfWriter::writeBlockFormat(QXmlStreamWriter &writer, const
    #      QTextBlockFormat &format, int formatIndex) const
    self.uglySide.call(
        'ritual_ZNK14QTextOdfWriter16writeBlockFormatER16QXmlStreamWriterRK'
        '16QTextBlockFormati',
        self._addressOf(writer), self._valueOf(format), formatIndex,
    )

  @overload(QXmlStreamWriter, QTextCharFormat, int)
  def writeCharacterFormat(
      self,
      writer: QXmlStreamWriter,
      format: QTextCharFormat,
      formatIndex: int,
  ) -> None:
    """
    Calls Qt's 'void QTextOdfWriter::writeCharacterFormat(QXmlStreamWriter
    &writer, const QTextCharFormat &format, int formatIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextodfwriter.html#writeCharacterFormat

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    format : QTextCharFormat
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own.

    formatIndex : int
      Passed on as it is.
    """
    #  void QTextOdfWriter::writeCharacterFormat(QXmlStreamWriter &writer,
    #      const QTextCharFormat &format, int formatIndex) const
    self.uglySide.call(
        'ritual_ZNK14QTextOdfWriter20writeCharacterFormatER16QXmlStreamWrit'
        'erRK15QTextCharFormati',
        self._addressOf(writer), self._valueOf(format), formatIndex,
    )

  @overload(QXmlStreamWriter, QTextListFormat, int)
  def writeListFormat(
      self,
      writer: QXmlStreamWriter,
      format: QTextListFormat,
      formatIndex: int,
  ) -> None:
    """
    Calls Qt's 'void QTextOdfWriter::writeListFormat(QXmlStreamWriter
    &writer, const QTextListFormat &format, int formatIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextodfwriter.html#writeListFormat

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    format : QTextListFormat
      Passed on as a value: Qt reads the C++ QTextListFormat, which stays
      Python's own.

    formatIndex : int
      Passed on as it is.
    """
    #  void QTextOdfWriter::writeListFormat(QXmlStreamWriter &writer, const
    #      QTextListFormat &format, int formatIndex) const
    self.uglySide.call(
        'ritual_ZNK14QTextOdfWriter15writeListFormatER16QXmlStreamWriterRK1'
        '5QTextListFormati',
        self._addressOf(writer), self._valueOf(format), formatIndex,
    )

  @overload(QXmlStreamWriter, QTextFrameFormat, int)
  def writeFrameFormat(
      self,
      writer: QXmlStreamWriter,
      format: QTextFrameFormat,
      formatIndex: int,
  ) -> None:
    """
    Calls Qt's 'void QTextOdfWriter::writeFrameFormat(QXmlStreamWriter
    &writer, const QTextFrameFormat &format, int formatIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextodfwriter.html#writeFrameFormat

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    format : QTextFrameFormat
      Passed on as a value: Qt reads the C++ QTextFrameFormat, which stays
      Python's own.

    formatIndex : int
      Passed on as it is.
    """
    #  void QTextOdfWriter::writeFrameFormat(QXmlStreamWriter &writer, const
    #      QTextFrameFormat &format, int formatIndex) const
    self.uglySide.call(
        'ritual_ZNK14QTextOdfWriter16writeFrameFormatER16QXmlStreamWriterRK'
        '16QTextFrameFormati',
        self._addressOf(writer), self._valueOf(format), formatIndex,
    )

  @overload(QXmlStreamWriter, QTextTableFormat, int)
  def writeTableFormat(
      self,
      writer: QXmlStreamWriter,
      format: QTextTableFormat,
      formatIndex: int,
  ) -> None:
    """
    Calls Qt's 'void QTextOdfWriter::writeTableFormat(QXmlStreamWriter
    &writer, const QTextTableFormat &format, int formatIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextodfwriter.html#writeTableFormat

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    format : QTextTableFormat
      Passed on as a value: Qt reads the C++ QTextTableFormat, which stays
      Python's own.

    formatIndex : int
      Passed on as it is.
    """
    #  void QTextOdfWriter::writeTableFormat(QXmlStreamWriter &writer, const
    #      QTextTableFormat &format, int formatIndex) const
    self.uglySide.call(
        'ritual_ZNK14QTextOdfWriter16writeTableFormatER16QXmlStreamWriterRK'
        '16QTextTableFormati',
        self._addressOf(writer), self._valueOf(format), formatIndex,
    )

  @overload(QXmlStreamWriter, QTextTableCellFormat, int, QList[QTextFormat])
  def writeTableCellFormat(
      self,
      writer: QXmlStreamWriter,
      format: QTextTableCellFormat,
      formatIndex: int,
      styles: QList[QTextFormat],
  ) -> None:
    """
    Calls Qt's 'void QTextOdfWriter::writeTableCellFormat(QXmlStreamWriter
    &writer, const QTextTableCellFormat &format, int formatIndex, const
    QList<QTextFormat> &styles) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextodfwriter.html#writeTableCellFormat

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    format : QTextTableCellFormat
      Passed on as a value: Qt reads the C++ QTextTableCellFormat, which
      stays Python's own.

    formatIndex : int
      Passed on as it is.

    styles : QList[QTextFormat]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QTextOdfWriter::writeTableCellFormat(QXmlStreamWriter &writer,
    #      const QTextTableCellFormat &format, int formatIndex, const
    #      QList<QTextFormat> &styles) const
    self.uglySide.call(
        'ritual_ZNK14QTextOdfWriter20writeTableCellFormatER16QXmlStreamWrit'
        'erRK20QTextTableCellFormatiRK5QListI11QTextFormatE',
        self._addressOf(writer), self._valueOf(format), formatIndex,
        self._valueOf(styles),
    )

  @overload(QXmlStreamWriter, QTextFrame)
  @overload(QXmlStreamWriter, NoneType)
  def writeFrame(
      self,
      writer: QXmlStreamWriter,
      frame: Optional[QTextFrame],
  ) -> None:
    """
    Calls Qt's 'void QTextOdfWriter::writeFrame(QXmlStreamWriter &writer,
    const QTextFrame *frame)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextodfwriter.html#writeFrame

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    frame : Optional[QTextFrame]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextOdfWriter::writeFrame(QXmlStreamWriter &writer, const
    #      QTextFrame *frame)
    self.uglySide.call(
        'ritual_ZN14QTextOdfWriter10writeFrameER16QXmlStreamWriterPK10QText'
        'Frame',
        self._addressOf(writer), self._addressOf(frame),
    )

  @overload(QXmlStreamWriter, QTextFragment)
  def writeInlineCharacter(
      self,
      writer: QXmlStreamWriter,
      fragment: QTextFragment,
  ) -> None:
    """
    Calls Qt's 'void QTextOdfWriter::writeInlineCharacter(QXmlStreamWriter
    &writer, const QTextFragment &fragment) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextodfwriter.html#writeInlineCharacter

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    fragment : QTextFragment
      Passed on as a value: Qt reads the C++ QTextFragment, which stays
      Python's own.
    """
    #  void QTextOdfWriter::writeInlineCharacter(QXmlStreamWriter &writer,
    #      const QTextFragment &fragment) const
    self.uglySide.call(
        'ritual_ZNK14QTextOdfWriter20writeInlineCharacterER16QXmlStreamWrit'
        'erRK13QTextFragment',
        self._addressOf(writer), self._valueOf(fragment),
    )

  @overload(QXmlStreamWriter, int, QTextTableCellFormat, bool)
  def tableCellStyleElement(
      self,
      writer: QXmlStreamWriter,
      formatIndex: int,
      format: QTextTableCellFormat,
      hasBorder: bool,
  ) -> None:
    """
    Calls Qt's 'void QTextOdfWriter::tableCellStyleElement(QXmlStreamWriter
    &writer, int formatIndex, const QTextTableCellFormat &format, bool
    hasBorder) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextodfwriter.html#tableCellStyleElement

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    formatIndex : int
      Passed on as it is.

    format : QTextTableCellFormat
      Passed on as a value: Qt reads the C++ QTextTableCellFormat, which
      stays Python's own.

    hasBorder : bool
      Passed on as it is.
    """
    #  void QTextOdfWriter::tableCellStyleElement(QXmlStreamWriter &writer,
    #      int formatIndex, const QTextTableCellFormat &format, bool
    #      hasBorder) const
    self.uglySide.call(
        'ritual_ZNK14QTextOdfWriter21tableCellStyleElementER16QXmlStreamWri'
        'teriRK20QTextTableCellFormatb',
        self._addressOf(writer), formatIndex, self._valueOf(format),
        hasBorder,
    )

  @staticmethod
  def writeAll(*__, **_) -> Never:
    """
    Qt's 'bool QTextOdfWriter::writeAll()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file:
    incompatible pointer types assigning to 'QOutputStrategy *' from
    'QZipStreamStrategy *'.
    """
    raise NotImplementedError(
        "'QTextOdfWriter.writeAll' has no cute function yet. Qt's 'bool "
        "QTextOdfWriter::writeAll()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: "
        "incompatible pointer types assigning to 'QOutputStrategy *' from "
        "'QZipStreamStrategy *'.")
