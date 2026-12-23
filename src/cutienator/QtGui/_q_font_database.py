"""
QFontDatabase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qfontdatabase.h, Qt 6.12.0. Changes made here are lost, save
#  '_refuseCount', 'families', written by hand on 2026-12-23, and
#  '_refuseCount', written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QChar, QList, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
  from . import QFont, QFontInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QFont = WAIT['QFont']
  QFontInfo = WAIT['QFontInfo']


class QFontDatabase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFontDatabase: a plain Python object standing in
  front of one C++ QFontDatabase.

  C++ hands a QFontDatabase around as a copy, so every C++ QFontDatabase
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFontDatabase that has a ritual and that Python can
  call so far, 33 names in all: 'standardSizes', 'writingSystems',
  'families', 'styles', 'pointSizes', 'smoothSizes', 'styleString', 'font',
  'isBitmapScalable', 'isSmoothlyScalable', 'isScalable', 'isFixedPitch',
  'italic', 'bold', 'weight', 'hasFamily', 'isPrivateFamily',
  'writingSystemName', 'writingSystemSample', 'addApplicationFont',
  'addApplicationFontFromData', 'applicationFontFamilies',
  'removeApplicationFont', 'removeAllApplicationFonts',
  'addApplicationFallbackFontFamily', 'removeApplicationFallbackFontFamily',
  'setApplicationFallbackFontFamilies', 'applicationFallbackFontFamilies',
  'addApplicationEmojiFontFamily', 'removeApplicationEmojiFontFamily',
  'setApplicationEmojiFontFamilies', 'applicationEmojiFontFamilies',
  'systemFont'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFontDatabase::~QFontDatabase()': the destructor: Python removes
    its C++ QFontDatabase by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 41 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QFontDatabase is created by 'QFontDatabase(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QFontDatabase back gives a copy the ritual made for
    Python, in a new cute QFontDatabase.
  """

  #  The enums Qt writes inside QFontDatabase, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class SystemFont(CuteNum):
    """
    The enum 'QFontDatabase::SystemFont' of Qt, with the 4 names Qt gives in
    it.
    """

    GeneralFont = Kee[int](0)
    FixedFont = Kee[int](1)
    TitleFont = Kee[int](2)
    SmallestReadableFont = Kee[int](3)

  class WritingSystem(CuteNum):
    """
    The enum 'QFontDatabase::WritingSystem' of Qt, with the 36 names Qt gives
    in it.
    """

    Any = Kee[int](0)
    Latin = Kee[int](1)
    Greek = Kee[int](2)
    Cyrillic = Kee[int](3)
    Armenian = Kee[int](4)
    Hebrew = Kee[int](5)
    Arabic = Kee[int](6)
    Syriac = Kee[int](7)
    Thaana = Kee[int](8)
    Devanagari = Kee[int](9)
    Bengali = Kee[int](10)
    Gurmukhi = Kee[int](11)
    Gujarati = Kee[int](12)
    Oriya = Kee[int](13)
    Tamil = Kee[int](14)
    Telugu = Kee[int](15)
    Kannada = Kee[int](16)
    Malayalam = Kee[int](17)
    Sinhala = Kee[int](18)
    Thai = Kee[int](19)
    Lao = Kee[int](20)
    Tibetan = Kee[int](21)
    Myanmar = Kee[int](22)
    Georgian = Kee[int](23)
    Khmer = Kee[int](24)
    SimplifiedChinese = Kee[int](25)
    TraditionalChinese = Kee[int](26)
    Japanese = Kee[int](27)
    Korean = Kee[int](28)
    Vietnamese = Kee[int](29)
    Symbol = Kee[int](30)
    Other = Kee[int](30)
    Ogham = Kee[int](31)
    Runic = Kee[int](32)
    Nko = Kee[int](33)
    WritingSystemsCount = Kee[int](34)

  #  Qt's 'QList<QFontDatabase::WritingSystem>': the list of
  #  QFontDatabase::WritingSystem, which 'QList[WritingSystem]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QFontDatabase::WritingSystem.
  QList.createSpecialization(
      WritingSystem, 'enum',
      make='ritual_list_make_QFontDatabase__WritingSystem',
      add='ritual_list_add_QFontDatabase__WritingSystem',
      size='ritual_list_size_QFontDatabase__WritingSystem',
      at='ritual_list_at_QFontDatabase__WritingSystem',
      drop='ritual_list_drop_QFontDatabase__WritingSystem',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _refuseCount(system: WritingSystem) -> None:
    """
    Refuses 'WritingSystemsCount', which is no writing system but says how
    many there are: Qt reads what is at that place without a look, past the
    last one. By hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    ValueError
      It is that.
    """
    CuteMixin._refuseNameless(system)
    if system.value == QFontDatabase.WritingSystem.WritingSystemsCount.value:
      infoSpec = """'WritingSystemsCount' is no writing system: it says how
      many there are, and Qt would read past the last one."""
      raise ValueError(' '.join(infoSpec.split()))

  @staticmethod
  def standardSizes() -> QList[int]:
    """
    Calls Qt's 'QList<int> QFontDatabase::standardSizes()'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#standardSizes

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QFontDatabase::standardSizes()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase13standardSizesEv',
    )
    return QList[int]._cuteOwning(address)

  @staticmethod
  @overload()
  def writingSystems() -> QList[WritingSystem]:
    """
    Calls Qt's 'QList<WritingSystem> QFontDatabase::writingSystems()'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#writingSystems

    Returns
    -------

    QList[WritingSystem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<WritingSystem> QFontDatabase::writingSystems()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase14writingSystemsEv',
    )
    return QList[QFontDatabase.WritingSystem]._cuteOwning(address)

  @staticmethod
  @overload(str)
  def writingSystems(family: str) -> QList[WritingSystem]:
    """
    Calls Qt's 'QList<WritingSystem> QFontDatabase::writingSystems(const
    QString &family)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#writingSystems

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[WritingSystem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<WritingSystem> QFontDatabase::writingSystems(const QString
    #      &family)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase14writingSystemsERK7QString',
        family,
    )
    return QList[QFontDatabase.WritingSystem]._cuteOwning(address)

  @staticmethod
  @overload()
  @overload(WritingSystem)
  def families(
      writingSystem: WritingSystem = WritingSystem.Any,
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QFontDatabase::families(WritingSystem
    writingSystem)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#families

    Parameters
    ----------

    writingSystem : WritingSystem
      Passed on as its number. May be left out, as in Qt: it is then
      WritingSystem.Any.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'writingSystem' is 'WritingSystemsCount', which says how many there
      are.
    """
    #  QStringList QFontDatabase::families(WritingSystem writingSystem)
    QFontDatabase._refuseCount(writingSystem)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase8familiesENS_13WritingSystemE',
        writingSystem.value,
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(str)
  def styles(family: str) -> QStringList:
    """
    Calls Qt's 'QStringList QFontDatabase::styles(const QString &family)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#styles

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFontDatabase::styles(const QString &family)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase6stylesERK7QString', family,
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(str)
  @overload(str, str)
  def pointSizes(family: str, style: Optional[str] = None) -> QList[int]:
    """
    Calls Qt's 'QList<int> QFontDatabase::pointSizes(const QString &family,
    const QString &style)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#pointSizes

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    style : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QFontDatabase::pointSizes(const QString &family, const
    #      QString &style)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase10pointSizesERK7QStringS2_',
        family, style,
    )
    return QList[int]._cuteOwning(address)

  @staticmethod
  @overload(str, str)
  def smoothSizes(family: str, style: str) -> QList[int]:
    """
    Calls Qt's 'QList<int> QFontDatabase::smoothSizes(const QString &family,
    const QString &style)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#smoothSizes

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    style : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QFontDatabase::smoothSizes(const QString &family, const
    #      QString &style)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase11smoothSizesERK7QStringS2_',
        family, style,
    )
    return QList[int]._cuteOwning(address)

  @staticmethod
  @overload(QFont)
  def styleString(font: QFont) -> str:
    """
    Calls Qt's 'QString QFontDatabase::styleString(const QFont &font)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#styleString

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFontDatabase::styleString(const QFont &font)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase11styleStringERK5QFont',
        CuteMixin._valueOf(font),
    )

  @staticmethod
  @overload(QFontInfo)
  def styleString(fontInfo: QFontInfo) -> str:
    """
    Calls Qt's 'QString QFontDatabase::styleString(const QFontInfo
    &fontInfo)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#styleString

    Parameters
    ----------

    fontInfo : QFontInfo
      Passed on as a value: Qt reads the C++ QFontInfo, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFontDatabase::styleString(const QFontInfo &fontInfo)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase11styleStringERK9QFontInfo',
        CuteMixin._valueOf(fontInfo),
    )

  @staticmethod
  @overload(str, str, int)
  def font(family: str, style: str, pointSize: int) -> QFont:
    """
    Calls Qt's 'QFont QFontDatabase::font(const QString &family, const
    QString &style, int pointSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#font

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    style : str
      Passed on as it is: a QString is made of it for the call.

    pointSize : int
      Passed on as it is.

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QFontDatabase::font(const QString &family, const QString &style,
    #      int pointSize)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase4fontERK7QStringS2_i',
        family, style, pointSize,
    )
    from . import QFont
    return QFont._cuteOwning(address)

  @staticmethod
  @overload(str)
  @overload(str, str)
  def isBitmapScalable(family: str, style: Optional[str] = None) -> bool:
    """
    Calls Qt's 'bool QFontDatabase::isBitmapScalable(const QString &family,
    const QString &style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html#isBitmapScalable

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    style : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.
    """
    #  bool QFontDatabase::isBitmapScalable(const QString &family, const
    #      QString &style)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase16isBitmapScalableERK7QStringS2_',
        family, style,
    )

  @staticmethod
  @overload(str)
  @overload(str, str)
  def isSmoothlyScalable(family: str, style: Optional[str] = None) -> bool:
    """
    Calls Qt's 'bool QFontDatabase::isSmoothlyScalable(const QString &family,
    const QString &style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html#isSmoothlyScalable

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    style : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.
    """
    #  bool QFontDatabase::isSmoothlyScalable(const QString &family, const
    #      QString &style)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QFontDatabase18isSmoothlyScalableERK7QStringS2_',
        family, style,
    )

  @staticmethod
  @overload(str)
  @overload(str, str)
  def isScalable(family: str, style: Optional[str] = None) -> bool:
    """
    Calls Qt's 'bool QFontDatabase::isScalable(const QString &family, const
    QString &style)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#isScalable

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    style : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.
    """
    #  bool QFontDatabase::isScalable(const QString &family, const QString
    #      &style)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase10isScalableERK7QStringS2_',
        family, style,
    )

  @staticmethod
  @overload(str)
  @overload(str, str)
  def isFixedPitch(family: str, style: Optional[str] = None) -> bool:
    """
    Calls Qt's 'bool QFontDatabase::isFixedPitch(const QString &family, const
    QString &style)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#isFixedPitch

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    style : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.
    """
    #  bool QFontDatabase::isFixedPitch(const QString &family, const QString
    #      &style)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase12isFixedPitchERK7QStringS2_',
        family, style,
    )

  @staticmethod
  @overload(str, str)
  def italic(family: str, style: str) -> bool:
    """
    Calls Qt's 'bool QFontDatabase::italic(const QString &family, const
    QString &style)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#italic

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    style : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFontDatabase::italic(const QString &family, const QString
    #      &style)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase6italicERK7QStringS2_',
        family, style,
    )

  @staticmethod
  @overload(str, str)
  def bold(family: str, style: str) -> bool:
    """
    Calls Qt's 'bool QFontDatabase::bold(const QString &family, const QString
    &style)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#bold

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    style : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFontDatabase::bold(const QString &family, const QString &style)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase4boldERK7QStringS2_',
        family, style,
    )

  @staticmethod
  @overload(str, str)
  def weight(family: str, style: str) -> int:
    """
    Calls Qt's 'int QFontDatabase::weight(const QString &family, const
    QString &style)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#weight

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.

    style : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QFontDatabase::weight(const QString &family, const QString &style)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase6weightERK7QStringS2_',
        family, style,
    )

  @staticmethod
  @overload(str)
  def hasFamily(family: str) -> bool:
    """
    Calls Qt's 'bool QFontDatabase::hasFamily(const QString &family)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#hasFamily

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFontDatabase::hasFamily(const QString &family)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase9hasFamilyERK7QString', family,
    )

  @staticmethod
  @overload(str)
  def isPrivateFamily(family: str) -> bool:
    """
    Calls Qt's 'bool QFontDatabase::isPrivateFamily(const QString &family)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#isPrivateFamily

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFontDatabase::isPrivateFamily(const QString &family)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase15isPrivateFamilyERK7QString',
        family,
    )

  @staticmethod
  @overload(WritingSystem)
  def writingSystemName(writingSystem: WritingSystem) -> str:
    """
    Calls Qt's 'QString QFontDatabase::writingSystemName(WritingSystem
    writingSystem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html#writingSystemName

    Parameters
    ----------

    writingSystem : WritingSystem
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFontDatabase::writingSystemName(WritingSystem writingSystem)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QFontDatabase17writingSystemNameENS_13WritingSystemE',
        writingSystem.value,
    )

  @staticmethod
  @overload(WritingSystem)
  def writingSystemSample(writingSystem: WritingSystem) -> str:
    """
    Calls Qt's 'QString QFontDatabase::writingSystemSample(WritingSystem
    writingSystem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html#writingSystemSample

    Parameters
    ----------

    writingSystem : WritingSystem
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFontDatabase::writingSystemSample(WritingSystem
    #      writingSystem)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QFontDatabase19writingSystemSampleENS_13WritingSystemE',
        writingSystem.value,
    )

  @staticmethod
  @overload(str)
  def addApplicationFont(fileName: str) -> int:
    """
    Calls Qt's 'int QFontDatabase::addApplicationFont(const QString
    &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html#addApplicationFont

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QFontDatabase::addApplicationFont(const QString &fileName)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase18addApplicationFontERK7QString',
        fileName,
    )

  @staticmethod
  @overload(QByteArray)
  def addApplicationFontFromData(fontData: QByteArray) -> int:
    """
    Calls Qt's 'int QFontDatabase::addApplicationFontFromData(const
    QByteArray &fontData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html#addApplicationFontFromData

    Parameters
    ----------

    fontData : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  int QFontDatabase::addApplicationFontFromData(const QByteArray
    #      &fontData)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QFontDatabase26addApplicationFontFromDataERK10QByteArra'
        'y',
        CuteMixin._valueOf(fontData),
    )

  @staticmethod
  @overload(int)
  def applicationFontFamilies(id: int) -> QStringList:
    """
    Calls Qt's 'QStringList QFontDatabase::applicationFontFamilies(int id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html#applicationFontFamilies

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFontDatabase::applicationFontFamilies(int id)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase23applicationFontFamiliesEi', id,
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(int)
  def removeApplicationFont(id: int) -> bool:
    """
    Calls Qt's 'bool QFontDatabase::removeApplicationFont(int id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html#removeApplicationFont

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  bool QFontDatabase::removeApplicationFont(int id)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase21removeApplicationFontEi', id,
    )

  @staticmethod
  def removeAllApplicationFonts() -> bool:
    """
    Calls Qt's 'bool QFontDatabase::removeAllApplicationFonts()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html#removeAllApplicationFonts
    """
    #  bool QFontDatabase::removeAllApplicationFonts()
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase25removeAllApplicationFontsEv',
    )

  @staticmethod
  @overload(QChar.Script, str)
  def addApplicationFallbackFontFamily(
      script: QChar.Script,
      familyName: str,
  ) -> None:
    """
    Calls Qt's 'void
    QFontDatabase::addApplicationFallbackFontFamily(QChar::Script script,
    const QString &familyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html

    Parameters
    ----------

    script : QChar.Script
      Passed on as its number.

    familyName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFontDatabase::addApplicationFallbackFontFamily(QChar::Script
    #      script, const QString &familyName)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QFontDatabase32addApplicationFallbackFontFamilyEN5QChar'
        '6ScriptERK7QString',
        script.value, familyName,
    )

  @staticmethod
  @overload(QChar.Script, str)
  def removeApplicationFallbackFontFamily(
      script: QChar.Script,
      familyName: str,
  ) -> bool:
    """
    Calls Qt's 'bool
    QFontDatabase::removeApplicationFallbackFontFamily(QChar::Script script,
    const QString &familyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html

    Parameters
    ----------

    script : QChar.Script
      Passed on as its number.

    familyName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFontDatabase::removeApplicationFallbackFontFamily(QChar::Script
    #      script, const QString &familyName)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QFontDatabase35removeApplicationFallbackFontFamilyEN5QC'
        'har6ScriptERK7QString',
        script.value, familyName,
    )

  @staticmethod
  @overload(QChar.Script, QStringList)
  def setApplicationFallbackFontFamilies(
      script: QChar.Script,
      familyNames: QStringList,
  ) -> None:
    """
    Calls Qt's 'void
    QFontDatabase::setApplicationFallbackFontFamilies(QChar::Script a0, const
    QStringList &familyNames)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html

    Parameters
    ----------

    script : QChar.Script
      Passed on as its number.

    familyNames : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFontDatabase::setApplicationFallbackFontFamilies(QChar::Script
    #      a0, const QStringList &familyNames)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QFontDatabase34setApplicationFallbackFontFamiliesEN5QCh'
        'ar6ScriptERK5QListI7QStringE',
        script.value, CuteMixin._valueOf(familyNames),
    )

  @staticmethod
  @overload(QChar.Script)
  def applicationFallbackFontFamilies(script: QChar.Script) -> QStringList:
    """
    Calls Qt's 'QStringList
    QFontDatabase::applicationFallbackFontFamilies(QChar::Script script)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html#applicationFallbackFontFamilies

    Parameters
    ----------

    script : QChar.Script
      Passed on as its number.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList
    #      QFontDatabase::applicationFallbackFontFamilies(QChar::Script
    #      script)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QFontDatabase31applicationFallbackFontFamiliesEN5QChar6'
        'ScriptE',
        script.value,
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(str)
  def addApplicationEmojiFontFamily(familyName: str) -> None:
    """
    Calls Qt's 'void QFontDatabase::addApplicationEmojiFontFamily(const
    QString &familyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html#addApplicationEmojiFontFamily

    Parameters
    ----------

    familyName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFontDatabase::addApplicationEmojiFontFamily(const QString
    #      &familyName)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QFontDatabase29addApplicationEmojiFontFamilyERK7QString',
        familyName,
    )

  @staticmethod
  @overload(str)
  def removeApplicationEmojiFontFamily(familyName: str) -> bool:
    """
    Calls Qt's 'bool QFontDatabase::removeApplicationEmojiFontFamily(const
    QString &familyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html

    Parameters
    ----------

    familyName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFontDatabase::removeApplicationEmojiFontFamily(const QString
    #      &familyName)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QFontDatabase32removeApplicationEmojiFontFamilyERK7QStr'
        'ing',
        familyName,
    )

  @staticmethod
  @overload(QStringList)
  def setApplicationEmojiFontFamilies(familyNames: QStringList) -> None:
    """
    Calls Qt's 'void QFontDatabase::setApplicationEmojiFontFamilies(const
    QStringList &familyNames)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html#setApplicationEmojiFontFamilies

    Parameters
    ----------

    familyNames : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFontDatabase::setApplicationEmojiFontFamilies(const QStringList
    #      &familyNames)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QFontDatabase31setApplicationEmojiFontFamiliesERK5QList'
        'I7QStringE',
        CuteMixin._valueOf(familyNames),
    )

  @staticmethod
  def applicationEmojiFontFamilies() -> QStringList:
    """
    Calls Qt's 'QStringList QFontDatabase::applicationEmojiFontFamilies()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdatabase.html#applicationEmojiFontFamilies

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFontDatabase::applicationEmojiFontFamilies()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase28applicationEmojiFontFamiliesEv',
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(SystemFont)
  def systemFont(type: SystemFont) -> QFont:
    """
    Calls Qt's 'QFont QFontDatabase::systemFont(SystemFont type)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#systemFont

    Parameters
    ----------

    type : SystemFont
      Passed on as its number.

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QFontDatabase::systemFont(SystemFont type)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabase10systemFontENS_10SystemFontE',
        type.value,
    )
    from . import QFont
    return QFont._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFontDatabase'

  #  Qt's '~QFontDatabase()'. Naming it makes this a value class: Python owns
  #  every C++ QFontDatabase behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QFontDatabaseD1Ev'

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

  def __copy__(self) -> QFontDatabase:
    """
    Gives a new QFontDatabase made by Qt's copy constructor: a C++
    QFontDatabase of its own, which Python owns, holding what this one holds.
    """
    return QFontDatabase(self)

  def __deepcopy__(self, memo: dict) -> QFontDatabase:
    """As '__copy__': C++ copies a QFontDatabase whole."""
    return QFontDatabase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QFontDatabase::QFontDatabase()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#QFontDatabase
    """
    #  QFontDatabase::QFontDatabase()
    self._noteCreation(QFontDatabase, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QFontDatabase) -> None:
    """
    Calls Qt's 'QFontDatabase::QFontDatabase(const QFontDatabase &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qfontdatabase.html#QFontDatabase

    Parameters
    ----------

    other : QFontDatabase
      Passed on as a value: Qt reads the C++ QFontDatabase, which stays
      Python's own.
    """
    #  QFontDatabase::QFontDatabase(const QFontDatabase &other)
    self._noteCreation(QFontDatabase, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QFontDatabaseC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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
