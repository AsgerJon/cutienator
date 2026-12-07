"""
QMessageAuthenticationCode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmessageauthenticationcode.h, Qt 6.12.0. Changes made here are
#  lost, save '_findMacBuffer', '_viewOfMacBuffer', 'hashInto', written by
#  hand on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QCryptographicHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Tuple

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
  that Python can call so far, 8 names in all: 'swap', 'reset', 'setKey',
  'addData', 'resultView', 'result', 'hash', 'hashInto'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QMessageAuthenticationCode that Python can read are attributes, 1 in all:
  'd'; see the section 'NAMESPACE'.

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
  - The rituals of Qt's six forms of
    'QMessageAuthenticationCode::hashInto', of 'QSpan<char>', 'QSpan<uchar>'
    and 'QSpan<std::byte>', with one message and with the message in parts:
    each takes a QSpan by its address, and Python makes no QSpan. 'hashInto'
    stands on rituals written by hand instead; see 'What to expect'.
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
  - Qt's 'hashInto', which writes the code into a QSpan, is written by
    hand, on the hand rituals 'ritual_cute_mac_hash_into' and
    'ritual_cute_mac_hash_into_parts': the span is a writable object of
    Python holding single bytes, as a bytearray, which Qt writes where it
    is, and the parts of a message are any iterable of QByteArrayView
    objects, so 'hashInto(bytearray(32), message, key, method)' and
    'hashInto(bytearray(32), [part, part], key, method)'. What comes back
    is a QByteArrayView of the bytes written, holding the memory, or a
    null one where the memory is too small, as in Qt. The forms of 'char',
    'uchar' and 'std::byte' are one in Python, as Qt's forms of 'char' and
    'uchar' call that of 'std::byte'.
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
  @overload(object, object, QByteArrayView, QCryptographicHash.Algorithm)
  def hashInto(
      buffer: object,
      message: object,
      key: QByteArrayView,
      method: QCryptographicHash.Algorithm,
  ) -> QByteArrayView:
    """
    Writes the authentication code of a message, whole or in parts, into
    memory Python holds and gives a view of it, as Qt's six forms of
    'QMessageAuthenticationCode::hashInto': 'QByteArrayView
    hashInto(QSpan<std::byte> buffer, QByteArrayView message,
    QByteArrayView key, QCryptographicHash::Algorithm method)', the same
    with 'QSpan<const QByteArrayView> message', the parts, and the forms
    of 'QSpan<char>' and 'QSpan<uchar>' of both, which make the same span
    of 'std::byte' of the memory and call them. Written by hand, on the
    hand rituals 'ritual_cute_mac_hash_into' and
    'ritual_cute_mac_hash_into_parts': the rituals of Qt's forms take a
    QSpan by its address, and Python makes no QSpan.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessageauthenticationcode.html#hashInto

    How it reaches Qt
    -----------------

    One declaration takes both of Qt's forms of the message, as the
    declaration of the form of one QByteArrayView does not fit on the one
    line by which the next class run finds a function kept by hand. It
    picks the form as C++ does: a QByteArrayView is the whole message,
    anything else the parts.

    Parameters
    ----------

    buffer : object
      The memory Qt writes the code into, Qt's QSpan: a writable object
      with the buffer protocol holding one row of single bytes in one
      piece, as a bytearray, a writable memoryview of one, an array.array
      of 'b' or 'B', or an array of 'ctypes.c_char' or 'ctypes.c_ubyte'.
      Qt writes it where it is, as many bytes as the code has, from the
      start: 32 for 'Sha256'. Nothing is written where it is too small.

    message : object
      The message: a QByteArrayView, passed on as a value, which Qt reads
      and which stays Python's own; or the message in parts, Qt's
      QSpan<const QByteArrayView>: a list, a tuple, a generator or any
      other iterable of Python holding QByteArrayView objects and nothing
      else, whose code is that of the parts one after the other. An empty
      one is the empty message.

    key : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    method : QCryptographicHash.Algorithm
      Passed on as its number.

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView, which Python owns, of the bytes of
      'buffer' that hold the code, as Qt's sub-span of it: it holds
      'buffer' for as long as it lives, and shows what 'buffer' holds,
      so a change of 'buffer' shows in it. A null view, holding nothing,
      where 'buffer' is too small for the code, as in Qt.

    Raises
    ------

    TypeError
      'buffer' is no such memory: memory that cannot be written, as
      bytes, a list, a str, or memory whose elements are no single bytes.
      Nothing reaches C++ then.

    TypeException
      'message' is no QByteArrayView and no iterable, or holds something
      that is no QByteArrayView; text, bytes, a bytearray, a memoryview
      or a QByteArray is refused as 'message', as in 'hash'. Nothing
      reaches C++ then.

    ValueError
      'buffer' is not one piece, as a memoryview of every other byte.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in from worktoy.
    import ctypes
    from collections.abc import Iterable
    from worktoy.waitaminute import TypeException
    from . import QByteArray, QByteArrayView
    if isinstance(message, QByteArrayView):
      place, holder, size = QMessageAuthenticationCode._findMacBuffer(
          buffer)
      #  QByteArrayView QMessageAuthenticationCode::hashInto(
      #      QSpan<std::byte> buffer, QByteArrayView message,
      #      QByteArrayView key, QCryptographicHash::Algorithm method)
      address = Rituals.callFrom(
          'QtCore', 'ritual_cute_mac_hash_into',
          place, size, CuteMixin._valueOf(message),
          CuteMixin._valueOf(key), method.value,
      )
      return QMessageAuthenticationCode._viewOfMacBuffer(address, holder)
    #  One message of another type, which iterates over its characters
    #  or numbers, is no message in parts: refused as the message.
    if isinstance(message, (str, bytes, bytearray, memoryview, QByteArray)):
      raise TypeException('message', message, QByteArrayView)
    try:
      iterator = iter(message)
    except TypeError as typeError:
      raise TypeException('message', message, QByteArrayView,
                          Iterable) from typeError
    items = [*iterator]
    for index, item in enumerate(items):
      if not isinstance(item, QByteArrayView):
        raise TypeException('message[%d]' % index, item, QByteArrayView)
    place, holder, size = QMessageAuthenticationCode._findMacBuffer(buffer)
    #  The ritual takes the addresses of the views, as an array, and their
    #  count. 'items' holds the views until it has run.
    addresses = [CuteMixin._valueOf(item) for item in items]
    array = (ctypes.c_void_p * len(items))(*addresses)
    #  QByteArrayView QMessageAuthenticationCode::hashInto(QSpan<std::byte>
    #      buffer, QSpan<const QByteArrayView> message, QByteArrayView key,
    #      QCryptographicHash::Algorithm method)
    address = Rituals.callFrom(
        'QtCore', 'ritual_cute_mac_hash_into_parts',
        place, size, ctypes.addressof(array), len(items),
        CuteMixin._valueOf(key), method.value,
    )
    return QMessageAuthenticationCode._viewOfMacBuffer(address, holder)

  @staticmethod
  def _findMacBuffer(buffer: object) -> Tuple[int, Any, int]:
    """
    Gives what the hand rituals of 'hashInto' take in the place of Qt's
    QSpan of the memory Qt writes: where the memory begins and what holds
    it, and its size in bytes. Written by hand. The memory is not copied,
    so what Qt writes is seen in 'buffer'; a bytearray cannot change its
    length while what holds it lives.

    Raises
    ------

    TypeError
      'buffer' has no buffer protocol, cannot be written, or holds
      elements that are no single bytes, or no row of them.

    ValueError
      'buffer' is not one piece.
    """
    try:
      shape = memoryview(buffer)
    except TypeError:
      shape = None
    if shape is not None:
      sort = shape.format.lstrip('@=<>!')
      if sort not in ('c', 'b', 'B') or shape.ndim != 1:
        shape = None
    if shape is None:
      infoSpec = """Qt's 'QMessageAuthenticationCode::hashInto' writes
      into a span of single bytes: give a bytearray or other writable
      memory holding one row of single bytes, not a '%s'."""
      raise TypeError(' '.join((infoSpec % type(buffer).__name__).split()))
    if not shape.c_contiguous:
      raise ValueError('The memory handed to Qt is not one piece.')
    place, holder = CuteMixin._memoryOf(buffer, None, True)
    return place, holder, shape.nbytes

  @staticmethod
  def _viewOfMacBuffer(address: int, held: Any) -> QByteArrayView:
    """
    Gives the cute QByteArrayView of what a hand ritual of 'hashInto'
    gave back, which Python owns: where it is not null, it shows bytes of
    the memory Qt wrote, and holds 'held', which holds that memory, for
    as long as it lives. Written by hand.
    """
    from . import QByteArrayView
    view = QByteArrayView._cuteOwning(address)
    if not view.isNull():
      view.__kept_bytes__ = (held,)
    return view
