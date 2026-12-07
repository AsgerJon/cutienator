"""
QCryptographicHash binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcryptographichash.h, Qt 6.12.0. Changes made here are lost,
#  save '_findHashBuffer', 'hashInto', written by hand on 2026-12-06 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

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


class QCryptographicHash(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCryptographicHash: a plain Python object standing in
  front of one C++ QCryptographicHash.

  What exists
  -----------

  Every function of Qt's QCryptographicHash that has a ritual and that Python
  can call so far, 10 names in all: 'swap', 'reset', 'algorithm',
  'addData', 'result', 'resultView', 'hash', 'hashInto', 'hashLength',
  'supportsAlgorithm'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QCryptographicHash that Python can
  read are attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCryptographicHash::QCryptographicHash(QCryptographicHash
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QCryptographicHash::~QCryptographicHash()': the destructor: Python
    never removes a C++ QCryptographicHash.
  - Qt's 'QCryptographicHash
    &QCryptographicHash::operator=(QCryptographicHash &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'writes the data member QCryptographicHashPrivate *
    QCryptographicHash::d': a data member of a type Python has no way to hand
    over yet.

  What has no ritual
  ------------------

  5 of the 26 functions Qt declares: 3 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QCryptographicHash is created at the first use, not by
    'QCryptographicHash(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCryptographicHash.
  - Qt's six forms of 'hashInto', taking a QSpan, are written by hand, on
    rituals written by hand: the span Qt writes the hash into is writable
    memory of Python, as a bytearray, and the span of views to hash any
    iterable of QByteArrayView, as 'hashInto(buffer, [first, second],
    method)'. Qt's rituals of the six, which take a C++ QSpan, are not
    used.
  """

  #  The enums Qt writes inside QCryptographicHash, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Algorithm(CuteNum):
    """
    The enum 'QCryptographicHash::Algorithm' of Qt, with the 28 names Qt
    gives in it.
    """

    Md4 = Kee[int](0)
    Md5 = Kee[int](1)
    Sha1 = Kee[int](2)
    Sha224 = Kee[int](3)
    Sha256 = Kee[int](4)
    Sha384 = Kee[int](5)
    Sha512 = Kee[int](6)
    Keccak_224 = Kee[int](7)
    Keccak_256 = Kee[int](8)
    Keccak_384 = Kee[int](9)
    Keccak_512 = Kee[int](10)
    RealSha3_224 = Kee[int](11)
    RealSha3_256 = Kee[int](12)
    RealSha3_384 = Kee[int](13)
    RealSha3_512 = Kee[int](14)
    Sha3_224 = Kee[int](11)
    Sha3_256 = Kee[int](12)
    Sha3_384 = Kee[int](13)
    Sha3_512 = Kee[int](14)
    Blake2b_160 = Kee[int](15)
    Blake2b_256 = Kee[int](16)
    Blake2b_384 = Kee[int](17)
    Blake2b_512 = Kee[int](18)
    Blake2s_128 = Kee[int](19)
    Blake2s_160 = Kee[int](20)
    Blake2s_224 = Kee[int](21)
    Blake2s_256 = Kee[int](22)
    NumAlgorithms = Kee[int](23)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArrayView, Algorithm)
  def hash(data: QByteArrayView, method: Algorithm) -> QByteArray:
    """
    Calls Qt's 'QByteArray QCryptographicHash::hash(QByteArrayView data,
    Algorithm method)'.

    Qt's own words: https://doc.qt.io/qt-6/qcryptographichash.html#hash

    Parameters
    ----------

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    method : Algorithm
      Passed on as its number.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QCryptographicHash::hash(QByteArrayView data, Algorithm
    #      method)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QCryptographicHash4hashE14QByteArrayViewNS_9AlgorithmE',
        CuteMixin._valueOf(data), method.value,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(Algorithm)
  def hashLength(method: Algorithm) -> int:
    """
    Calls Qt's 'int QCryptographicHash::hashLength(Algorithm method)'.

    Qt's own words: https://doc.qt.io/qt-6/qcryptographichash.html#hashLength

    Parameters
    ----------

    method : Algorithm
      Passed on as its number.
    """
    #  int QCryptographicHash::hashLength(Algorithm method)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN18QCryptographicHash10hashLengthENS_9AlgorithmE',
        method.value,
    )

  @staticmethod
  @overload(Algorithm)
  def supportsAlgorithm(method: Algorithm) -> bool:
    """
    Calls Qt's 'bool QCryptographicHash::supportsAlgorithm(Algorithm
    method)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcryptographichash.html#supportsAlgorithm

    Parameters
    ----------

    method : Algorithm
      Passed on as its number.
    """
    #  bool QCryptographicHash::supportsAlgorithm(Algorithm method)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QCryptographicHash17supportsAlgorithmENS_9AlgorithmE',
        method.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCryptographicHash'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCryptographicHash, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QCryptographicHashPrivate *
    QCryptographicHash::d'.
    """
    #  reads the data member QCryptographicHashPrivate *
    #      QCryptographicHash::d
    return self.uglySide.call('ritual_get_18QCryptographicHash1d')

  def algorithm(self) -> Algorithm:
    """
    Calls Qt's 'Algorithm QCryptographicHash::algorithm() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcryptographichash.html#algorithm

    Returns
    -------

    Algorithm
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Algorithm(number)' gives.
    """
    #  Algorithm QCryptographicHash::algorithm() const
    return QCryptographicHash.Algorithm(self.uglySide.call(
        'ritual_ZNK18QCryptographicHash9algorithmEv',
    ))

  def result(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QCryptographicHash::result() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcryptographichash.html#result

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QCryptographicHash::result() const
    address = self.uglySide.call('ritual_ZNK18QCryptographicHash6resultEv')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def resultView(self) -> QByteArrayView:
    """
    Calls Qt's 'QByteArrayView QCryptographicHash::resultView() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcryptographichash.html#resultView

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayView QCryptographicHash::resultView() const
    address = self.uglySide.call(
        'ritual_ZNK18QCryptographicHash10resultViewEv',
    )
    from . import QByteArrayView
    return QByteArrayView._cuteOwning(address)

  @staticmethod
  def _findHashBuffer(buffer: object) -> tuple:
    """
    Gives what the rituals of 'hashInto' take in the place of Qt's
    'QSpan<char>' or 'QSpan<uchar>': where the memory begins, what holds
    it for the call, its size in bytes, and 0 for memory of 'char' or 1
    for memory of 'uchar', by the type of its elements. Written by hand.

    Raises
    ------

    TypeError
      'buffer' is no writable memory of single bytes.

    ValueError
      'buffer' is not one piece.
    """
    try:
      shape = memoryview(buffer)
    except TypeError:
      shape = None
    sort = None
    if shape is not None and shape.ndim:
      sort = shape.format.lstrip('@=<>!')
    if sort not in ('c', 'b', 'B') or shape.readonly:
      infoSpec = """Qt's 'QCryptographicHash::hashInto' writes the hash
      into a span of single bytes: give writable memory of single bytes,
      as a bytearray, not a '%s'."""
      raise TypeError(' '.join((infoSpec % type(buffer).__name__).split()))
    address, held = CuteMixin._memoryOf(buffer, None, True)
    return address, held, shape.nbytes, 1 if sort == 'B' else 0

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

  @overload(Algorithm)
  def __init__(self, method: Algorithm) -> None:
    """
    Notes what was given, for Qt's
    'QCryptographicHash::QCryptographicHash(Algorithm method)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcryptographichash.html#QCryptographicHash

    Parameters
    ----------

    method : Algorithm
      Passed on as its number.
    """
    #  QCryptographicHash::QCryptographicHash(Algorithm method)
    self._noteCreation(QCryptographicHash, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QCryptographicHashC1ENS_9AlgorithmE',
        method.value,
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
  def swap(self, other: QCryptographicHash) -> None:
    """
    Calls Qt's 'void QCryptographicHash::swap(QCryptographicHash &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qcryptographichash.html#swap

    Parameters
    ----------

    other : QCryptographicHash
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QCryptographicHash::swap(QCryptographicHash &other)
    self.uglySide.call(
        'ritual_ZN18QCryptographicHash4swapERS_', self._addressOf(other),
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QCryptographicHash::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qcryptographichash.html#reset
    """
    #  void QCryptographicHash::reset()
    self.uglySide.call('ritual_ZN18QCryptographicHash5resetEv')

  @overload(bytes)
  def addData(self, data: bytes) -> None:
    """
    Calls Qt's 'void QCryptographicHash::addData(const char *data, qsizetype
    length)'.

    Qt's own words: https://doc.qt.io/qt-6/qcryptographichash.html#addData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  void QCryptographicHash::addData(const char *data, qsizetype length)
    self.uglySide.call(
        'ritual_ZN18QCryptographicHash7addDataEPKcx', data, len(data),
    )

  @overload(QByteArrayView)
  def addData(self, data: QByteArrayView) -> None:
    """
    Calls Qt's 'void QCryptographicHash::addData(QByteArrayView data)'.

    Qt's own words: https://doc.qt.io/qt-6/qcryptographichash.html#addData

    Parameters
    ----------

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  void QCryptographicHash::addData(QByteArrayView data)
    self.uglySide.call(
        'ritual_ZN18QCryptographicHash7addDataE14QByteArrayView',
        self._valueOf(data),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def addData(self, device: Optional[QIODevice]) -> bool:
    """
    Calls Qt's 'bool QCryptographicHash::addData(QIODevice *device)'.

    Qt's own words: https://doc.qt.io/qt-6/qcryptographichash.html#addData

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCryptographicHash::addData(QIODevice *device)
    return self.uglySide.call(
        'ritual_ZN18QCryptographicHash7addDataEP9QIODevice',
        self._addressOf(device),
    )

  @staticmethod
  @overload(object, QByteArrayView, Algorithm)
  def hashInto(
      buffer: object,
      data: QByteArrayView,
      method: Algorithm,
  ) -> QByteArrayView:
    """
    Writes the hash of 'data' into memory of Python and gives a view of
    it, as Qt's 'QByteArrayView QCryptographicHash::hashInto(QSpan<char>
    buffer, QByteArrayView data, Algorithm method)' and its forms with
    'QSpan<uchar>' and 'QSpan<std::byte>'. Written by hand, on the ritual
    'ritual_cute_hash_into' written by hand on 2026-12-06: the span is
    writable memory of Python, handed to Qt as where it begins and its
    size. Of Qt's three forms, the type of the memory picks the one with
    'char' or with 'uchar'; Qt hands both to its form with 'std::byte',
    which Python has no type for.

    Qt's own words: https://doc.qt.io/qt-6/qcryptographichash.html#hashInto

    Parameters
    ----------

    buffer : object
      The memory Qt writes the hash into, from its start: a bytearray, a
      writable memoryview, an array.array of 'b' or 'B', or an array of
      'ctypes.c_char' or 'ctypes.c_ubyte', in one piece. Qt needs
      'hashLength(method)' bytes of it.

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    method : Algorithm
      Passed on as its number.

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView, which Python owns, showing the hash where
      Qt wrote it, at the start of 'buffer'. It holds 'buffer' for as long
      as it lives, so a bytearray cannot change its length meanwhile. A
      null view where 'buffer' is smaller than the hash: Qt then writes
      nothing.

    Raises
    ------

    TypeError
      'buffer' is no writable memory of single bytes: bytes, a str, a list
      or an int, as C++ makes no 'QSpan<char>' of them.

    ValueError
      'buffer' is not one piece, as a memoryview of every other byte.
    """
    address, held, size, elements = QCryptographicHash._findHashBuffer(
        buffer)
    #  QByteArrayView QCryptographicHash::hashInto(QSpan<char> buffer,
    #      QByteArrayView data, Algorithm method)
    found = Rituals.callFrom(
        'QtCore', 'ritual_cute_hash_into',
        address, size, elements, CuteMixin._valueOf(data), method.value,
    )
    from . import QByteArrayView
    view = QByteArrayView._cuteOwning(found)
    #  The view has the address of the memory alone: what holds it lives as
    #  long as the cute object.
    view.__kept_bytes__ = (held,)
    return view

  @staticmethod
  @overload(object, object, Algorithm)
  def hashInto(
      buffer: object,
      data: object,
      method: Algorithm,
  ) -> QByteArrayView:
    """
    Writes the hash of several views, one after the other, into memory of
    Python and gives a view of it, as Qt's 'QByteArrayView
    QCryptographicHash::hashInto(QSpan<char> buffer, QSpan<const
    QByteArrayView> data, Algorithm method)' and its forms with
    'QSpan<uchar>' and 'QSpan<std::byte>'. Written by hand, on the ritual
    'ritual_cute_hash_into_parts' written by hand on 2026-12-06: the span
    of views is any iterable of QByteArrayView, as
    'hashInto(buffer, [first, second], method)'; the memory is as for the
    form taking one view.

    Qt's own words: https://doc.qt.io/qt-6/qcryptographichash.html#hashInto

    Parameters
    ----------

    buffer : object
      The memory Qt writes the hash into; see the form taking one view.

    data : object
      A list, a tuple, a generator or any other iterable of Python,
      holding QByteArrayView objects and nothing else. Qt adds each to the
      hash, in this order. An empty one gives the hash of no bytes.

    method : Algorithm
      Passed on as its number.

    Returns
    -------

    QByteArrayView
      As for the form taking one view.

    Raises
    ------

    TypeError
      'buffer' is no writable memory of single bytes.

    TypeException
      'data' is no iterable, or holds something that is no
      QByteArrayView. Nothing reaches C++ then.

    ValueError
      'buffer' is not one piece.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in from worktoy.
    import ctypes
    from typing import Iterable
    from worktoy.waitaminute import TypeException
    from . import QByteArrayView
    try:
      iterator = iter(data)
    except TypeError as typeError:
      raise TypeException('data', data, Iterable) from typeError
    items = [*iterator]
    for index, item in enumerate(items):
      if not isinstance(item, QByteArrayView):
        raise TypeException('data[%d]' % index, item, QByteArrayView)
    address, held, size, elements = QCryptographicHash._findHashBuffer(
        buffer)
    #  The ritual takes the addresses of the views, as an array, and their
    #  count. 'items' holds the views until it has run.
    addresses = [CuteMixin._valueOf(item) for item in items]
    array = (ctypes.c_void_p * len(items))(*addresses)
    #  QByteArrayView QCryptographicHash::hashInto(QSpan<char> buffer,
    #      QSpan<const QByteArrayView> data, Algorithm method)
    found = Rituals.callFrom(
        'QtCore', 'ritual_cute_hash_into_parts',
        address, size, elements, ctypes.addressof(array), len(items),
        method.value,
    )
    view = QByteArrayView._cuteOwning(found)
    #  The view has the address of the memory alone: what holds it lives as
    #  long as the cute object.
    view.__kept_bytes__ = (held,)
    return view
