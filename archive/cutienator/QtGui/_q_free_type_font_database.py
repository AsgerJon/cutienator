"""
QFreeTypeFontDatabase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfreetypefontdatabase_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QFreeTypeFontDatabase to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from . import QFont, QFontDatabasePrivate, QPlatformFontDatabase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
  from . import QFontDef, QFontEngine, QSupportedWritingSystems
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QFontDef = WAIT['QFontDef']
  QSupportedWritingSystems = WAIT['QSupportedWritingSystems']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFreeTypeFontDatabase(QPlatformFontDatabase):
  """
  The cute side of Qt's QFreeTypeFontDatabase: a plain Python object standing
  in front of one C++ QFreeTypeFontDatabase.

  It is built on the cute 'QPlatformFontDatabase', as Qt's
  QFreeTypeFontDatabase is built on Qt's QPlatformFontDatabase, and has
  everything that class has.

  C++ hands a QFreeTypeFontDatabase around as a copy, so every C++
  QFreeTypeFontDatabase behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFreeTypeFontDatabase that has a ritual and that
  Python can call so far, 8 names in all: 'populateFontDatabase',
  'fontEngine', 'addApplicationFont', 'releaseHandle',
  'supportsVariableApplicationFonts', 'supportsColrv0Fonts',
  'addNamedInstancesForFace', 'addTTFile'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFreeTypeFontDatabase::~QFreeTypeFontDatabase()': the destructor:
    Python removes its C++ QFreeTypeFontDatabase by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QFreeTypeFontDatabase is created at the first use, not by
    'QFreeTypeFontDatabase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFreeTypeFontDatabase back gives a copy the ritual
    made for Python, in a new cute QFreeTypeFontDatabase.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(
      object, int, str, str, QFont.Weight, QFont.Stretch, QFont.Style, bool,
      bool, QSupportedWritingSystems, QByteArray, QByteArray,
  )
  def addNamedInstancesForFace(
      face: object,
      faceIndex: int,
      family: str,
      styleName: str,
      weight: QFont.Weight,
      stretch: QFont.Stretch,
      style: QFont.Style,
      fixedPitch: bool,
      isColor: bool,
      writingSystems: QSupportedWritingSystems,
      fileName: QByteArray,
      fontData: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QFreeTypeFontDatabase::addNamedInstancesForFace(void
    *face, int faceIndex, const QString &family, const QString &styleName,
    QFont::Weight weight, QFont::Stretch stretch, QFont::Style style, bool
    fixedPitch, bool isColor, const QSupportedWritingSystems &writingSystems,
    const QByteArray &fileName, const QByteArray &fontData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfreetypefontdatabase.html

    Parameters
    ----------

    face : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    faceIndex : int
      Passed on as it is.

    family : str
      Passed on as it is: a QString is made of it for the call.

    styleName : str
      Passed on as it is: a QString is made of it for the call.

    weight : QFont.Weight
      Passed on as its number.

    stretch : QFont.Stretch
      Passed on as its number.

    style : QFont.Style
      Passed on as its number.

    fixedPitch : bool
      Passed on as it is.

    isColor : bool
      Passed on as it is.

    writingSystems : QSupportedWritingSystems
      Passed on as a value: Qt reads the C++ QSupportedWritingSystems, which
      stays Python's own.

    fileName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    fontData : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QFreeTypeFontDatabase::addNamedInstancesForFace(void *face, int
    #      faceIndex, const QString &family, const QString &styleName,
    #      QFont::Weight weight, QFont::Stretch stretch, QFont::Style style,
    #      bool fixedPitch, bool isColor, const QSupportedWritingSystems
    #      &writingSystems, const QByteArray &fileName, const QByteArray
    #      &fontData)
    face = CuteMixin._memoryOf(face, None, True)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN21QFreeTypeFontDatabase24addNamedInstancesForFaceEPviRK7Q'
        'StringS3_N5QFont6WeightENS4_7StretchENS4_5StyleEbbRK24QSupportedWr'
        'itingSystemsRK10QByteArraySD_',
        face[0], faceIndex, family, styleName, weight.value, stretch.value,
        style.value, fixedPitch, isColor, CuteMixin._valueOf(writingSystems),
        CuteMixin._valueOf(fileName), CuteMixin._valueOf(fontData),
    )

  @staticmethod
  @overload(QByteArray, QByteArray)
  @overload(QByteArray, QByteArray, QFontDatabasePrivate.ApplicationFont)
  @overload(QByteArray, QByteArray, NoneType)
  def addTTFile(
      fontData: QByteArray,
      file: QByteArray,
      applicationFont: Optional[QFontDatabasePrivate.ApplicationFont] = None,
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QFreeTypeFontDatabase::addTTFile(const QByteArray
    &fontData, const QByteArray &file, QFontDatabasePrivate::ApplicationFont
    *applicationFont)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfreetypefontdatabase.html#addTTFile

    Parameters
    ----------

    fontData : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    file : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    applicationFont : Optional[QFontDatabasePrivate.ApplicationFont]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFreeTypeFontDatabase::addTTFile(const QByteArray
    #      &fontData, const QByteArray &file,
    #      QFontDatabasePrivate::ApplicationFont *applicationFont)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN21QFreeTypeFontDatabase9addTTFileERK10QByteArrayS2_PN20QF'
        'ontDatabasePrivate15ApplicationFontE',
        CuteMixin._valueOf(fontData), CuteMixin._valueOf(file),
        CuteMixin._addressOf(applicationFont),
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFreeTypeFontDatabase'

  #  A C++ QFreeTypeFontDatabase Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFreeTypeFontDatabase'

  #  Qt's '~QFreeTypeFontDatabase()'. Naming it makes this a value class:
  #  Python owns every C++ QFreeTypeFontDatabase behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QFreeTypeFontDatabaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def supportsVariableApplicationFonts(self) -> bool:
    """
    Calls Qt's 'bool
    QFreeTypeFontDatabase::supportsVariableApplicationFonts() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfreetypefontdatabase.html
    """
    #  bool QFreeTypeFontDatabase::supportsVariableApplicationFonts() const
    ritual = (
        'ritual_ZNK21QFreeTypeFontDatabase32supportsVariableApplicationFont'
        'sEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QFreeTypeFontDatabase32supportsVariableApplicati'
          'onFontsEv')
    return self.uglySide.call(ritual)

  def supportsColrv0Fonts(self) -> bool:
    """
    Calls Qt's 'bool QFreeTypeFontDatabase::supportsColrv0Fonts() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfreetypefontdatabase.html#supportsColrv0Fonts
    """
    #  bool QFreeTypeFontDatabase::supportsColrv0Fonts() const
    ritual = 'ritual_ZNK21QFreeTypeFontDatabase19supportsColrv0FontsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QFreeTypeFontDatabase19supportsColrv0FontsEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFreeTypeFontDatabase:
    """
    Gives a new QFreeTypeFontDatabase made by Qt's copy constructor: a C++
    QFreeTypeFontDatabase of its own, which Python owns, holding what this
    one holds.
    """
    return QFreeTypeFontDatabase(self)

  def __deepcopy__(self, memo: dict) -> QFreeTypeFontDatabase:
    """As '__copy__': C++ copies a QFreeTypeFontDatabase whole."""
    return QFreeTypeFontDatabase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QFreeTypeFontDatabase::QFreeTypeFontDatabase()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfreetypefontdatabase.html#QFreeTypeFontDatabase
    """
    #  QFreeTypeFontDatabase::QFreeTypeFontDatabase()
    self._noteCreation(QFreeTypeFontDatabase, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QFreeTypeFontDatabaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QFreeTypeFontDatabase) -> None:
    """
    Notes what was given, for Qt's
    'QFreeTypeFontDatabase::QFreeTypeFontDatabase(const QFreeTypeFontDatabase
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfreetypefontdatabase.html#QFreeTypeFontDatabase

    Parameters
    ----------

    other : QFreeTypeFontDatabase
      Passed on as a value: Qt reads the C++ QFreeTypeFontDatabase, which
      stays Python's own.
    """
    #  QFreeTypeFontDatabase::QFreeTypeFontDatabase(const
    #      QFreeTypeFontDatabase &other)
    self._noteCreation(QFreeTypeFontDatabase, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QFreeTypeFontDatabaseC1ERKS_',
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

  def populateFontDatabase(self) -> None:
    """
    Calls Qt's 'void QFreeTypeFontDatabase::populateFontDatabase()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfreetypefontdatabase.html#populateFontDatabase
    """
    #  void QFreeTypeFontDatabase::populateFontDatabase()
    ritual = 'ritual_ZN21QFreeTypeFontDatabase20populateFontDatabaseEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QFreeTypeFontDatabase20populateFontDatabaseEv'
    self.uglySide.call(ritual)

  @overload(QByteArray, float, QFont.HintingPreference)
  def fontEngine(
      self,
      fontData: QByteArray,
      pixelSize: float,
      hintingPreference: QFont.HintingPreference,
  ) -> Optional[QFontEngine]:
    """
    Calls Qt's 'QFontEngine *QFreeTypeFontDatabase::fontEngine(const
    QByteArray &fontData, qreal pixelSize, QFont::HintingPreference
    hintingPreference)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfreetypefontdatabase.html#fontEngine

    Parameters
    ----------

    fontData : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    pixelSize : float
      Passed on as it is.

    hintingPreference : QFont.HintingPreference
      Passed on as its number.

    Returns
    -------

    Optional[QFontEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontEngine *QFreeTypeFontDatabase::fontEngine(const QByteArray
    #      &fontData, qreal pixelSize, QFont::HintingPreference
    #      hintingPreference)
    ritual = (
        'ritual_ZN21QFreeTypeFontDatabase10fontEngineERK10QByteArraydN5QFon'
        't17HintingPreferenceE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QFreeTypeFontDatabase10fontEngineERK10QByteArrayd'
          'N5QFont17HintingPreferenceE')
    address = self.uglySide.call(
        ritual, self._valueOf(fontData), pixelSize, hintingPreference.value,
    )
    from . import QFontEngine
    return QFontEngine._cuteAt(address)

  @overload(QFontDef, object)
  def fontEngine(
      self,
      fontDef: QFontDef,
      handle: object,
  ) -> Optional[QFontEngine]:
    """
    Calls Qt's 'QFontEngine *QFreeTypeFontDatabase::fontEngine(const QFontDef
    &fontDef, void *handle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfreetypefontdatabase.html#fontEngine

    Parameters
    ----------

    fontDef : QFontDef
      Passed on as a value: Qt reads the C++ QFontDef, which stays Python's
      own.

    handle : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Optional[QFontEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontEngine *QFreeTypeFontDatabase::fontEngine(const QFontDef
    #      &fontDef, void *handle)
    handle = self._memoryOf(handle, None, True)
    ritual = 'ritual_ZN21QFreeTypeFontDatabase10fontEngineERK8QFontDefPv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QFreeTypeFontDatabase10fontEngineERK8QFontDefPv')
    address = self.uglySide.call(ritual, self._valueOf(fontDef), handle[0])
    from . import QFontEngine
    return QFontEngine._cuteAt(address)

  @overload(QByteArray, str)
  @overload(QByteArray, str, QFontDatabasePrivate.ApplicationFont)
  @overload(QByteArray, str, NoneType)
  def addApplicationFont(
      self,
      fontData: QByteArray,
      fileName: str,
      applicationFont: Optional[QFontDatabasePrivate.ApplicationFont] = None,
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QFreeTypeFontDatabase::addApplicationFont(const
    QByteArray &fontData, const QString &fileName,
    QFontDatabasePrivate::ApplicationFont *applicationFont)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfreetypefontdatabase.html#addApplicationFont

    Parameters
    ----------

    fontData : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    applicationFont : Optional[QFontDatabasePrivate.ApplicationFont]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFreeTypeFontDatabase::addApplicationFont(const QByteArray
    #      &fontData, const QString &fileName,
    #      QFontDatabasePrivate::ApplicationFont *applicationFont)
    ritual = (
        'ritual_ZN21QFreeTypeFontDatabase18addApplicationFontERK10QByteArra'
        'yRK7QStringPN20QFontDatabasePrivate15ApplicationFontE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QFreeTypeFontDatabase18addApplicationFontERK10QBy'
          'teArrayRK7QStringPN20QFontDatabasePrivate15ApplicationFontE')
    address = self.uglySide.call(
        ritual,
        self._valueOf(fontData), fileName, self._addressOf(applicationFont),
    )
    return QStringList._cuteOwning(address)

  @overload(object)
  def releaseHandle(self, handle: object) -> None:
    """
    Calls Qt's 'void QFreeTypeFontDatabase::releaseHandle(void *handle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfreetypefontdatabase.html#releaseHandle

    Parameters
    ----------

    handle : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QFreeTypeFontDatabase::releaseHandle(void *handle)
    handle = self._memoryOf(handle, None, True)
    ritual = 'ritual_ZN21QFreeTypeFontDatabase13releaseHandleEPv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QFreeTypeFontDatabase13releaseHandleEPv'
    self.uglySide.call(ritual, handle[0])
