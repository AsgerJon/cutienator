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

  Nothing of Qt takes a QRestReply over once a program made it, so the C++
  QRestReply behind a cute one a program made is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes, and
  its destructor runs then, as it does in C++ at the end of a block. One
  handed to Qt by its address is Python's no more, and is never removed by
  Python.

  What exists
  -----------

  Every function of Qt's QRestReply that has a ritual and that Python can
  call so far, 11 names in all: 'swap', 'networkReply', 'readJson',
  'readBody', 'readText', 'isSuccess', 'httpStatus', 'isHttpStatusSuccess',
  'hasError', 'error', 'errorString'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRestReply::~QRestReply()': the destructor: Python removes its C++
    QRestReply by it, and has no other use for it.
  - Qt's 'QRestReply::QRestReply(QRestReply &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QRestReply &QRestReply::operator=(QRestReply &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QDebug operator<<(QDebug debug, const QRestReply &reply)': an
    operator between other classes, written inside this one.

  What has no ritual
  ------------------

  2 of the 18 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QRestReply is created by 'QRestReply(...)' at once, as C++
    creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QRestReply a program made when its cute object
    goes, unless Qt was handed its address. One Qt made and handed out is
    Qt's, and stays.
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

  #  Qt's '~QRestReply()'. C++ cannot copy the class, and nothing of Qt takes
  #  one over, so Python owns the C++ QRestReply behind a cute one a program
  #  made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN10QRestReplyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Calls Qt's 'QRestReply::QRestReply(QNetworkReply *reply)' at once, as C++
    does: Qt reads what it is handed as it is now.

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
