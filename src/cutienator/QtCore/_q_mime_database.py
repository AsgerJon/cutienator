"""
QMimeDatabase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmimedatabase.h, Qt 6.12.0. Changes made here are lost, save
#  'mimeTypeForData', 'mimeTypeForFileNameAndData', written by hand on
#  2026-12-15 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QByteArray, QFileInfo, QIODevice, QMimeType, QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QFileInfo = WAIT['QFileInfo']
  QIODevice = WAIT['QIODevice']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMimeDatabase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMimeDatabase: a plain Python object standing in
  front of one C++ QMimeDatabase.

  Nothing of Qt takes a QMimeDatabase over once a program made it, so the C++
  QMimeDatabase behind a cute one a program made is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes, and its destructor runs then, as it does in C++ at the end of a
  block. One handed to Qt by its address is Python's no more, and is never
  removed by Python.

  What exists
  -----------

  Every function of Qt's QMimeDatabase that has a ritual and that Python can
  call so far, 8 names in all: 'mimeTypeForName', 'mimeTypeForFile',
  'mimeTypesForFileName', 'mimeTypeForData', 'mimeTypeForUrl',
  'mimeTypeForFileNameAndData', 'suffixForFileName', 'allMimeTypes'. It can
  be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMimeDatabase::~QMimeDatabase()': the destructor: Python removes
    its C++ QMimeDatabase by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 15 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QMimeDatabase is created at the first use, not by
    'QMimeDatabase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QMimeDatabase a program made when its cute object
    goes, unless Qt was handed its address. One Qt made and handed out is
    Qt's, and stays.
  """

  #  The enums Qt writes inside QMimeDatabase, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class MatchMode(CuteNum):
    """
    The enum 'QMimeDatabase::MatchMode' of Qt, with the 3 names Qt gives in
    it.
    """

    MatchDefault = Kee[int](0)
    MatchExtension = Kee[int](1)
    MatchContent = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMimeDatabase'

  #  Qt's '~QMimeDatabase()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QMimeDatabase behind a cute one a
  #  program made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN13QMimeDatabaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def mimeTypeForName(self, nameOrAlias: str) -> QMimeType:
    """
    Calls Qt's 'QMimeType QMimeDatabase::mimeTypeForName(const QString
    &nameOrAlias) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimedatabase.html#mimeTypeForName

    Parameters
    ----------

    nameOrAlias : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QMimeType
      A new cute QMimeType around the copy Qt gave back. Python owns it.
    """
    #  QMimeType QMimeDatabase::mimeTypeForName(const QString &nameOrAlias)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13QMimeDatabase15mimeTypeForNameERK7QString', nameOrAlias,
    )
    from . import QMimeType
    return QMimeType._cuteOwning(address)

  @overload(str)
  @overload(str, MatchMode)
  def mimeTypeForFile(
      self,
      fileName: str,
      mode: MatchMode = MatchMode.MatchDefault,
  ) -> QMimeType:
    """
    Calls Qt's 'QMimeType QMimeDatabase::mimeTypeForFile(const QString
    &fileName, MatchMode mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimedatabase.html#mimeTypeForFile

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    mode : MatchMode
      Passed on as its number. May be left out, as in Qt: it is then
      MatchMode.MatchDefault.

    Returns
    -------

    QMimeType
      A new cute QMimeType around the copy Qt gave back. Python owns it.
    """
    #  QMimeType QMimeDatabase::mimeTypeForFile(const QString &fileName,
    #      MatchMode mode) const
    address = self.uglySide.call(
        'ritual_ZNK13QMimeDatabase15mimeTypeForFileERK7QStringNS_9MatchMode'
        'E',
        fileName, mode.value,
    )
    from . import QMimeType
    return QMimeType._cuteOwning(address)

  @overload(QFileInfo)
  @overload(QFileInfo, MatchMode)
  def mimeTypeForFile(
      self,
      fileInfo: QFileInfo,
      mode: MatchMode = MatchMode.MatchDefault,
  ) -> QMimeType:
    """
    Calls Qt's 'QMimeType QMimeDatabase::mimeTypeForFile(const QFileInfo
    &fileInfo, MatchMode mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimedatabase.html#mimeTypeForFile

    Parameters
    ----------

    fileInfo : QFileInfo
      Passed on as a value: Qt reads the C++ QFileInfo, which stays Python's
      own.

    mode : MatchMode
      Passed on as its number. May be left out, as in Qt: it is then
      MatchMode.MatchDefault.

    Returns
    -------

    QMimeType
      A new cute QMimeType around the copy Qt gave back. Python owns it.
    """
    #  QMimeType QMimeDatabase::mimeTypeForFile(const QFileInfo &fileInfo,
    #      MatchMode mode) const
    address = self.uglySide.call(
        'ritual_ZNK13QMimeDatabase15mimeTypeForFileERK9QFileInfoNS_9MatchMo'
        'deE',
        self._valueOf(fileInfo), mode.value,
    )
    from . import QMimeType
    return QMimeType._cuteOwning(address)

  @overload(str)
  def mimeTypesForFileName(self, fileName: str) -> QList[QMimeType]:
    """
    Calls Qt's 'QList<QMimeType> QMimeDatabase::mimeTypesForFileName(const
    QString &fileName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimedatabase.html#mimeTypesForFileName

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[QMimeType]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QMimeType> QMimeDatabase::mimeTypesForFileName(const QString
    #      &fileName) const
    address = self.uglySide.call(
        'ritual_ZNK13QMimeDatabase20mimeTypesForFileNameERK7QString',
        fileName,
    )
    from . import QMimeType
    return QList[QMimeType]._cuteOwning(address)

  @overload(QByteArray)
  def mimeTypeForData(self, data: QByteArray) -> QMimeType:
    """
    Calls Qt's 'QMimeType QMimeDatabase::mimeTypeForData(const QByteArray
    &data) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimedatabase.html#mimeTypeForData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QMimeType
      A new cute QMimeType around the copy Qt gave back. Python owns it.
    """
    #  QMimeType QMimeDatabase::mimeTypeForData(const QByteArray &data) const
    address = self.uglySide.call(
        'ritual_ZNK13QMimeDatabase15mimeTypeForDataERK10QByteArray',
        self._valueOf(data),
    )
    from . import QMimeType
    return QMimeType._cuteOwning(address)

  @overload(QIODevice)
  @overload(NoneType)
  def mimeTypeForData(self, device: Optional[QIODevice]) -> QMimeType:
    """
    Calls Qt's 'QMimeType QMimeDatabase::mimeTypeForData(QIODevice *device)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimedatabase.html#mimeTypeForData

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt reads for the call
      alone: it stays Python's own. None is passed on as no object.

    Returns
    -------

    QMimeType
      A new cute QMimeType around the copy Qt gave back. Python owns it.
    """
    #  QMimeType QMimeDatabase::mimeTypeForData(QIODevice *device) const
    address = self.uglySide.call(
        'ritual_ZNK13QMimeDatabase15mimeTypeForDataEP9QIODevice',
        self._lentAddressOf(device),
    )
    from . import QMimeType
    return QMimeType._cuteOwning(address)

  @overload(QUrl)
  def mimeTypeForUrl(self, url: QUrl) -> QMimeType:
    """
    Calls Qt's 'QMimeType QMimeDatabase::mimeTypeForUrl(const QUrl &url)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimedatabase.html#mimeTypeForUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    QMimeType
      A new cute QMimeType around the copy Qt gave back. Python owns it.
    """
    #  QMimeType QMimeDatabase::mimeTypeForUrl(const QUrl &url) const
    address = self.uglySide.call(
        'ritual_ZNK13QMimeDatabase14mimeTypeForUrlERK4QUrl',
        self._valueOf(url),
    )
    from . import QMimeType
    return QMimeType._cuteOwning(address)

  @overload(str, QIODevice)
  @overload(str, NoneType)
  def mimeTypeForFileNameAndData(
      self,
      fileName: str,
      device: Optional[QIODevice],
  ) -> QMimeType:
    """
    Calls Qt's 'QMimeType QMimeDatabase::mimeTypeForFileNameAndData(const
    QString &fileName, QIODevice *device) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimedatabase.html#mimeTypeForFileNameAndData

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    device : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt reads for the call
      alone: it stays Python's own. None is passed on as no object.

    Returns
    -------

    QMimeType
      A new cute QMimeType around the copy Qt gave back. Python owns it.
    """
    #  QMimeType QMimeDatabase::mimeTypeForFileNameAndData(const QString
    #      &fileName, QIODevice *device) const
    address = self.uglySide.call(
        'ritual_ZNK13QMimeDatabase26mimeTypeForFileNameAndDataERK7QStringP9'
        'QIODevice',
        fileName, self._lentAddressOf(device),
    )
    from . import QMimeType
    return QMimeType._cuteOwning(address)

  @overload(str, QByteArray)
  def mimeTypeForFileNameAndData(
      self,
      fileName: str,
      data: QByteArray,
  ) -> QMimeType:
    """
    Calls Qt's 'QMimeType QMimeDatabase::mimeTypeForFileNameAndData(const
    QString &fileName, const QByteArray &data) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimedatabase.html#mimeTypeForFileNameAndData

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QMimeType
      A new cute QMimeType around the copy Qt gave back. Python owns it.
    """
    #  QMimeType QMimeDatabase::mimeTypeForFileNameAndData(const QString
    #      &fileName, const QByteArray &data) const
    address = self.uglySide.call(
        'ritual_ZNK13QMimeDatabase26mimeTypeForFileNameAndDataERK7QStringRK'
        '10QByteArray',
        fileName, self._valueOf(data),
    )
    from . import QMimeType
    return QMimeType._cuteOwning(address)

  @overload(str)
  def suffixForFileName(self, fileName: str) -> str:
    """
    Calls Qt's 'QString QMimeDatabase::suffixForFileName(const QString
    &fileName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimedatabase.html#suffixForFileName

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMimeDatabase::suffixForFileName(const QString &fileName)
    #      const
    return self.uglySide.call(
        'ritual_ZNK13QMimeDatabase17suffixForFileNameERK7QString', fileName,
    )

  def allMimeTypes(self) -> QList[QMimeType]:
    """
    Calls Qt's 'QList<QMimeType> QMimeDatabase::allMimeTypes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimedatabase.html#allMimeTypes

    Returns
    -------

    QList[QMimeType]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QMimeType> QMimeDatabase::allMimeTypes() const
    address = self.uglySide.call('ritual_ZNK13QMimeDatabase12allMimeTypesEv')
    from . import QMimeType
    return QList[QMimeType]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's 'QMimeDatabase::QMimeDatabase()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmimedatabase.html#QMimeDatabase
    """
    #  QMimeDatabase::QMimeDatabase()
    self._noteCreation(QMimeDatabase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QMimeDatabaseC1Ev',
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
