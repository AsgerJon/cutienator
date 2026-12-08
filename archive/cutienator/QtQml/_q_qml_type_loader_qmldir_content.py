"""
QQmlTypeLoaderQmldirContent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypeloaderqmldircontent_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlTypeLoaderQmldirContent to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQmlDirParser

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QUrl
  from . import QQmlError
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlError = WAIT['QQmlError']
  QUrl = WAIT['QUrl']


class QQmlTypeLoaderQmldirContent(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlTypeLoaderQmldirContent: a plain Python object
  standing in front of one C++ QQmlTypeLoaderQmldirContent.

  C++ hands a QQmlTypeLoaderQmldirContent around as a copy, so every C++
  QQmlTypeLoaderQmldirContent behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlTypeLoaderQmldirContent that has a ritual and
  that Python can call so far, 16 names in all: 'setContent', 'setError',
  'hasContent', 'hasError', 'errors', 'hasTypeNamespace', 'typeNamespace',
  'scripts', 'plugins', 'imports', 'qmldirLocation', 'preferredPath',
  'linkTarget', 'hasRedirection', 'designerSupported', 'hasTypeInfo'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlTypeLoaderQmldirContent that Python can read are attributes, 3 in all:
  'm_parser', 'm_location', 'm_hasContent'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlTypeLoaderQmldirContent
    &QQmlTypeLoaderQmldirContent::operator=(const QQmlTypeLoaderQmldirContent
    &a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QQmlDirComponents QQmlTypeLoaderQmldirContent::components() const':
    gives a type Python has no way to take yet.
  - Qt's 'QQmlTypeLoaderQmldirContent::~QQmlTypeLoaderQmldirContent()': the
    destructor: Python removes its C++ QQmlTypeLoaderQmldirContent by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQmlTypeLoaderQmldirContent is created at the first use, not by
    'QQmlTypeLoaderQmldirContent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlTypeLoaderQmldirContent back gives a copy the
    ritual made for Python, in a new cute QQmlTypeLoaderQmldirContent.
  - Each name of Qt's QQmlTypeLoaderQmldirContent that has no cute function
    yet, 'components', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlTypeLoaderQmldirContent'

  #  Qt's '~QQmlTypeLoaderQmldirContent()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlTypeLoaderQmldirContent behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QQmlTypeLoaderQmldirContentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlTypeLoaderQmldirContent, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_parser = Field()
  m_location = Field()
  m_hasContent = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parser.GET
  def _getM_parser(self) -> QQmlDirParser:
    """
    Reads Qt's data member 'QQmlDirParser
    QQmlTypeLoaderQmldirContent::m_parser' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlTypeLoaderQmldirContent. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlDirParser
    #      QQmlTypeLoaderQmldirContent::m_parser
    address = self.uglySide.call(
        'ritual_get_27QQmlTypeLoaderQmldirContent8m_parser',
    )
    return QQmlDirParser._cuteInside(address, self)

  @m_location.GET
  def _getM_location(self) -> str:
    """
    Reads Qt's data member 'QString QQmlTypeLoaderQmldirContent::m_location'.
    """
    #  reads the data member QString QQmlTypeLoaderQmldirContent::m_location
    return self.uglySide.call(
        'ritual_get_27QQmlTypeLoaderQmldirContent10m_location',
    )

  @m_hasContent.GET
  def _getM_hasContent(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlTypeLoaderQmldirContent::m_hasContent'.
    """
    #  reads the data member bool QQmlTypeLoaderQmldirContent::m_hasContent
    return self.uglySide.call(
        'ritual_get_27QQmlTypeLoaderQmldirContent12m_hasContent',
    )

  def hasContent(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoaderQmldirContent::hasContent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#hasContent
    """
    #  bool QQmlTypeLoaderQmldirContent::hasContent() const
    return self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent10hasContentEv',
    )

  def hasError(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoaderQmldirContent::hasError() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#hasError
    """
    #  bool QQmlTypeLoaderQmldirContent::hasError() const
    return self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent8hasErrorEv',
    )

  @overload(str, QUrl)
  def errors(self, uri: str, url: QUrl) -> QList[QQmlError]:
    """
    Calls Qt's 'QList<QQmlError> QQmlTypeLoaderQmldirContent::errors(const
    QString &uri, const QUrl &url) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#errors

    Parameters
    ----------

    uri : str
      Passed on as it is: a QString is made of it for the call.

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    QList[QQmlError]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlError> QQmlTypeLoaderQmldirContent::errors(const QString
    #      &uri, const QUrl &url) const
    address = self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent6errorsERK7QStringRK4QUrl',
        uri, self._valueOf(url),
    )
    from . import QQmlError
    return QList[QQmlError]._cuteOwning(address)

  def hasTypeNamespace(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoaderQmldirContent::hasTypeNamespace() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#hasTypeNamespace
    """
    #  bool QQmlTypeLoaderQmldirContent::hasTypeNamespace() const
    return self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent16hasTypeNamespaceEv',
    )

  def typeNamespace(self) -> str:
    """
    Calls Qt's 'QString QQmlTypeLoaderQmldirContent::typeNamespace() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#typeNamespace

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlTypeLoaderQmldirContent::typeNamespace() const
    return self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent13typeNamespaceEv',
    )

  def scripts(self) -> QList[QQmlDirParser.Script]:
    """
    Calls Qt's 'QQmlDirScripts QQmlTypeLoaderQmldirContent::scripts() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#scripts

    Returns
    -------

    QList[QQmlDirParser.Script]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QQmlDirScripts QQmlTypeLoaderQmldirContent::scripts() const
    address = self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent7scriptsEv',
    )
    return QList[QQmlDirParser.Script]._cuteOwning(address)

  def plugins(self) -> QList[QQmlDirParser.Plugin]:
    """
    Calls Qt's 'QQmlDirPlugins QQmlTypeLoaderQmldirContent::plugins() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#plugins

    Returns
    -------

    QList[QQmlDirParser.Plugin]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QQmlDirPlugins QQmlTypeLoaderQmldirContent::plugins() const
    address = self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent7pluginsEv',
    )
    return QList[QQmlDirParser.Plugin]._cuteOwning(address)

  def imports(self) -> QList[QQmlDirParser.Import]:
    """
    Calls Qt's 'QQmlDirImports QQmlTypeLoaderQmldirContent::imports() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#imports

    Returns
    -------

    QList[QQmlDirParser.Import]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QQmlDirImports QQmlTypeLoaderQmldirContent::imports() const
    address = self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent7importsEv',
    )
    return QList[QQmlDirParser.Import]._cuteOwning(address)

  def qmldirLocation(self) -> str:
    """
    Calls Qt's 'QString QQmlTypeLoaderQmldirContent::qmldirLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#qmldirLocation

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlTypeLoaderQmldirContent::qmldirLocation() const
    return self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent14qmldirLocationEv',
    )

  def preferredPath(self) -> str:
    """
    Calls Qt's 'QString QQmlTypeLoaderQmldirContent::preferredPath() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#preferredPath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlTypeLoaderQmldirContent::preferredPath() const
    return self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent13preferredPathEv',
    )

  def linkTarget(self) -> str:
    """
    Calls Qt's 'QString QQmlTypeLoaderQmldirContent::linkTarget() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#linkTarget

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlTypeLoaderQmldirContent::linkTarget() const
    return self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent10linkTargetEv',
    )

  def hasRedirection(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoaderQmldirContent::hasRedirection() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#hasRedirection
    """
    #  bool QQmlTypeLoaderQmldirContent::hasRedirection() const
    return self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent14hasRedirectionEv',
    )

  def designerSupported(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoaderQmldirContent::designerSupported() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#designerSupported
    """
    #  bool QQmlTypeLoaderQmldirContent::designerSupported() const
    return self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent17designerSupportedEv',
    )

  def hasTypeInfo(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoaderQmldirContent::hasTypeInfo() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#hasTypeInfo
    """
    #  bool QQmlTypeLoaderQmldirContent::hasTypeInfo() const
    return self.uglySide.call(
        'ritual_ZNK27QQmlTypeLoaderQmldirContent11hasTypeInfoEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parser.SET
  def _setM_parser(self, value: QQmlDirParser) -> None:
    """
    Writes Qt's data member 'QQmlDirParser
    QQmlTypeLoaderQmldirContent::m_parser'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlDirParser):
      raise TypeException('m_parser', value, QQmlDirParser)
    #  writes the data member QQmlDirParser
    #      QQmlTypeLoaderQmldirContent::m_parser
    self.uglySide.call(
        'ritual_set_27QQmlTypeLoaderQmldirContent8m_parser',
        self._valueOf(value),
    )

  @m_location.SET
  def _setM_location(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlTypeLoaderQmldirContent::m_location'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_location', value, str)
    #  writes the data member QString QQmlTypeLoaderQmldirContent::m_location
    self.uglySide.call(
        'ritual_set_27QQmlTypeLoaderQmldirContent10m_location', value,
    )

  @m_hasContent.SET
  def _setM_hasContent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlTypeLoaderQmldirContent::m_hasContent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasContent', value, bool)
    #  writes the data member bool QQmlTypeLoaderQmldirContent::m_hasContent
    self.uglySide.call(
        'ritual_set_27QQmlTypeLoaderQmldirContent12m_hasContent', value,
    )

  @overload(str, str)
  def setContent(self, location: str, content: str) -> None:
    """
    Calls Qt's 'void QQmlTypeLoaderQmldirContent::setContent(const QString
    &location, const QString &content)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#setContent

    Parameters
    ----------

    location : str
      Passed on as it is: a QString is made of it for the call.

    content : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlTypeLoaderQmldirContent::setContent(const QString &location,
    #      const QString &content)
    self.uglySide.call(
        'ritual_ZN27QQmlTypeLoaderQmldirContent10setContentERK7QStringS2_',
        location, content,
    )

  @overload(QQmlError)
  def setError(self, error: QQmlError) -> None:
    """
    Calls Qt's 'void QQmlTypeLoaderQmldirContent::setError(const QQmlError
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html#setError

    Parameters
    ----------

    error : QQmlError
      Passed on as a value: Qt reads the C++ QQmlError, which stays Python's
      own.
    """
    #  void QQmlTypeLoaderQmldirContent::setError(const QQmlError &a0)
    self.uglySide.call(
        'ritual_ZN27QQmlTypeLoaderQmldirContent8setErrorERK9QQmlError',
        self._valueOf(error),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlTypeLoaderQmldirContent:
    """
    Gives a new QQmlTypeLoaderQmldirContent made by Qt's copy constructor: a
    C++ QQmlTypeLoaderQmldirContent of its own, which Python owns, holding
    what this one holds.
    """
    return QQmlTypeLoaderQmldirContent(self)

  def __deepcopy__(self, memo: dict) -> QQmlTypeLoaderQmldirContent:
    """As '__copy__': C++ copies a QQmlTypeLoaderQmldirContent whole."""
    return QQmlTypeLoaderQmldirContent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlTypeLoaderQmldirContent::QQmlTypeLoaderQmldirContent()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html
    """
    #  QQmlTypeLoaderQmldirContent::QQmlTypeLoaderQmldirContent()
    self._noteCreation(QQmlTypeLoaderQmldirContent, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN27QQmlTypeLoaderQmldirContentC1Ev',
    ))

  @overload(THIS)
  def __init__(self, a0: QQmlTypeLoaderQmldirContent) -> None:
    """
    Notes what was given, for Qt's
    'QQmlTypeLoaderQmldirContent::QQmlTypeLoaderQmldirContent(const
    QQmlTypeLoaderQmldirContent &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderqmldircontent.html

    Parameters
    ----------

    a0 : QQmlTypeLoaderQmldirContent
      Passed on as a value: Qt reads the C++ QQmlTypeLoaderQmldirContent,
      which stays Python's own.
    """
    #  QQmlTypeLoaderQmldirContent::QQmlTypeLoaderQmldirContent(const
    #      QQmlTypeLoaderQmldirContent &a0)
    self._noteCreation(QQmlTypeLoaderQmldirContent, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN27QQmlTypeLoaderQmldirContentC1ERKS_',
        self._valueOf(a0),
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

  @staticmethod
  def components(*__, **_) -> Never:
    """
    Qt's 'QQmlDirComponents QQmlTypeLoaderQmldirContent::components() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoaderQmldirContent.components' has no cute function yet. "
        "Qt's 'QQmlDirComponents QQmlTypeLoaderQmldirContent::components() "
        "const': gives a type Python has no way to take yet.")
