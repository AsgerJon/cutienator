"""
QRestReply binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qrestreply.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QNetworkReply

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QJsonDocument, QJsonParseError
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJsonParseError = WAIT['QJsonParseError']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRestReply(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRestReply: a plain Python object standing in front
  of one C++ QRestReply.

  What exists
  -----------

  Every function of Qt's QRestReply that has a ritual and that Python can
  call so far, 11 names in all: 'swap', 'networkReply', 'readJson',
  'readBody', 'readText', 'isSuccess', 'httpStatus', 'isHttpStatusSuccess',
  'hasError', 'error', 'errorString'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QRestReply that Python can read
  are attributes, 2 in all: 'wrapped', 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRestReply::~QRestReply()': the destructor: Python never removes a
    C++ QRestReply.
  - Qt's 'QRestReply::QRestReply(QRestReply &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QRestReply &QRestReply::operator=(QRestReply &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QDebug operator<<(QDebug debug, const QRestReply &reply)': an
    operator between other classes, written inside this one.
  - Qt's 'writes the data member QPointer<QNetworkReply>
    QRestReply::wrapped': a data member of a type Python has no way to hand
    over yet.

  What has no ritual
  ------------------

  2 of the 18 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QRestReply is created at the first use, not by 'QRestReply(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRestReply.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRestReply'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRestReply, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  wrapped = Field()
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @wrapped.GET
  def _getWrapped(self) -> Optional[QNetworkReply]:
    """
    Reads Qt's data member 'QPointer<QNetworkReply> QRestReply::wrapped'.
    """
    #  reads the data member QPointer<QNetworkReply> QRestReply::wrapped
    address = self.uglySide.call('ritual_get_10QRestReply7wrapped')
    return QNetworkReply._cuteAt(address)

  @d.GET
  def _getD(self) -> Optional[QRestReplyPrivate]:
    """
    Reads Qt's data member 'QRestReplyPrivate * QRestReply::d'.
    """
    #  reads the data member QRestReplyPrivate * QRestReply::d
    address = self.uglySide.call('ritual_get_10QRestReply1d')
    from . import QRestReplyPrivate
    return QRestReplyPrivate._cuteAt(address)

  def networkReply(self) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestReply::networkReply() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrestreply.html#networkReply

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestReply::networkReply() const
    address = self.uglySide.call('ritual_ZNK10QRestReply12networkReplyEv')
    return QNetworkReply._cuteAt(address)

  def isSuccess(self) -> bool:
    """
    Calls Qt's 'bool QRestReply::isSuccess() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrestreply.html#isSuccess
    """
    #  bool QRestReply::isSuccess() const
    return self.uglySide.call('ritual_ZNK10QRestReply9isSuccessEv')

  def httpStatus(self) -> int:
    """
    Calls Qt's 'int QRestReply::httpStatus() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrestreply.html#httpStatus
    """
    #  int QRestReply::httpStatus() const
    return self.uglySide.call('ritual_ZNK10QRestReply10httpStatusEv')

  def isHttpStatusSuccess(self) -> bool:
    """
    Calls Qt's 'bool QRestReply::isHttpStatusSuccess() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestreply.html#isHttpStatusSuccess
    """
    #  bool QRestReply::isHttpStatusSuccess() const
    return self.uglySide.call(
        'ritual_ZNK10QRestReply19isHttpStatusSuccessEv',
    )

  def hasError(self) -> bool:
    """
    Calls Qt's 'bool QRestReply::hasError() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrestreply.html#hasError
    """
    #  bool QRestReply::hasError() const
    return self.uglySide.call('ritual_ZNK10QRestReply8hasErrorEv')

  def error(self) -> QNetworkReply.NetworkError:
    """
    Calls Qt's 'QNetworkReply::NetworkError QRestReply::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrestreply.html#error

    Returns
    -------

    QNetworkReply.NetworkError
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QNetworkReply.NetworkError(number)' gives.
    """
    #  QNetworkReply::NetworkError QRestReply::error() const
    return QNetworkReply.NetworkError(self.uglySide.call(
        'ritual_ZNK10QRestReply5errorEv',
    ))

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QRestReply::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrestreply.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QRestReply::errorString() const
    return self.uglySide.call('ritual_ZNK10QRestReply11errorStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QRestReplyPrivate) -> None:
    """
    Writes Qt's data member 'QRestReplyPrivate * QRestReply::d'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QRestReplyPrivate
    if not isinstance(value, (QRestReplyPrivate, NoneType)):
      raise TypeException('d', value, QRestReplyPrivate, NoneType)
    #  writes the data member QRestReplyPrivate * QRestReply::d
    self.uglySide.call('ritual_set_10QRestReply1d', self._addressOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QNetworkReply)
  @overload(NoneType)
  def __init__(self, reply: Optional[QNetworkReply]) -> None:
    """
    Notes what was given, for Qt's 'QRestReply::QRestReply(QNetworkReply
    *reply)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrestreply.html#QRestReply

    Parameters
    ----------

    reply : Optional[QNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRestReply::QRestReply(QNetworkReply *reply)
    self._noteCreation(QRestReply, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN10QRestReplyC1EP13QNetworkReply',
        self._addressOf(reply),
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
  def swap(self, other: QRestReply) -> None:
    """
    Calls Qt's 'void QRestReply::swap(QRestReply &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestreply.html#swap

    Parameters
    ----------

    other : QRestReply
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QRestReply::swap(QRestReply &other)
    self.uglySide.call(
        'ritual_ZN10QRestReply4swapERS_', self._addressOf(other),
    )

  @overload()
  @overload(QJsonParseError)
  @overload(NoneType)
  def readJson(
      self,
      error: Optional[QJsonParseError] = None,
  ) -> Optional[QJsonDocument]:
    """
    Calls Qt's 'std::optional<QJsonDocument>
    QRestReply::readJson(QJsonParseError *error)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestreply.html#readJson

    Parameters
    ----------

    error : Optional[QJsonParseError]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QJsonDocument]
      A new cute QJsonDocument around the copy Qt gave back. Python owns it.
      None where Qt gave back none.
    """
    #  std::optional<QJsonDocument> QRestReply::readJson(QJsonParseError
    #      *error)
    address = self.uglySide.call(
        'ritual_ZN10QRestReply8readJsonEP15QJsonParseError',
        self._addressOf(error),
    )
    if address is None:
      return None
    from ..QtCore import QJsonDocument
    return QJsonDocument._cuteOwning(address)

  def readBody(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QRestReply::readBody()'.

    Qt's own words: https://doc.qt.io/qt-6/qrestreply.html#readBody

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QRestReply::readBody()
    address = self.uglySide.call('ritual_ZN10QRestReply8readBodyEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def readText(self) -> str:
    """
    Calls Qt's 'QString QRestReply::readText()'.

    Qt's own words: https://doc.qt.io/qt-6/qrestreply.html#readText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QRestReply::readText()
    return self.uglySide.call('ritual_ZN10QRestReply8readTextEv')
