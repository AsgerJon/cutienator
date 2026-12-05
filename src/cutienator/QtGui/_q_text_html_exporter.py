"""
QTextHtmlExporter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextdocument_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QTextHtmlExporter to be private: it declares the class in a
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
from ..QtCore import Qt, QStringList
from . import QTextFormat, QTextFrameFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QTextBlock, QTextCharFormat, QTextDocument, QTextFragment
  from . import QTextFrame, QTextLength, QTextTable
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextBlock = WAIT['QTextBlock']
  QTextCharFormat = WAIT['QTextCharFormat']
  QTextDocument = WAIT['QTextDocument']
  QTextFragment = WAIT['QTextFragment']
  QTextFrame = WAIT['QTextFrame']
  QTextLength = WAIT['QTextLength']
  QTextTable = WAIT['QTextTable']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextHtmlExporter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextHtmlExporter: a plain Python object standing in
  front of one C++ QTextHtmlExporter.

  C++ hands a QTextHtmlExporter around as a copy, so every C++
  QTextHtmlExporter behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextHtmlExporter that has a ritual and that Python
  can call so far, 18 names in all: 'toHtml', 'emitTextFrame', 'emitBlock',
  'emitTable', 'emitFragment', 'emitBlockAttributes', 'emitCharFormatStyle',
  'emitTextLength', 'emitAlignment', 'emitFloatStyle', 'emitMargins',
  'emitAttribute', 'emitFrameStyle', 'emitBorderStyle',
  'emitPageBreakPolicy', 'emitFontFamily', 'emitBackgroundAttribute',
  'findUrlForImage'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QTextHtmlExporter that Python can read are
  attributes, 5 in all: 'html', 'defaultCharFormat', 'doc',
  'fragmentMarkers', 'closingTags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QTextHtmlExporter::emitFrame(const QTextFrame::Iterator
    &frameIt)': names 'QTextFrame::Iterator', which has no cute class yet.
  - Qt's 'QTextHtmlExporter::~QTextHtmlExporter()': the destructor: Python
    removes its C++ QTextHtmlExporter by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTextHtmlExporter is created at the first use, not by
    'QTextHtmlExporter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextHtmlExporter back gives a copy the ritual made
    for Python, in a new cute QTextHtmlExporter.
  - Each name of Qt's QTextHtmlExporter that has no cute function yet,
    'emitFrame', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QTextHtmlExporter, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ExportMode(CuteNum):
    """
    The enum 'QTextHtmlExporter::ExportMode' of Qt, with the 2 names Qt gives
    in it.
    """

    ExportEntireDocument = Kee[int](0)
    ExportFragment = Kee[int](1)

  class FrameType(CuteNum):
    """
    The enum 'QTextHtmlExporter::FrameType' of Qt, with the 3 names Qt gives
    in it.
    """

    TextFrame = Kee[int](0)
    TableFrame = Kee[int](1)
    RootFrame = Kee[int](2)

  class StyleMode(CuteNum):
    """
    The enum 'QTextHtmlExporter::StyleMode' of Qt, with the 2 names Qt gives
    in it.
    """

    EmitStyleTag = Kee[int](0)
    OmitStyleTag = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextHtmlExporter'

  #  What C++ makes a QTextHtmlExporter of, unasked, where a
  #  QTextHtmlExporter is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QTextHtmlExporter is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QTextDocument',)

  #  Qt's '~QTextHtmlExporter()'. Naming it makes this a value class: Python
  #  owns every C++ QTextHtmlExporter behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QTextHtmlExporterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextHtmlExporter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  html = Field()
  defaultCharFormat = Field()
  doc = Field()
  fragmentMarkers = Field()
  closingTags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @html.GET
  def _getHtml(self) -> str:
    """
    Reads Qt's data member 'QString QTextHtmlExporter::html'.
    """
    #  reads the data member QString QTextHtmlExporter::html
    return self.uglySide.call('ritual_get_17QTextHtmlExporter4html')

  @defaultCharFormat.GET
  def _getDefaultCharFormat(self) -> QTextCharFormat:
    """
    Reads Qt's data member 'QTextCharFormat
    QTextHtmlExporter::defaultCharFormat' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QTextHtmlExporter. It keeps this object alive while it is held.
    """
    #  reads the data member QTextCharFormat
    #      QTextHtmlExporter::defaultCharFormat
    address = self.uglySide.call(
        'ritual_get_17QTextHtmlExporter17defaultCharFormat',
    )
    from . import QTextCharFormat
    return QTextCharFormat._cuteInside(address, self)

  @doc.GET
  def _getDoc(self) -> Optional[QTextDocument]:
    """
    Reads Qt's data member 'const QTextDocument * QTextHtmlExporter::doc'.
    """
    #  reads the data member const QTextDocument * QTextHtmlExporter::doc
    address = self.uglySide.call('ritual_get_17QTextHtmlExporter3doc')
    from . import QTextDocument
    return QTextDocument._cuteAt(address)

  @fragmentMarkers.GET
  def _getFragmentMarkers(self) -> bool:
    """
    Reads Qt's data member 'bool QTextHtmlExporter::fragmentMarkers'.
    """
    #  reads the data member bool QTextHtmlExporter::fragmentMarkers
    return self.uglySide.call(
        'ritual_get_17QTextHtmlExporter15fragmentMarkers',
    )

  @closingTags.GET
  def _getClosingTags(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QTextHtmlExporter::closingTags' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextHtmlExporter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QTextHtmlExporter::closingTags
    address = self.uglySide.call(
        'ritual_get_17QTextHtmlExporter11closingTags',
    )
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @html.SET
  def _setHtml(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextHtmlExporter::html'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('html', value, str)
    #  writes the data member QString QTextHtmlExporter::html
    self.uglySide.call('ritual_set_17QTextHtmlExporter4html', value)

  @defaultCharFormat.SET
  def _setDefaultCharFormat(self, value: QTextCharFormat) -> None:
    """
    Writes Qt's data member 'QTextCharFormat
    QTextHtmlExporter::defaultCharFormat'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QTextCharFormat
    if not isinstance(value, QTextCharFormat):
      raise TypeException('defaultCharFormat', value, QTextCharFormat)
    #  writes the data member QTextCharFormat
    #      QTextHtmlExporter::defaultCharFormat
    self.uglySide.call(
        'ritual_set_17QTextHtmlExporter17defaultCharFormat',
        self._valueOf(value),
    )

  @doc.SET
  def _setDoc(self, value: QTextDocument) -> None:
    """
    Writes Qt's data member 'const QTextDocument * QTextHtmlExporter::doc'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTextDocument
    if not isinstance(value, (QTextDocument, NoneType)):
      raise TypeException('doc', value, QTextDocument, NoneType)
    #  writes the data member const QTextDocument * QTextHtmlExporter::doc
    self.uglySide.call(
        'ritual_set_17QTextHtmlExporter3doc', self._addressOf(value),
    )

  @fragmentMarkers.SET
  def _setFragmentMarkers(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextHtmlExporter::fragmentMarkers'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fragmentMarkers', value, bool)
    #  writes the data member bool QTextHtmlExporter::fragmentMarkers
    self.uglySide.call(
        'ritual_set_17QTextHtmlExporter15fragmentMarkers', value,
    )

  @closingTags.SET
  def _setClosingTags(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QTextHtmlExporter::closingTags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('closingTags', value, QStringList)
    #  writes the data member QStringList QTextHtmlExporter::closingTags
    self.uglySide.call(
        'ritual_set_17QTextHtmlExporter11closingTags', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextHtmlExporter:
    """
    Gives a new QTextHtmlExporter made by Qt's copy constructor: a C++
    QTextHtmlExporter of its own, which Python owns, holding what this one
    holds.
    """
    return QTextHtmlExporter(self)

  def __deepcopy__(self, memo: dict) -> QTextHtmlExporter:
    """As '__copy__': C++ copies a QTextHtmlExporter whole."""
    return QTextHtmlExporter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTextDocument)
  @overload(NoneType)
  def __init__(self, _doc: Optional[QTextDocument]) -> None:
    """
    Notes what was given, for Qt's
    'QTextHtmlExporter::QTextHtmlExporter(const QTextDocument *_doc)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#QTextHtmlExporter

    Parameters
    ----------

    _doc : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QTextHtmlExporter::QTextHtmlExporter(const QTextDocument *_doc)
    self._noteCreation(QTextHtmlExporter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QTextHtmlExporterC1EPK13QTextDocument',
        self._addressOf(_doc),
    ))

  @overload(THIS)
  def __init__(self, other: QTextHtmlExporter) -> None:
    """
    Notes what was given, for Qt's
    'QTextHtmlExporter::QTextHtmlExporter(const QTextHtmlExporter &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#QTextHtmlExporter

    Parameters
    ----------

    other : QTextHtmlExporter
      Passed on as a value: Qt reads the C++ QTextHtmlExporter, which stays
      Python's own.
    """
    #  QTextHtmlExporter::QTextHtmlExporter(const QTextHtmlExporter &other)
    self._noteCreation(QTextHtmlExporter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QTextHtmlExporterC1ERKS_', self._valueOf(other),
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

  @overload()
  @overload(ExportMode)
  def toHtml(
      self,
      mode: ExportMode = ExportMode.ExportEntireDocument,
  ) -> str:
    """
    Calls Qt's 'QString QTextHtmlExporter::toHtml(ExportMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlexporter.html#toHtml

    Parameters
    ----------

    mode : ExportMode
      Passed on as its number. May be left out, as in Qt: it is then
      ExportMode.ExportEntireDocument.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextHtmlExporter::toHtml(ExportMode mode)
    return self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter6toHtmlENS_10ExportModeE', mode.value,
    )

  @overload(QTextFrame)
  @overload(NoneType)
  def emitTextFrame(self, frame: Optional[QTextFrame]) -> None:
    """
    Calls Qt's 'void QTextHtmlExporter::emitTextFrame(const QTextFrame
    *frame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitTextFrame

    Parameters
    ----------

    frame : Optional[QTextFrame]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextHtmlExporter::emitTextFrame(const QTextFrame *frame)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter13emitTextFrameEPK10QTextFrame',
        self._addressOf(frame),
    )

  @overload(QTextBlock)
  def emitBlock(self, block: QTextBlock) -> None:
    """
    Calls Qt's 'void QTextHtmlExporter::emitBlock(const QTextBlock &block)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitBlock

    Parameters
    ----------

    block : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.
    """
    #  void QTextHtmlExporter::emitBlock(const QTextBlock &block)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter9emitBlockERK10QTextBlock',
        self._valueOf(block),
    )

  @overload(QTextTable)
  @overload(NoneType)
  def emitTable(self, table: Optional[QTextTable]) -> None:
    """
    Calls Qt's 'void QTextHtmlExporter::emitTable(const QTextTable *table)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitTable

    Parameters
    ----------

    table : Optional[QTextTable]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextHtmlExporter::emitTable(const QTextTable *table)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter9emitTableEPK10QTextTable',
        self._addressOf(table),
    )

  @overload(QTextFragment)
  def emitFragment(self, fragment: QTextFragment) -> None:
    """
    Calls Qt's 'void QTextHtmlExporter::emitFragment(const QTextFragment
    &fragment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitFragment

    Parameters
    ----------

    fragment : QTextFragment
      Passed on as a value: Qt reads the C++ QTextFragment, which stays
      Python's own.
    """
    #  void QTextHtmlExporter::emitFragment(const QTextFragment &fragment)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter12emitFragmentERK13QTextFragment',
        self._valueOf(fragment),
    )

  @overload(QTextBlock)
  def emitBlockAttributes(self, block: QTextBlock) -> None:
    """
    Calls Qt's 'void QTextHtmlExporter::emitBlockAttributes(const QTextBlock
    &block)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitBlockAttributes

    Parameters
    ----------

    block : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.
    """
    #  void QTextHtmlExporter::emitBlockAttributes(const QTextBlock &block)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter19emitBlockAttributesERK10QTextBlock',
        self._valueOf(block),
    )

  @overload(QTextCharFormat)
  def emitCharFormatStyle(self, format: QTextCharFormat) -> bool:
    """
    Calls Qt's 'bool QTextHtmlExporter::emitCharFormatStyle(const
    QTextCharFormat &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitCharFormatStyle

    Parameters
    ----------

    format : QTextCharFormat
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own.
    """
    #  bool QTextHtmlExporter::emitCharFormatStyle(const QTextCharFormat
    #      &format)
    return self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter19emitCharFormatStyleERK15QTextCharFor'
        'mat',
        self._valueOf(format),
    )

  @overload(str, QTextLength)
  @overload(NoneType, QTextLength)
  def emitTextLength(
      self,
      attribute: Optional[str],
      length: QTextLength,
  ) -> None:
    """
    Calls Qt's 'void QTextHtmlExporter::emitTextLength(const char *attribute,
    const QTextLength &length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitTextLength

    Parameters
    ----------

    attribute : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    length : QTextLength
      Passed on as a value: Qt reads the C++ QTextLength, which stays
      Python's own.
    """
    #  void QTextHtmlExporter::emitTextLength(const char *attribute, const
    #      QTextLength &length)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter14emitTextLengthEPKcRK11QTextLength',
        self._bytesOf(attribute), self._valueOf(length),
    )

  @overload(Qt.Alignment)
  def emitAlignment(self, alignment: Qt.Alignment) -> None:
    """
    Calls Qt's 'void QTextHtmlExporter::emitAlignment(Qt::Alignment
    alignment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitAlignment

    Parameters
    ----------

    alignment : Qt.Alignment
      Passed on as its number.
    """
    #  void QTextHtmlExporter::emitAlignment(Qt::Alignment alignment)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter13emitAlignmentE6QFlagsIN2Qt13Alignmen'
        'tFlagEE',
        alignment.value,
    )

  @overload(QTextFrameFormat.Position)
  @overload(QTextFrameFormat.Position, StyleMode)
  def emitFloatStyle(
      self,
      pos: QTextFrameFormat.Position,
      mode: StyleMode = StyleMode.EmitStyleTag,
  ) -> None:
    """
    Calls Qt's 'void
    QTextHtmlExporter::emitFloatStyle(QTextFrameFormat::Position pos,
    StyleMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitFloatStyle

    Parameters
    ----------

    pos : QTextFrameFormat.Position
      Passed on as its number.

    mode : StyleMode
      Passed on as its number. May be left out, as in Qt: it is then
      StyleMode.EmitStyleTag.
    """
    #  void QTextHtmlExporter::emitFloatStyle(QTextFrameFormat::Position pos,
    #      StyleMode mode)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter14emitFloatStyleEN16QTextFrameFormat8P'
        'ositionENS_9StyleModeE',
        pos.value, mode.value,
    )

  @overload(str, str, str, str)
  def emitMargins(
      self,
      top: str,
      bottom: str,
      left: str,
      right: str,
  ) -> None:
    """
    Calls Qt's 'void QTextHtmlExporter::emitMargins(const QString &top, const
    QString &bottom, const QString &left, const QString &right)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitMargins

    Parameters
    ----------

    top : str
      Passed on as it is: a QString is made of it for the call.

    bottom : str
      Passed on as it is: a QString is made of it for the call.

    left : str
      Passed on as it is: a QString is made of it for the call.

    right : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextHtmlExporter::emitMargins(const QString &top, const QString
    #      &bottom, const QString &left, const QString &right)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter11emitMarginsERK7QStringS2_S2_S2_',
        top, bottom, left, right,
    )

  @overload(str, str)
  @overload(NoneType, str)
  def emitAttribute(self, attribute: Optional[str], value: str) -> None:
    """
    Calls Qt's 'void QTextHtmlExporter::emitAttribute(const char *attribute,
    const QString &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitAttribute

    Parameters
    ----------

    attribute : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    value : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextHtmlExporter::emitAttribute(const char *attribute, const
    #      QString &value)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter13emitAttributeEPKcRK7QString',
        self._bytesOf(attribute), value,
    )

  @overload(QTextFrameFormat, FrameType)
  def emitFrameStyle(
      self,
      format: QTextFrameFormat,
      frameType: FrameType,
  ) -> None:
    """
    Calls Qt's 'void QTextHtmlExporter::emitFrameStyle(const QTextFrameFormat
    &format, FrameType frameType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitFrameStyle

    Parameters
    ----------

    format : QTextFrameFormat
      Passed on as a value: Qt reads the C++ QTextFrameFormat, which stays
      Python's own.

    frameType : FrameType
      Passed on as its number.
    """
    #  void QTextHtmlExporter::emitFrameStyle(const QTextFrameFormat &format,
    #      FrameType frameType)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter14emitFrameStyleERK16QTextFrameFormatN'
        'S_9FrameTypeE',
        self._valueOf(format), frameType.value,
    )

  @overload(QTextFrameFormat.BorderStyle)
  def emitBorderStyle(self, style: QTextFrameFormat.BorderStyle) -> None:
    """
    Calls Qt's 'void
    QTextHtmlExporter::emitBorderStyle(QTextFrameFormat::BorderStyle style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitBorderStyle

    Parameters
    ----------

    style : QTextFrameFormat.BorderStyle
      Passed on as its number.
    """
    #  void QTextHtmlExporter::emitBorderStyle(QTextFrameFormat::BorderStyle
    #      style)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter15emitBorderStyleEN16QTextFrameFormat1'
        '1BorderStyleE',
        style.value,
    )

  @overload(QTextFormat.PageBreakFlags)
  def emitPageBreakPolicy(self, policy: QTextFormat.PageBreakFlags) -> None:
    """
    Calls Qt's 'void
    QTextHtmlExporter::emitPageBreakPolicy(QTextFormat::PageBreakFlags
    policy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitPageBreakPolicy

    Parameters
    ----------

    policy : QTextFormat.PageBreakFlags
      Passed on as its number.
    """
    #  void
    #      QTextHtmlExporter::emitPageBreakPolicy(QTextFormat::PageBreakFlags
    #      policy)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter19emitPageBreakPolicyE6QFlagsIN11QText'
        'Format13PageBreakFlagEE',
        policy.value,
    )

  @overload(QStringList)
  def emitFontFamily(self, families: QStringList) -> None:
    """
    Calls Qt's 'void QTextHtmlExporter::emitFontFamily(const QStringList
    &families)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitFontFamily

    Parameters
    ----------

    families : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QTextHtmlExporter::emitFontFamily(const QStringList &families)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter14emitFontFamilyERK5QListI7QStringE',
        self._valueOf(families),
    )

  @overload(QTextFormat)
  def emitBackgroundAttribute(self, format: QTextFormat) -> None:
    """
    Calls Qt's 'void QTextHtmlExporter::emitBackgroundAttribute(const
    QTextFormat &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#emitBackgroundAttribute

    Parameters
    ----------

    format : QTextFormat
      Passed on as a value: Qt reads the C++ QTextFormat, which stays
      Python's own.
    """
    #  void QTextHtmlExporter::emitBackgroundAttribute(const QTextFormat
    #      &format)
    self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter23emitBackgroundAttributeERK11QTextFor'
        'mat',
        self._valueOf(format),
    )

  @overload(QTextDocument, int, bool)
  @overload(NoneType, int, bool)
  def findUrlForImage(
      self,
      doc: Optional[QTextDocument],
      cacheKey: int,
      isPixmap: bool,
  ) -> str:
    """
    Calls Qt's 'QString QTextHtmlExporter::findUrlForImage(const
    QTextDocument *doc, qint64 cacheKey, bool isPixmap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlexporter.html#findUrlForImage

    Parameters
    ----------

    doc : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    cacheKey : int
      Passed on as it is.

    isPixmap : bool
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextHtmlExporter::findUrlForImage(const QTextDocument *doc,
    #      qint64 cacheKey, bool isPixmap)
    return self.uglySide.call(
        'ritual_ZN17QTextHtmlExporter15findUrlForImageEPK13QTextDocumentxb',
        self._addressOf(doc), cacheKey, isPixmap,
    )

  @staticmethod
  def emitFrame(*__, **_) -> Never:
    """
    Qt's 'void QTextHtmlExporter::emitFrame(const QTextFrame::Iterator
    &frameIt)': names 'QTextFrame::Iterator', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QTextHtmlExporter.emitFrame' has no cute function yet. Qt's 'void "
        "QTextHtmlExporter::emitFrame(const QTextFrame::Iterator "
        "&frameIt)': names 'QTextFrame::Iterator', which has no cute class "
        "yet.")
