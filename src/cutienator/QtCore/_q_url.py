"""
QUrl binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qurl.h,
#  Qt 6.12.0. Changes made here are lost, save '_formattingOf', 'url',
#  'toString', 'toDisplayString', 'adjusted', 'toEncoded', 'matches',
#  'toStringList', written by hand on 2026-12-01 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT, CuteJoin
from ..occult import Rituals
from . import QHash, QList, QMultiMap, QSet, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QByteArray, QByteArrayView, QUrlQuery
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QUrlQuery = WAIT['QUrlQuery']


class QUrl(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QUrl: a plain Python object standing in front of one
  C++ QUrl.

  C++ hands a QUrl around as a copy, so every C++ QUrl behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QUrl that has a ritual and that Python can call so
  far, 53 names in all: 'swap', 'setUrl', 'fromEncoded', 'fromUserInput',
  'isValid', 'errorString', 'isEmpty', 'clear', 'setScheme', 'scheme',
  'setAuthority', 'authority', 'setUserInfo', 'userInfo', 'setUserName',
  'userName', 'setPassword', 'password', 'setHost', 'host', 'setPort',
  'port', 'setPath', 'path', 'fileName', 'hasQuery', 'setQuery', 'query',
  'hasFragment', 'fragment', 'setFragment', 'resolved', 'isRelative',
  'isParentOf', 'isLocalFile', 'fromLocalFile', 'toLocalFile', 'detach',
  'isDetached', 'fromPercentEncoding', 'toPercentEncoding', 'fromAce',
  'toAce', 'idnWhitelist', 'fromStringList', 'setIdnWhitelist', '__eq__',
  '__ne__', '__lt__', '__gt__', '__le__', '__ge__', 'detachToClear'. It can
  be made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QUrl that Python can read are attributes, 1 in all: 'd'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUrl &QUrl::operator=(const QUrl &copy)': assignment: Python binds
    a name and has no operator for it.
  - Qt's 'QUrl &QUrl::operator=(const QString &url)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QUrl::QUrl(QUrl &&other)': takes a type Python has no way to hand
    over yet.
  - Qt's 'QUrl &QUrl::operator=(QUrl &&other)': assignment: Python binds a
    name and has no operator for it.
  - Qt's 'QUrl::~QUrl()': the destructor: Python removes its C++ QUrl by it,
    and has no other use for it.
  - Qt's 'QString QUrl::url(FormattingOptions options) const': takes a type
    Python has no way to hand over yet.
  - Qt's 'QString QUrl::toString(FormattingOptions options) const': takes a
    type Python has no way to hand over yet.
  - Qt's 'QString QUrl::toDisplayString(FormattingOptions options) const':
    takes a type Python has no way to hand over yet.
  - Qt's 'QUrl QUrl::adjusted(FormattingOptions options) const': takes a type
    Python has no way to hand over yet.
  - Qt's 'QByteArray QUrl::toEncoded(FormattingOptions options) const': takes
    a type Python has no way to hand over yet.
  - Qt's 'bool QUrl::matches(const QUrl &url, FormattingOptions options)
    const': takes a type Python has no way to hand over yet.
  - Qt's 'QStringList QUrl::toStringList(const QList<QUrl> &uris,
    FormattingOptions options)': takes a type Python has no way to hand over
    yet.
  - Qt's 'DataPtr &QUrl::data_ptr()': gives 'QUrlPrivate *', which has no
    cute class yet.
  - Qt's 'writes the data member QUrlPrivate * QUrl::d': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QUrl is created at the first use, not by 'QUrl(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUrl back gives a copy the ritual made for Python, in
    a new cute QUrl.
  - Each name of Qt's QUrl that has no cute function yet, 'adjusted',
    'data_ptr', 'matches', 'toDisplayString', 'toEncoded', 'toString',
    'toStringList', 'url', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QUrl, each a class in here as in C++, and the
  #  names Qt has for the combinations of its flags enums.

  class AceProcessingOption(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QUrl::AceProcessingOption' of Qt, with the 2 names Qt
    gives in it. Qt names the type of its combinations
    'QUrl::AceProcessingOptions'.
    """

    IgnoreIDNWhitelist = 0x1
    AceTransitionalProcessing = 0x2

  AceProcessingOptions = AceProcessingOption

  class ComponentFormattingOption(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QUrl::ComponentFormattingOption' of Qt, with the 8 names
    Qt gives in it. Qt names the type of its combinations
    'QUrl::ComponentFormattingOptions'.
    """

    PrettyDecoded = 0x0
    EncodeSpaces = 0x100000
    EncodeUnicode = 0x200000
    EncodeDelimiters = 0xc00000
    EncodeReserved = 0x1000000
    DecodeReserved = 0x2000000
    FullyEncoded = 0x1f00000
    FullyDecoded = 0x7f00000

  ComponentFormattingOptions = ComponentFormattingOption

  class ParsingMode(CuteNum):
    """
    The enum 'QUrl::ParsingMode' of Qt, with the 3 names Qt gives in it.
    """

    TolerantMode = Kee[int](0)
    StrictMode = Kee[int](1)
    DecodedMode = Kee[int](2)

  class UrlFormattingOption(CuteNum):
    """
    The enum 'QUrl::UrlFormattingOption' of Qt, with the 13 names Qt gives in
    it.
    """

    NULL = Kee[int](0)
    RemoveScheme = Kee[int](1)
    RemovePassword = Kee[int](2)
    RemoveUserInfo = Kee[int](6)
    RemovePort = Kee[int](8)
    RemoveAuthority = Kee[int](30)
    RemovePath = Kee[int](32)
    RemoveQuery = Kee[int](64)
    RemoveFragment = Kee[int](128)
    PreferLocalFile = Kee[int](512)
    StripTrailingSlash = Kee[int](1024)
    RemoveFilename = Kee[int](2048)
    NormalizePathSegments = Kee[int](4096)

  class UserInputResolutionOption(CuteFlags):
    """
    The flags enum 'QUrl::UserInputResolutionOption' of Qt, with the 2 names
    Qt gives in it. Qt names the type of its combinations
    'QUrl::UserInputResolutionOptions'.
    """

    DefaultResolution = 0x0
    AssumeLocalFile = 0x1

  UserInputResolutionOptions = UserInputResolutionOption

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArrayView)
  @overload(QByteArrayView, ParsingMode)
  def fromEncoded(
      input: QByteArrayView,
      mode: ParsingMode = ParsingMode.TolerantMode,
  ) -> QUrl:
    """
    Calls Qt's 'QUrl QUrl::fromEncoded(QByteArrayView input, ParsingMode
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#fromEncoded

    Parameters
    ----------

    input : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    mode : ParsingMode
      Passed on as its number. May be left out, as in Qt: it is then
      ParsingMode.TolerantMode.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QUrl::fromEncoded(QByteArrayView input, ParsingMode mode)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN4QUrl11fromEncodedE14QByteArrayViewNS_11ParsingModeE',
        CuteMixin._valueOf(input), mode.value,
    )
    return QUrl._cuteOwning(address)

  @staticmethod
  @overload(str)
  @overload(str, str)
  @overload(str, str, UserInputResolutionOptions)
  def fromUserInput(
      userInput: str,
      workingDirectory: str = '',
      options: UserInputResolutionOptions = (
          UserInputResolutionOptions.DefaultResolution),
  ) -> QUrl:
    """
    Calls Qt's 'QUrl QUrl::fromUserInput(const QString &userInput, const
    QString &workingDirectory, UserInputResolutionOptions options)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#fromUserInput

    Parameters
    ----------

    userInput : str
      Passed on as it is: a QString is made of it for the call.

    workingDirectory : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    options : UserInputResolutionOptions
      Passed on as its number. May be left out, as in Qt: it is then
      UserInputResolutionOptions.DefaultResolution.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QUrl::fromUserInput(const QString &userInput, const QString
    #      &workingDirectory, UserInputResolutionOptions options)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN4QUrl13fromUserInputERK7QStringS2_6QFlagsINS_25UserInputR'
        'esolutionOptionEE',
        userInput, workingDirectory, options.value,
    )
    return QUrl._cuteOwning(address)

  @staticmethod
  @overload(str)
  def fromLocalFile(localfile: str) -> QUrl:
    """
    Calls Qt's 'QUrl QUrl::fromLocalFile(const QString &localfile)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#fromLocalFile

    Parameters
    ----------

    localfile : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QUrl::fromLocalFile(const QString &localfile)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN4QUrl13fromLocalFileERK7QString', localfile,
    )
    return QUrl._cuteOwning(address)

  @staticmethod
  @overload(QByteArray)
  def fromPercentEncoding(input: QByteArray) -> str:
    """
    Calls Qt's 'QString QUrl::fromPercentEncoding(const QByteArray &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#fromPercentEncoding

    Parameters
    ----------

    input : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::fromPercentEncoding(const QByteArray &a0)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN4QUrl19fromPercentEncodingERK10QByteArray',
        CuteMixin._valueOf(input),
    )

  @staticmethod
  @overload(str)
  @overload(str, QByteArray)
  @overload(str, QByteArray, QByteArray)
  def toPercentEncoding(
      input: str,
      exclude: Optional[QByteArray] = None,
      include: Optional[QByteArray] = None,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QUrl::toPercentEncoding(const QString &a0, const
    QByteArray &exclude, const QByteArray &include)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#toPercentEncoding

    Parameters
    ----------

    input : str
      Passed on as it is: a QString is made of it for the call.

    exclude : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.

    include : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QUrl::toPercentEncoding(const QString &a0, const QByteArray
    #      &exclude, const QByteArray &include)
    if exclude is None:
      from . import QByteArray
      exclude = QByteArray()
    if include is None:
      from . import QByteArray
      include = QByteArray()
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN4QUrl17toPercentEncodingERK7QStringRK10QByteArrayS5_',
        input, CuteMixin._valueOf(exclude), CuteMixin._valueOf(include),
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(QByteArray)
  @overload(QByteArray, AceProcessingOptions)
  def fromAce(
      domain: QByteArray,
      options: AceProcessingOptions = AceProcessingOptions(),
  ) -> str:
    """
    Calls Qt's 'QString QUrl::fromAce(const QByteArray &domain,
    AceProcessingOptions options)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#fromAce

    Parameters
    ----------

    domain : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    options : AceProcessingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      AceProcessingOptions().

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::fromAce(const QByteArray &domain, AceProcessingOptions
    #      options)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN4QUrl7fromAceERK10QByteArray6QFlagsINS_19AceProcessingOpt'
        'ionEE',
        CuteMixin._valueOf(domain), options.value,
    )

  @staticmethod
  @overload(str)
  @overload(str, AceProcessingOptions)
  def toAce(
      domain: str,
      options: AceProcessingOptions = AceProcessingOptions(),
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QUrl::toAce(const QString &domain,
    AceProcessingOptions options)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#toAce

    Parameters
    ----------

    domain : str
      Passed on as it is: a QString is made of it for the call.

    options : AceProcessingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      AceProcessingOptions().

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QUrl::toAce(const QString &domain, AceProcessingOptions
    #      options)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN4QUrl5toAceERK7QString6QFlagsINS_19AceProcessingOptionEE',
        domain, options.value,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def idnWhitelist() -> QStringList:
    """
    Calls Qt's 'QStringList QUrl::idnWhitelist()'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#idnWhitelist

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QUrl::idnWhitelist()
    address = Rituals.callFrom('QtCore', 'ritual_ZN4QUrl12idnWhitelistEv')
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(QStringList)
  @overload(QStringList, ParsingMode)
  def fromStringList(
      uris: QStringList,
      mode: ParsingMode = ParsingMode.TolerantMode,
  ) -> QList[QUrl]:
    """
    Calls Qt's 'QList<QUrl> QUrl::fromStringList(const QStringList &uris,
    ParsingMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#fromStringList

    Parameters
    ----------

    uris : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    mode : ParsingMode
      Passed on as its number. May be left out, as in Qt: it is then
      ParsingMode.TolerantMode.

    Returns
    -------

    QList[QUrl]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QUrl> QUrl::fromStringList(const QStringList &uris, ParsingMode
    #      mode)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN4QUrl14fromStringListERK5QListI7QStringENS_11ParsingModeE',
        CuteMixin._valueOf(uris), mode.value,
    )
    return QList[QUrl]._cuteOwning(address)

  @staticmethod
  @overload(QStringList)
  def setIdnWhitelist(list: QStringList) -> None:
    """
    Calls Qt's 'void QUrl::setIdnWhitelist(const QStringList &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#setIdnWhitelist

    Parameters
    ----------

    list : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QUrl::setIdnWhitelist(const QStringList &a0)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN4QUrl15setIdnWhitelistERK5QListI7QStringE',
        CuteMixin._valueOf(list),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUrl'

  #  What C++ makes a QUrl of, unasked, where a QUrl is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QUrl is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('str',)

  #  Qt's '~QUrl()'. Naming it makes this a value class: Python owns every
  #  C++ QUrl behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QUrlD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QUrl, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QUrlPrivate * QUrl::d'.
    """
    #  reads the data member QUrlPrivate * QUrl::d
    return self.uglySide.call('ritual_get_4QUrl1d')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QUrl::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#isValid
    """
    #  bool QUrl::isValid() const
    return self.uglySide.call('ritual_ZNK4QUrl7isValidEv')

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QUrl::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::errorString() const
    return self.uglySide.call('ritual_ZNK4QUrl11errorStringEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QUrl::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#isEmpty
    """
    #  bool QUrl::isEmpty() const
    return self.uglySide.call('ritual_ZNK4QUrl7isEmptyEv')

  def scheme(self) -> str:
    """
    Calls Qt's 'QString QUrl::scheme() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#scheme

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::scheme() const
    return self.uglySide.call('ritual_ZNK4QUrl6schemeEv')

  @overload()
  @overload(ComponentFormattingOptions)
  def authority(
      self,
      options: ComponentFormattingOptions = (
          ComponentFormattingOptions.PrettyDecoded),
  ) -> str:
    """
    Calls Qt's 'QString QUrl::authority(ComponentFormattingOptions options)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#authority

    Parameters
    ----------

    options : ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      ComponentFormattingOptions.PrettyDecoded.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::authority(ComponentFormattingOptions options) const
    return self.uglySide.call(
        'ritual_ZNK4QUrl9authorityE6QFlagsINS_25ComponentFormattingOptionEE',
        options.value,
    )

  @overload()
  @overload(ComponentFormattingOptions)
  def userInfo(
      self,
      options: ComponentFormattingOptions = (
          ComponentFormattingOptions.PrettyDecoded),
  ) -> str:
    """
    Calls Qt's 'QString QUrl::userInfo(ComponentFormattingOptions options)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#userInfo

    Parameters
    ----------

    options : ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      ComponentFormattingOptions.PrettyDecoded.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::userInfo(ComponentFormattingOptions options) const
    return self.uglySide.call(
        'ritual_ZNK4QUrl8userInfoE6QFlagsINS_25ComponentFormattingOptionEE',
        options.value,
    )

  @overload()
  @overload(ComponentFormattingOptions)
  def userName(
      self,
      options: ComponentFormattingOptions = (
          ComponentFormattingOptions.FullyDecoded),
  ) -> str:
    """
    Calls Qt's 'QString QUrl::userName(ComponentFormattingOptions options)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#userName

    Parameters
    ----------

    options : ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      ComponentFormattingOptions.FullyDecoded.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::userName(ComponentFormattingOptions options) const
    return self.uglySide.call(
        'ritual_ZNK4QUrl8userNameE6QFlagsINS_25ComponentFormattingOptionEE',
        options.value,
    )

  @overload()
  @overload(ComponentFormattingOptions)
  def password(
      self,
      options: ComponentFormattingOptions = (
          ComponentFormattingOptions.FullyDecoded),
  ) -> str:
    """
    Calls Qt's 'QString QUrl::password(ComponentFormattingOptions a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#password

    Parameters
    ----------

    options : ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      ComponentFormattingOptions.FullyDecoded.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::password(ComponentFormattingOptions a0) const
    return self.uglySide.call(
        'ritual_ZNK4QUrl8passwordE6QFlagsINS_25ComponentFormattingOptionEE',
        options.value,
    )

  @overload()
  @overload(ComponentFormattingOptions)
  def host(
      self,
      options: ComponentFormattingOptions = (
          ComponentFormattingOptions.FullyDecoded),
  ) -> str:
    """
    Calls Qt's 'QString QUrl::host(ComponentFormattingOptions a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#host

    Parameters
    ----------

    options : ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      ComponentFormattingOptions.FullyDecoded.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::host(ComponentFormattingOptions a0) const
    return self.uglySide.call(
        'ritual_ZNK4QUrl4hostE6QFlagsINS_25ComponentFormattingOptionEE',
        options.value,
    )

  @overload()
  @overload(int)
  def port(self, defaultPort: int = -1) -> int:
    """
    Calls Qt's 'int QUrl::port(int defaultPort) const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#port

    Parameters
    ----------

    defaultPort : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  int QUrl::port(int defaultPort) const
    return self.uglySide.call('ritual_ZNK4QUrl4portEi', defaultPort)

  @overload()
  @overload(ComponentFormattingOptions)
  def path(
      self,
      options: ComponentFormattingOptions = (
          ComponentFormattingOptions.FullyDecoded),
  ) -> str:
    """
    Calls Qt's 'QString QUrl::path(ComponentFormattingOptions options)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#path

    Parameters
    ----------

    options : ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      ComponentFormattingOptions.FullyDecoded.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::path(ComponentFormattingOptions options) const
    return self.uglySide.call(
        'ritual_ZNK4QUrl4pathE6QFlagsINS_25ComponentFormattingOptionEE',
        options.value,
    )

  @overload()
  @overload(ComponentFormattingOptions)
  def fileName(
      self,
      options: ComponentFormattingOptions = (
          ComponentFormattingOptions.FullyDecoded),
  ) -> str:
    """
    Calls Qt's 'QString QUrl::fileName(ComponentFormattingOptions options)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#fileName

    Parameters
    ----------

    options : ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      ComponentFormattingOptions.FullyDecoded.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::fileName(ComponentFormattingOptions options) const
    return self.uglySide.call(
        'ritual_ZNK4QUrl8fileNameE6QFlagsINS_25ComponentFormattingOptionEE',
        options.value,
    )

  def hasQuery(self) -> bool:
    """
    Calls Qt's 'bool QUrl::hasQuery() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#hasQuery
    """
    #  bool QUrl::hasQuery() const
    return self.uglySide.call('ritual_ZNK4QUrl8hasQueryEv')

  @overload()
  @overload(ComponentFormattingOptions)
  def query(
      self,
      options: ComponentFormattingOptions = (
          ComponentFormattingOptions.PrettyDecoded),
  ) -> str:
    """
    Calls Qt's 'QString QUrl::query(ComponentFormattingOptions a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#query

    Parameters
    ----------

    options : ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      ComponentFormattingOptions.PrettyDecoded.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::query(ComponentFormattingOptions a0) const
    return self.uglySide.call(
        'ritual_ZNK4QUrl5queryE6QFlagsINS_25ComponentFormattingOptionEE',
        options.value,
    )

  def hasFragment(self) -> bool:
    """
    Calls Qt's 'bool QUrl::hasFragment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#hasFragment
    """
    #  bool QUrl::hasFragment() const
    return self.uglySide.call('ritual_ZNK4QUrl11hasFragmentEv')

  @overload()
  @overload(ComponentFormattingOptions)
  def fragment(
      self,
      options: ComponentFormattingOptions = (
          ComponentFormattingOptions.PrettyDecoded),
  ) -> str:
    """
    Calls Qt's 'QString QUrl::fragment(ComponentFormattingOptions options)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#fragment

    Parameters
    ----------

    options : ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      ComponentFormattingOptions.PrettyDecoded.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::fragment(ComponentFormattingOptions options) const
    return self.uglySide.call(
        'ritual_ZNK4QUrl8fragmentE6QFlagsINS_25ComponentFormattingOptionEE',
        options.value,
    )

  @overload(THIS)
  def resolved(self, relative: QUrl) -> QUrl:
    """
    Calls Qt's 'QUrl QUrl::resolved(const QUrl &relative) const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#resolved

    Parameters
    ----------

    relative : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QUrl::resolved(const QUrl &relative) const
    address = self.uglySide.call(
        'ritual_ZNK4QUrl8resolvedERKS_', self._valueOf(relative),
    )
    return QUrl._cuteOwning(address)

  def isRelative(self) -> bool:
    """
    Calls Qt's 'bool QUrl::isRelative() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#isRelative
    """
    #  bool QUrl::isRelative() const
    return self.uglySide.call('ritual_ZNK4QUrl10isRelativeEv')

  @overload(THIS)
  def isParentOf(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QUrl::isParentOf(const QUrl &url) const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#isParentOf

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QUrl::isParentOf(const QUrl &url) const
    return self.uglySide.call(
        'ritual_ZNK4QUrl10isParentOfERKS_', self._valueOf(url),
    )

  def isLocalFile(self) -> bool:
    """
    Calls Qt's 'bool QUrl::isLocalFile() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#isLocalFile
    """
    #  bool QUrl::isLocalFile() const
    return self.uglySide.call('ritual_ZNK4QUrl11isLocalFileEv')

  def toLocalFile(self) -> str:
    """
    Calls Qt's 'QString QUrl::toLocalFile() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#toLocalFile

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrl::toLocalFile() const
    return self.uglySide.call('ritual_ZNK4QUrl11toLocalFileEv')

  def isDetached(self) -> bool:
    """
    Calls Qt's 'bool QUrl::isDetached() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#isDetached
    """
    #  bool QUrl::isDetached() const
    return self.uglySide.call('ritual_ZNK4QUrl10isDetachedEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @overload(str, ParsingMode)
  def setUrl(
      self,
      url: str,
      mode: ParsingMode = ParsingMode.TolerantMode,
  ) -> None:
    """
    Calls Qt's 'void QUrl::setUrl(const QString &url, ParsingMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#setUrl

    Parameters
    ----------

    url : str
      Passed on as it is: a QString is made of it for the call.

    mode : ParsingMode
      Passed on as its number. May be left out, as in Qt: it is then
      ParsingMode.TolerantMode.
    """
    #  void QUrl::setUrl(const QString &url, ParsingMode mode)
    self.uglySide.call(
        'ritual_ZN4QUrl6setUrlERK7QStringNS_11ParsingModeE', url, mode.value,
    )

  @overload(str)
  def setScheme(self, scheme: str) -> None:
    """
    Calls Qt's 'void QUrl::setScheme(const QString &scheme)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#setScheme

    Parameters
    ----------

    scheme : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QUrl::setScheme(const QString &scheme)
    self.uglySide.call('ritual_ZN4QUrl9setSchemeERK7QString', scheme)

  @overload(str)
  @overload(str, ParsingMode)
  def setAuthority(
      self,
      authority: str,
      mode: ParsingMode = ParsingMode.TolerantMode,
  ) -> None:
    """
    Calls Qt's 'void QUrl::setAuthority(const QString &authority, ParsingMode
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#setAuthority

    Parameters
    ----------

    authority : str
      Passed on as it is: a QString is made of it for the call.

    mode : ParsingMode
      Passed on as its number. May be left out, as in Qt: it is then
      ParsingMode.TolerantMode.
    """
    #  void QUrl::setAuthority(const QString &authority, ParsingMode mode)
    self.uglySide.call(
        'ritual_ZN4QUrl12setAuthorityERK7QStringNS_11ParsingModeE',
        authority, mode.value,
    )

  @overload(str)
  @overload(str, ParsingMode)
  def setUserInfo(
      self,
      userInfo: str,
      mode: ParsingMode = ParsingMode.TolerantMode,
  ) -> None:
    """
    Calls Qt's 'void QUrl::setUserInfo(const QString &userInfo, ParsingMode
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#setUserInfo

    Parameters
    ----------

    userInfo : str
      Passed on as it is: a QString is made of it for the call.

    mode : ParsingMode
      Passed on as its number. May be left out, as in Qt: it is then
      ParsingMode.TolerantMode.
    """
    #  void QUrl::setUserInfo(const QString &userInfo, ParsingMode mode)
    self.uglySide.call(
        'ritual_ZN4QUrl11setUserInfoERK7QStringNS_11ParsingModeE',
        userInfo, mode.value,
    )

  @overload(str)
  @overload(str, ParsingMode)
  def setUserName(
      self,
      userName: str,
      mode: ParsingMode = ParsingMode.DecodedMode,
  ) -> None:
    """
    Calls Qt's 'void QUrl::setUserName(const QString &userName, ParsingMode
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#setUserName

    Parameters
    ----------

    userName : str
      Passed on as it is: a QString is made of it for the call.

    mode : ParsingMode
      Passed on as its number. May be left out, as in Qt: it is then
      ParsingMode.DecodedMode.
    """
    #  void QUrl::setUserName(const QString &userName, ParsingMode mode)
    self.uglySide.call(
        'ritual_ZN4QUrl11setUserNameERK7QStringNS_11ParsingModeE',
        userName, mode.value,
    )

  @overload(str)
  @overload(str, ParsingMode)
  def setPassword(
      self,
      password: str,
      mode: ParsingMode = ParsingMode.DecodedMode,
  ) -> None:
    """
    Calls Qt's 'void QUrl::setPassword(const QString &password, ParsingMode
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#setPassword

    Parameters
    ----------

    password : str
      Passed on as it is: a QString is made of it for the call.

    mode : ParsingMode
      Passed on as its number. May be left out, as in Qt: it is then
      ParsingMode.DecodedMode.
    """
    #  void QUrl::setPassword(const QString &password, ParsingMode mode)
    self.uglySide.call(
        'ritual_ZN4QUrl11setPasswordERK7QStringNS_11ParsingModeE',
        password, mode.value,
    )

  @overload(str)
  @overload(str, ParsingMode)
  def setHost(
      self,
      host: str,
      mode: ParsingMode = ParsingMode.DecodedMode,
  ) -> None:
    """
    Calls Qt's 'void QUrl::setHost(const QString &host, ParsingMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#setHost

    Parameters
    ----------

    host : str
      Passed on as it is: a QString is made of it for the call.

    mode : ParsingMode
      Passed on as its number. May be left out, as in Qt: it is then
      ParsingMode.DecodedMode.
    """
    #  void QUrl::setHost(const QString &host, ParsingMode mode)
    self.uglySide.call(
        'ritual_ZN4QUrl7setHostERK7QStringNS_11ParsingModeE',
        host, mode.value,
    )

  @overload(int)
  def setPort(self, port: int) -> None:
    """
    Calls Qt's 'void QUrl::setPort(int port)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#setPort

    Parameters
    ----------

    port : int
      Passed on as it is.
    """
    #  void QUrl::setPort(int port)
    self.uglySide.call('ritual_ZN4QUrl7setPortEi', port)

  @overload(str)
  @overload(str, ParsingMode)
  def setPath(
      self,
      path: str,
      mode: ParsingMode = ParsingMode.DecodedMode,
  ) -> None:
    """
    Calls Qt's 'void QUrl::setPath(const QString &path, ParsingMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#setPath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    mode : ParsingMode
      Passed on as its number. May be left out, as in Qt: it is then
      ParsingMode.DecodedMode.
    """
    #  void QUrl::setPath(const QString &path, ParsingMode mode)
    self.uglySide.call(
        'ritual_ZN4QUrl7setPathERK7QStringNS_11ParsingModeE',
        path, mode.value,
    )

  @overload(str)
  @overload(str, ParsingMode)
  def setQuery(
      self,
      query: str,
      mode: ParsingMode = ParsingMode.TolerantMode,
  ) -> None:
    """
    Calls Qt's 'void QUrl::setQuery(const QString &query, ParsingMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#setQuery

    Parameters
    ----------

    query : str
      Passed on as it is: a QString is made of it for the call.

    mode : ParsingMode
      Passed on as its number. May be left out, as in Qt: it is then
      ParsingMode.TolerantMode.
    """
    #  void QUrl::setQuery(const QString &query, ParsingMode mode)
    self.uglySide.call(
        'ritual_ZN4QUrl8setQueryERK7QStringNS_11ParsingModeE',
        query, mode.value,
    )

  @overload(QUrlQuery)
  def setQuery(self, query: QUrlQuery) -> None:
    """
    Calls Qt's 'void QUrl::setQuery(const QUrlQuery &query)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#setQuery

    Parameters
    ----------

    query : QUrlQuery
      Passed on as a value: Qt reads the C++ QUrlQuery, which stays Python's
      own.
    """
    #  void QUrl::setQuery(const QUrlQuery &query)
    self.uglySide.call(
        'ritual_ZN4QUrl8setQueryERK9QUrlQuery', self._valueOf(query),
    )

  @overload(str)
  @overload(str, ParsingMode)
  def setFragment(
      self,
      fragment: str,
      mode: ParsingMode = ParsingMode.TolerantMode,
  ) -> None:
    """
    Calls Qt's 'void QUrl::setFragment(const QString &fragment, ParsingMode
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#setFragment

    Parameters
    ----------

    fragment : str
      Passed on as it is: a QString is made of it for the call.

    mode : ParsingMode
      Passed on as its number. May be left out, as in Qt: it is then
      ParsingMode.TolerantMode.
    """
    #  void QUrl::setFragment(const QString &fragment, ParsingMode mode)
    self.uglySide.call(
        'ritual_ZN4QUrl11setFragmentERK7QStringNS_11ParsingModeE',
        fragment, mode.value,
    )

  @staticmethod
  def _formattingOf(options: Any) -> ctypes.c_uint:
    """
    Gives Qt's 'QUrl::FormattingOptions' as C++ holds it, one number with
    the bits of every option in it, made of a member of 'UrlFormattingOption'
    or 'ComponentFormattingOption', or of their join, as
    'UrlFormattingOption.RemoveScheme | ComponentFormattingOption.
    FullyDecoded' gives, see 'CuteJoin'; None is 'PrettyDecoded', Qt's
    default. A ritual takes its address; the caller keeps it until the call
    is done: the one place a number is made of the options. Written by
    hand: the class generator has no way to hand over Qt's 'QUrlTwoFlags'.

    Raises
    ------

    TypeError
      The options are none of these: a bare number among them.
    """
    if options is None:
      return ctypes.c_uint(0)
    if isinstance(options, (QUrl.UrlFormattingOption,
                            QUrl.ComponentFormattingOption, CuteJoin)):
      return ctypes.c_uint(options.value)
    infoSpec = """The options of a QUrl are a member of
    'QUrl.UrlFormattingOption' or 'QUrl.ComponentFormattingOption', or
    members of them joined by '|', not %r."""
    raise TypeError(' '.join((infoSpec % (options,)).split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QUrl:
    """
    Gives a new QUrl made by Qt's copy constructor: a C++ QUrl of its own,
    which Python owns, holding what this one holds.
    """
    return QUrl(self)

  def __deepcopy__(self, memo: dict) -> QUrl:
    """As '__copy__': C++ copies a QUrl whole."""
    return QUrl(self)

  @overload(THIS)
  def __eq__(self, rhs: QUrl) -> bool:
    """
    Calls Qt's 'bool operator==(const QUrl &lhs, const QUrl &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#operator==

    Parameters
    ----------

    rhs : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool operator==(const QUrl &lhs, const QUrl &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK4QUrlS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QUrl) -> bool:
    """
    Calls Qt's 'bool operator!=(const QUrl &lhs, const QUrl &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#operator!=

    Parameters
    ----------

    rhs : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool operator!=(const QUrl &lhs, const QUrl &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK4QUrlS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __lt__(self, rhs: QUrl) -> bool:
    """
    Calls Qt's 'bool operator<(const QUrl &lhs, const QUrl &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#operator<

    Parameters
    ----------

    rhs : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool operator<(const QUrl &lhs, const QUrl &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK4QUrlS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: QUrl) -> bool:
    """
    Calls Qt's 'bool operator>(const QUrl &lhs, const QUrl &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#operator>

    Parameters
    ----------

    rhs : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool operator>(const QUrl &lhs, const QUrl &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK4QUrlS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: QUrl) -> bool:
    """
    Calls Qt's 'bool operator<=(const QUrl &lhs, const QUrl &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#operator<=

    Parameters
    ----------

    rhs : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool operator<=(const QUrl &lhs, const QUrl &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK4QUrlS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: QUrl) -> bool:
    """
    Calls Qt's 'bool operator>=(const QUrl &lhs, const QUrl &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#operator>=

    Parameters
    ----------

    rhs : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool operator>=(const QUrl &lhs, const QUrl &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK4QUrlS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QUrl::QUrl()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#QUrl
    """
    #  QUrl::QUrl()
    self._noteCreation(QUrl, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN4QUrlC1Ev',
    ))

  @overload(THIS)
  def __init__(self, copy: QUrl) -> None:
    """
    Notes what was given, for Qt's 'QUrl::QUrl(const QUrl &copy)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#QUrl

    Parameters
    ----------

    copy : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  QUrl::QUrl(const QUrl &copy)
    self._noteCreation(QUrl, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN4QUrlC1ERKS_', self._valueOf(copy),
    ))

  @overload(str)
  @overload(str, ParsingMode)
  def __init__(
      self,
      url: str,
      mode: ParsingMode = ParsingMode.TolerantMode,
  ) -> None:
    """
    Notes what was given, for Qt's 'QUrl::QUrl(const QString &url,
    ParsingMode mode)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#QUrl

    Parameters
    ----------

    url : str
      Passed on as it is: a QString is made of it for the call.

    mode : ParsingMode
      Passed on as its number. May be left out, as in Qt: it is then
      ParsingMode.TolerantMode.
    """
    #  QUrl::QUrl(const QString &url, ParsingMode mode)
    self._noteCreation(QUrl, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN4QUrlC1ERK7QStringNS_11ParsingModeE',
        url, mode.value,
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

  @overload(THIS)
  def swap(self, other: QUrl) -> None:
    """
    Calls Qt's 'void QUrl::swap(QUrl &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#swap

    Parameters
    ----------

    other : QUrl
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QUrl::swap(QUrl &other)
    self.uglySide.call('ritual_ZN4QUrl4swapERS_', self._addressOf(other))

  def clear(self) -> None:
    """
    Calls Qt's 'void QUrl::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#clear
    """
    #  void QUrl::clear()
    self.uglySide.call('ritual_ZN4QUrl5clearEv')

  def detach(self) -> None:
    """
    Calls Qt's 'void QUrl::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#detach
    """
    #  void QUrl::detach()
    self.uglySide.call('ritual_ZN4QUrl6detachEv')

  def detachToClear(self) -> None:
    """
    Calls Qt's 'void QUrl::detachToClear()'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#detachToClear
    """
    #  void QUrl::detachToClear()
    self.uglySide.call('ritual_ZN4QUrl13detachToClearEv')

  def adjusted(self, options: Any) -> QUrl:
    """
    Calls Qt's 'QUrl QUrl::adjusted(FormattingOptions options) const'.
    Written by hand, see '_formattingOf'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#adjusted

    Parameters
    ----------

    options : Any
      As for 'toString'.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    formatting = QUrl._formattingOf(options)
    address = self.uglySide.call(
        'ritual_ZNK4QUrl8adjustedE12QUrlTwoFlagsINS_19UrlFormattingOptionENS'
        '_25ComponentFormattingOptionEE', ctypes.addressof(formatting),
    )
    return QUrl._cuteOwning(address)

  @staticmethod
  def data_ptr(*__, **_) -> Never:
    """
    Qt's 'DataPtr &QUrl::data_ptr()': gives 'QUrlPrivate *', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QUrl.data_ptr' has no cute function yet. Qt's 'DataPtr "
        "&QUrl::data_ptr()': gives 'QUrlPrivate *', which has no cute class "
        "yet.")

  def matches(self, url: QUrl, options: Any) -> bool:
    """
    Calls Qt's 'bool QUrl::matches(const QUrl &url, FormattingOptions
    options) const'. Written by hand, see '_formattingOf'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#matches

    Parameters
    ----------

    url : QUrl
      Passed on as the address of its C++ object.

    options : Any
      As for 'toString'.

    Returns
    -------

    bool
      What Qt gave back.

    Raises
    ------

    TypeError
      The url is no QUrl.
    """
    if not isinstance(url, QUrl):
      raise TypeError('QUrl.matches takes a QUrl, not %r.' % (url,))
    formatting = QUrl._formattingOf(options)
    return self.uglySide.call(
        'ritual_ZNK4QUrl7matchesERKS_12QUrlTwoFlagsINS_19UrlFormattingOptio'
        'nENS_25ComponentFormattingOptionEE',
        self._valueOf(url), ctypes.addressof(formatting),
    )

  def toDisplayString(self, options: Any = None) -> str:
    """
    Calls Qt's 'QString QUrl::toDisplayString(FormattingOptions options)
    const'. Written by hand, see '_formattingOf'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#toDisplayString

    Parameters
    ----------

    options : Any
      As for 'toString'. Qt leaves the password out in any case.

    Returns
    -------

    str
      The text Qt gave back.
    """
    formatting = QUrl._formattingOf(options)
    return self.uglySide.call(
        'ritual_ZNK4QUrl15toDisplayStringE12QUrlTwoFlagsINS_19UrlFormattingO'
        'ptionENS_25ComponentFormattingOptionEE',
        ctypes.addressof(formatting),
    )

  def toEncoded(self, options: Any = None) -> QByteArray:
    """
    Calls Qt's 'QByteArray QUrl::toEncoded(FormattingOptions options)
    const'. Written by hand, see '_formattingOf'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#toEncoded

    Parameters
    ----------

    options : Any
      As for 'toString'. May be left out, as in Qt: it is then
      'FullyEncoded'.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    if options is None:
      options = QUrl.ComponentFormattingOption.FullyEncoded
    formatting = QUrl._formattingOf(options)
    address = self.uglySide.call(
        'ritual_ZNK4QUrl9toEncodedE12QUrlTwoFlagsINS_19UrlFormattingOptionEN'
        'S_25ComponentFormattingOptionEE', ctypes.addressof(formatting),
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def toString(self, options: Any = None) -> str:
    """
    Calls Qt's 'QString QUrl::toString(FormattingOptions options) const'.
    Written by hand, see '_formattingOf'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#toString

    Parameters
    ----------

    options : Any
      A member of 'UrlFormattingOption' or 'ComponentFormattingOption', or
      members of them joined by '|'. May be left out, as in Qt: it is then
      'PrettyDecoded'.

    Returns
    -------

    str
      The text Qt gave back.
    """
    formatting = QUrl._formattingOf(options)
    return self.uglySide.call(
        'ritual_ZNK4QUrl8toStringE12QUrlTwoFlagsINS_19UrlFormattingOptionENS'
        '_25ComponentFormattingOptionEE', ctypes.addressof(formatting),
    )

  @staticmethod
  def toStringList(uris: Any, options: Any = None) -> QStringList:
    """
    Calls Qt's 'QStringList QUrl::toStringList(const QList<QUrl> &uris,
    FormattingOptions options)'. Written by hand, see '_formattingOf'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#toStringList

    Parameters
    ----------

    uris : Any
      A 'QList[QUrl]', or a list or tuple of QUrl, which is made into one
      first.

    options : Any
      As for 'toString'. May be left out, as in Qt: it is then
      'PrettyDecoded'.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      The uris are no list of QUrl.
    """
    if isinstance(uris, (list, tuple)):
      uris = QList[QUrl](uris)
    if not isinstance(uris, QList[QUrl]):
      raise TypeError('QUrl.toStringList takes a list of QUrl, not %r.' % (
          uris,))
    formatting = QUrl._formattingOf(options)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN4QUrl12toStringListERK5QListIS_E12QUrlTwoFlagsINS_19UrlFor'
        'mattingOptionENS_25ComponentFormattingOptionEE',
        CuteMixin._valueOf(uris), ctypes.addressof(formatting))
    return QStringList._cuteOwning(address)

  def url(self, options: Any = None) -> str:
    """
    Calls Qt's 'QString QUrl::url(FormattingOptions options) const'.
    Written by hand, see '_formattingOf'.

    Qt's own words: https://doc.qt.io/qt-6/qurl.html#url

    Parameters
    ----------

    options : Any
      A member of 'UrlFormattingOption' or 'ComponentFormattingOption', or
      members of them joined by '|'. May be left out, as in Qt: it is then
      'PrettyDecoded'.

    Returns
    -------

    str
      The text Qt gave back.
    """
    formatting = QUrl._formattingOf(options)
    return self.uglySide.call(
        'ritual_ZNK4QUrl3urlE12QUrlTwoFlagsINS_19UrlFormattingOptionENS_25'
        'ComponentFormattingOptionEE', ctypes.addressof(formatting),
    )


#  Qt's 'QList<QUrl>': the list of QUrl, which 'QList[QUrl]' gives. It is
#  made here, so that there is one as soon as there can be a QUrl.
QList.createSpecialization(
    QUrl, 'value',
    make='ritual_list_make_QUrl',
    add='ritual_list_add_QUrl',
    size='ritual_list_size_QUrl',
    at='ritual_list_at_QUrl',
    drop='ritual_list_drop_QUrl',
)


#  Qt's 'QSet<QUrl>': the set of QUrl, which 'QSet[QUrl]' gives. It is made
#  here, so that there is one as soon as there can be a QUrl.
QSet.createSpecialization(
    QUrl, 'value',
    make='ritual_qset_make_QUrl',
    add='ritual_qset_add_QUrl',
    size='ritual_qset_size_QUrl',
    at='ritual_qset_at_QUrl',
    drop='ritual_qset_drop_QUrl',
)


#  Qt's 'QMultiMap<QString, QUrl>', which 'QMultiMap[str, QUrl]' gives. It is
#  completed here, in the file of the class whose rituals it has.
QMultiMap.createSpecialization(
    str, QUrl, 'value',
    make='ritual_map_make_QMultiMap_QString_QUrl',
    put='ritual_map_put_QMultiMap_QString_QUrl',
    size='ritual_map_size_QMultiMap_QString_QUrl',
    key='ritual_map_key_QMultiMap_QString_QUrl',
    value='ritual_map_value_QMultiMap_QString_QUrl',
    has='ritual_map_has_QMultiMap_QString_QUrl',
    get='ritual_map_get_QMultiMap_QString_QUrl',
    drop='ritual_map_drop_QMultiMap_QString_QUrl',
)


#  Qt's 'QHash<QUrl, quint32>', which 'QHash[QUrl, 'quint32']' gives. It is
#  completed here, in the file of the class whose rituals it has.
QHash.createSpecialization(
    QUrl, 'quint32', 'number',
    keyCrossing='value',
    make='ritual_map_make_QHash_QUrl_quint32',
    put='ritual_map_put_QHash_QUrl_quint32',
    size='ritual_map_size_QHash_QUrl_quint32',
    key='ritual_map_key_QHash_QUrl_quint32',
    value='ritual_map_value_QHash_QUrl_quint32',
    has='ritual_map_has_QHash_QUrl_quint32',
    get='ritual_map_get_QHash_QUrl_quint32',
    drop='ritual_map_drop_QHash_QUrl_quint32',
)
