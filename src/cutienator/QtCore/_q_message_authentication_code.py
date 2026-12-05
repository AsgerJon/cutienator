"""
QMessageAuthenticationCode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmessageauthenticationcode.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QCryptographicHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QByteArray, QByteArrayView, QIODevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMessageAuthenticationCode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMessageAuthenticationCode: a plain Python object
  standing in front of one C++ QMessageAuthenticationCode.

  What exists
  -----------

  Every function of Qt's QMessageAuthenticationCode that has a ritual and
  that Python can call so far, 7 names in all: 'swap', 'reset', 'setKey',
  'addData', 'resultView', 'result', 'hash'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QMessageAuthenticationCode
  that Python can read are attributes, 1 in all: 'd'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMessageAuthenticationCode::QMessageAuthenticationCode(
    QMessageAuthenticationCode &&other)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QMessageAuthenticationCode::~QMessageAuthenticationCode()': the
    destructor: Python never removes a C++ QMessageAuthenticationCode.
  - Qt's 'QMessageAuthenticationCode
    &QMessageAuthenticationCode::operator=(QMessageAuthenticationCode
    &&other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<char>
    buffer, QByteArrayView message, QByteArrayView key,
    QCryptographicHash::Algorithm method)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<uchar>
    buffer, QByteArrayView message, QByteArrayView key,
    QCryptographicHash::Algorithm method)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QByteArrayView
    QMessageAuthenticationCode::hashInto(QSpan<std::byte> buffer,
    QByteArrayView message, QByteArrayView key, QCryptographicHash::Algorithm
    method)': takes a type Python has no way to hand over yet.
  - Qt's 'QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<char>
    buffer, QSpan<const QByteArrayView> messageParts, QByteArrayView key,
    QCryptographicHash::Algorithm method)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<uchar>
    buffer, QSpan<const QByteArrayView> messageParts, QByteArrayView key,
    QCryptographicHash::Algorithm method)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QByteArrayView
    QMessageAuthenticationCode::hashInto(QSpan<std::byte> buffer, QSpan<const
    QByteArrayView> message, QByteArrayView key,
    QCryptographicHash::Algorithm method)': takes a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QMessageAuthenticationCodePrivate *
    QMessageAuthenticationCode::d': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  2 of the 21 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QMessageAuthenticationCode is created at the first use, not by
    'QMessageAuthenticationCode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMessageAuthenticationCode.
  - Each name of Qt's QMessageAuthenticationCode that has no cute function
    yet, 'hashInto', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArrayView, QByteArrayView, QCryptographicHash.Algorithm)
  def hash(
      message: QByteArrayView,
      key: QByteArrayView,
      method: QCryptographicHash.Algorithm,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QMessageAuthenticationCode::hash(QByteArrayView
    message, QByteArrayView key, QCryptographicHash::Algorithm method)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessageauthenticationcode.html#hash

    Parameters
    ----------

    message : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    key : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    method : QCryptographicHash.Algorithm
      Passed on as its number.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QMessageAuthenticationCode::hash(QByteArrayView message,
    #      QByteArrayView key, QCryptographicHash::Algorithm method)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN26QMessageAuthenticationCode4hashE14QByteArrayViewS0_N18Q'
        'CryptographicHash9AlgorithmE',
        CuteMixin._valueOf(message), CuteMixin._valueOf(key), method.value,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMessageAuthenticationCode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMessageAuthenticationCode, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QMessageAuthenticationCodePrivate *
    QMessageAuthenticationCode::d'.
    """
    #  reads the data member QMessageAuthenticationCodePrivate *
    #      QMessageAuthenticationCode::d
    return self.uglySide.call('ritual_get_26QMessageAuthenticationCode1d')

  def resultView(self) -> QByteArrayView:
    """
    Calls Qt's 'QByteArrayView QMessageAuthenticationCode::resultView()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessageauthenticationcode.html#resultView

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayView QMessageAuthenticationCode::resultView() const
    address = self.uglySide.call(
        'ritual_ZNK26QMessageAuthenticationCode10resultViewEv',
    )
    from . import QByteArrayView
    return QByteArrayView._cuteOwning(address)

  def result(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QMessageAuthenticationCode::result() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessageauthenticationcode.html#result

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QMessageAuthenticationCode::result() const
    address = self.uglySide.call(
        'ritual_ZNK26QMessageAuthenticationCode6resultEv',
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArrayView)
  def setKey(self, key: QByteArrayView) -> None:
    """
    Calls Qt's 'void QMessageAuthenticationCode::setKey(QByteArrayView key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessageauthenticationcode.html#setKey

    Parameters
    ----------

    key : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  void QMessageAuthenticationCode::setKey(QByteArrayView key)
    self.uglySide.call(
        'ritual_ZN26QMessageAuthenticationCode6setKeyE14QByteArrayView',
        self._valueOf(key),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QCryptographicHash.Algorithm)
  @overload(QCryptographicHash.Algorithm, QByteArrayView)
  def __init__(
      self,
      method: QCryptographicHash.Algorithm,
      key: Optional[QByteArrayView] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QMessageAuthenticationCode::QMessageAuthenticationCode(
    QCryptographicHash::Algorithm method, QByteArrayView key)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessageauthenticationcode.html

    Parameters
    ----------

    method : QCryptographicHash.Algorithm
      Passed on as its number.

    key : Optional[QByteArrayView]
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own. May be left out, as in Qt: a new 'QByteArrayView()' is
      then passed on.
    """
    #  QMessageAuthenticationCode::QMessageAuthenticationCode(
    #      QCryptographicHash::Algorithm method, QByteArrayView key)
    if key is None:
      from . import QByteArrayView
      key = QByteArrayView()
    self._noteCreation(QMessageAuthenticationCode, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN26QMessageAuthenticationCodeC1EN18QCryptographicHash9Algo'
        'rithmE14QByteArrayView',
        method.value, self._valueOf(key),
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
  def swap(self, other: QMessageAuthenticationCode) -> None:
    """
    Calls Qt's 'void
    QMessageAuthenticationCode::swap(QMessageAuthenticationCode &other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessageauthenticationcode.html#swap

    Parameters
    ----------

    other : QMessageAuthenticationCode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QMessageAuthenticationCode::swap(QMessageAuthenticationCode
    #      &other)
    self.uglySide.call(
        'ritual_ZN26QMessageAuthenticationCode4swapERS_',
        self._addressOf(other),
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QMessageAuthenticationCode::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessageauthenticationcode.html#reset
    """
    #  void QMessageAuthenticationCode::reset()
    self.uglySide.call('ritual_ZN26QMessageAuthenticationCode5resetEv')

  @overload(bytes)
  def addData(self, data: bytes) -> None:
    """
    Calls Qt's 'void QMessageAuthenticationCode::addData(const char *data,
    qsizetype length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessageauthenticationcode.html#addData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  void QMessageAuthenticationCode::addData(const char *data, qsizetype
    #      length)
    self.uglySide.call(
        'ritual_ZN26QMessageAuthenticationCode7addDataEPKcx',
        data, len(data),
    )

  @overload(QByteArrayView)
  def addData(self, data: QByteArrayView) -> None:
    """
    Calls Qt's 'void QMessageAuthenticationCode::addData(QByteArrayView
    data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessageauthenticationcode.html#addData

    Parameters
    ----------

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  void QMessageAuthenticationCode::addData(QByteArrayView data)
    self.uglySide.call(
        'ritual_ZN26QMessageAuthenticationCode7addDataE14QByteArrayView',
        self._valueOf(data),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def addData(self, device: Optional[QIODevice]) -> bool:
    """
    Calls Qt's 'bool QMessageAuthenticationCode::addData(QIODevice *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessageauthenticationcode.html#addData

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMessageAuthenticationCode::addData(QIODevice *device)
    return self.uglySide.call(
        'ritual_ZN26QMessageAuthenticationCode7addDataEP9QIODevice',
        self._addressOf(device),
    )

  @staticmethod
  def hashInto(*__, **_) -> Never:
    """
    - Qt's 'QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<char>
      buffer, QByteArrayView message, QByteArrayView key,
      QCryptographicHash::Algorithm method)': takes a type Python has no way
      to hand over yet.
    - Qt's 'QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<uchar>
      buffer, QByteArrayView message, QByteArrayView key,
      QCryptographicHash::Algorithm method)': takes a type Python has no way
      to hand over yet.
    - Qt's 'QByteArrayView
      QMessageAuthenticationCode::hashInto(QSpan<std::byte> buffer,
      QByteArrayView message, QByteArrayView key,
      QCryptographicHash::Algorithm method)': takes a type Python has no way
      to hand over yet.
    - Qt's 'QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<char>
      buffer, QSpan<const QByteArrayView> messageParts, QByteArrayView key,
      QCryptographicHash::Algorithm method)': takes a type Python has no way
      to hand over yet.
    - Qt's 'QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<uchar>
      buffer, QSpan<const QByteArrayView> messageParts, QByteArrayView key,
      QCryptographicHash::Algorithm method)': takes a type Python has no way
      to hand over yet.
    - Qt's 'QByteArrayView
      QMessageAuthenticationCode::hashInto(QSpan<std::byte> buffer,
      QSpan<const QByteArrayView> message, QByteArrayView key,
      QCryptographicHash::Algorithm method)': takes a type Python has no way
      to hand over yet.
    """
    raise NotImplementedError(
        "'QMessageAuthenticationCode.hashInto' has no cute function yet. "
        "Qt's 'QByteArrayView "
        "QMessageAuthenticationCode::hashInto(QSpan<char> buffer, "
        "QByteArrayView message, QByteArrayView key, "
        "QCryptographicHash::Algorithm method)': takes a type Python has no "
        "way to hand over yet. Qt's 'QByteArrayView "
        "QMessageAuthenticationCode::hashInto(QSpan<uchar> buffer, "
        "QByteArrayView message, QByteArrayView key, "
        "QCryptographicHash::Algorithm method)': takes a type Python has no "
        "way to hand over yet. Qt's 'QByteArrayView "
        "QMessageAuthenticationCode::hashInto(QSpan<std::byte> buffer, "
        "QByteArrayView message, QByteArrayView key, "
        "QCryptographicHash::Algorithm method)': takes a type Python has no "
        "way to hand over yet. Qt's 'QByteArrayView "
        "QMessageAuthenticationCode::hashInto(QSpan<char> buffer, "
        "QSpan<const QByteArrayView> messageParts, QByteArrayView key, "
        "QCryptographicHash::Algorithm method)': takes a type Python has no "
        "way to hand over yet. Qt's 'QByteArrayView "
        "QMessageAuthenticationCode::hashInto(QSpan<uchar> buffer, "
        "QSpan<const QByteArrayView> messageParts, QByteArrayView key, "
        "QCryptographicHash::Algorithm method)': takes a type Python has no "
        "way to hand over yet. Qt's 'QByteArrayView "
        "QMessageAuthenticationCode::hashInto(QSpan<std::byte> buffer, "
        "QSpan<const QByteArrayView> message, QByteArrayView key, "
        "QCryptographicHash::Algorithm method)': takes a type Python has no "
        "way to hand over yet.")
