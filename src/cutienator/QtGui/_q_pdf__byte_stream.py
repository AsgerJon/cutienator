"""
QPdf::ByteStream binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpdf_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPdf::ByteStream to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QIODevice, QPointF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QPointF = WAIT['QPointF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ByteStream(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPdf::ByteStream: a plain Python object standing in
  front of one C++ QPdf::ByteStream.

  C++ hands a QPdf::ByteStream around as a copy, so every C++
  QPdf::ByteStream behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPdf::ByteStream that has a ritual and that Python
  can call so far, 6 names in all: '__lshift__', 'stream', 'clear',
  'maxMemorySize', 'chunkSize', 'prepareBuffer'. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QPdf::ByteStream that
  Python can read are attributes, 5 in all: 'dev', 'ba',
  'fileBackingEnabled', 'fileBackingActive', 'handleDirty'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPdf::ByteStream::~ByteStream()': the destructor: Python removes
    its C++ QPdf::ByteStream by it, and has no other use for it.
  - Qt's 'ByteStream &QPdf::ByteStream::operator<<(uint val)': takes in
    Python what 'ByteStream &QPdf::ByteStream::operator<<(int val)' takes.
  - Qt's 'ByteStream &QPdf::ByteStream::operator<<(qint64 val)': takes in
    Python what 'ByteStream &QPdf::ByteStream::operator<<(int val)' takes.

  What to expect
  --------------

  - The C++ QPdf::ByteStream is created at the first use, not by
    'QPdf::ByteStream(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPdf::ByteStream back gives a copy the ritual made
    for Python, in a new cute QPdf::ByteStream.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def maxMemorySize() -> int:
    """
    Calls Qt's 'int QPdf::ByteStream::maxMemorySize()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#maxMemorySize
    """
    #  int QPdf::ByteStream::maxMemorySize()
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN4QPdf10ByteStream13maxMemorySizeEv',
    )

  @staticmethod
  def chunkSize() -> int:
    """
    Calls Qt's 'int QPdf::ByteStream::chunkSize()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#chunkSize
    """
    #  int QPdf::ByteStream::chunkSize()
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN4QPdf10ByteStream9chunkSizeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPdf::ByteStream'

  #  Qt's '~QPdf::ByteStream()'. Naming it makes this a value class: Python
  #  owns every C++ QPdf::ByteStream behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN4QPdf10ByteStreamD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPdf::ByteStream, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  dev = Field()
  ba = Field()
  fileBackingEnabled = Field()
  fileBackingActive = Field()
  handleDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dev.GET
  def _getDev(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice * QPdf::ByteStream::dev'.
    """
    #  reads the data member QIODevice * QPdf::ByteStream::dev
    address = self.uglySide.call('ritual_get_4QPdf10ByteStream3dev')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @ba.GET
  def _getBa(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QPdf::ByteStream::ba' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPdf::ByteStream. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QPdf::ByteStream::ba
    address = self.uglySide.call('ritual_get_4QPdf10ByteStream2ba')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @fileBackingEnabled.GET
  def _getFileBackingEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QPdf::ByteStream::fileBackingEnabled'.
    """
    #  reads the data member bool QPdf::ByteStream::fileBackingEnabled
    return self.uglySide.call(
        'ritual_get_4QPdf10ByteStream18fileBackingEnabled',
    )

  @fileBackingActive.GET
  def _getFileBackingActive(self) -> bool:
    """
    Reads Qt's data member 'bool QPdf::ByteStream::fileBackingActive'.
    """
    #  reads the data member bool QPdf::ByteStream::fileBackingActive
    return self.uglySide.call(
        'ritual_get_4QPdf10ByteStream17fileBackingActive',
    )

  @handleDirty.GET
  def _getHandleDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QPdf::ByteStream::handleDirty'.
    """
    #  reads the data member bool QPdf::ByteStream::handleDirty
    return self.uglySide.call('ritual_get_4QPdf10ByteStream11handleDirty')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dev.SET
  def _setDev(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice * QPdf::ByteStream::dev'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('dev', value, QIODevice, NoneType)
    #  writes the data member QIODevice * QPdf::ByteStream::dev
    self.uglySide.call(
        'ritual_set_4QPdf10ByteStream3dev', self._addressOf(value),
    )

  @ba.SET
  def _setBa(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QPdf::ByteStream::ba'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('ba', value, QByteArray)
    #  writes the data member QByteArray QPdf::ByteStream::ba
    self.uglySide.call(
        'ritual_set_4QPdf10ByteStream2ba', self._valueOf(value),
    )

  @fileBackingEnabled.SET
  def _setFileBackingEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdf::ByteStream::fileBackingEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fileBackingEnabled', value, bool)
    #  writes the data member bool QPdf::ByteStream::fileBackingEnabled
    self.uglySide.call(
        'ritual_set_4QPdf10ByteStream18fileBackingEnabled', value,
    )

  @fileBackingActive.SET
  def _setFileBackingActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdf::ByteStream::fileBackingActive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fileBackingActive', value, bool)
    #  writes the data member bool QPdf::ByteStream::fileBackingActive
    self.uglySide.call(
        'ritual_set_4QPdf10ByteStream17fileBackingActive', value,
    )

  @handleDirty.SET
  def _setHandleDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdf::ByteStream::handleDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('handleDirty', value, bool)
    #  writes the data member bool QPdf::ByteStream::handleDirty
    self.uglySide.call('ritual_set_4QPdf10ByteStream11handleDirty', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ByteStream:
    """
    Gives a new QPdf::ByteStream made by Qt's copy constructor: a C++
    QPdf::ByteStream of its own, which Python owns, holding what this one
    holds.
    """
    return ByteStream(self)

  def __deepcopy__(self, memo: dict) -> ByteStream:
    """As '__copy__': C++ copies a QPdf::ByteStream whole."""
    return ByteStream(self)

  @overload(str)
  def __lshift__(self, chr: str) -> Optional[ByteStream]:
    """
    Calls Qt's 'ByteStream &QPdf::ByteStream::operator<<(char chr)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#operator<<

    Parameters
    ----------

    chr : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.

    Returns
    -------

    Optional[ByteStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  ByteStream &QPdf::ByteStream::operator<<(char chr)
    address = self.uglySide.call(
        'ritual_ZN4QPdf10ByteStreamlsEc', chr.encode('latin-1'),
    )
    return ByteStream._cuteAt(address)

  @overload(NoneType)
  def __lshift__(self, str: Optional[str]) -> Optional[ByteStream]:
    """
    Calls Qt's 'ByteStream &QPdf::ByteStream::operator<<(const char *str)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#operator<<

    Parameters
    ----------

    str : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[ByteStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  ByteStream &QPdf::ByteStream::operator<<(const char *str)
    address = self.uglySide.call(
        'ritual_ZN4QPdf10ByteStreamlsEPKc', self._bytesOf(str),
    )
    return ByteStream._cuteAt(address)

  @overload(QByteArray)
  def __lshift__(self, str: QByteArray) -> Optional[ByteStream]:
    """
    Calls Qt's 'ByteStream &QPdf::ByteStream::operator<<(const QByteArray
    &str)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#operator<<

    Parameters
    ----------

    str : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[ByteStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  ByteStream &QPdf::ByteStream::operator<<(const QByteArray &str)
    address = self.uglySide.call(
        'ritual_ZN4QPdf10ByteStreamlsERK10QByteArray', self._valueOf(str),
    )
    return ByteStream._cuteAt(address)

  @overload(THIS)
  def __lshift__(self, src: ByteStream) -> Optional[ByteStream]:
    """
    Calls Qt's 'ByteStream &QPdf::ByteStream::operator<<(const ByteStream
    &src)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#operator<<

    Parameters
    ----------

    src : ByteStream
      Passed on as a value: Qt reads the C++ QPdf::ByteStream, which stays
      Python's own.

    Returns
    -------

    Optional[ByteStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  ByteStream &QPdf::ByteStream::operator<<(const ByteStream &src)
    address = self.uglySide.call(
        'ritual_ZN4QPdf10ByteStreamlsERKS0_', self._valueOf(src),
    )
    return ByteStream._cuteAt(address)

  @overload(float)
  def __lshift__(self, val: float) -> Optional[ByteStream]:
    """
    Calls Qt's 'ByteStream &QPdf::ByteStream::operator<<(qreal val)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#operator<<

    Parameters
    ----------

    val : float
      Passed on as it is.

    Returns
    -------

    Optional[ByteStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  ByteStream &QPdf::ByteStream::operator<<(qreal val)
    address = self.uglySide.call('ritual_ZN4QPdf10ByteStreamlsEd', val)
    return ByteStream._cuteAt(address)

  @overload(int)
  def __lshift__(self, val: int) -> Optional[ByteStream]:
    """
    Calls Qt's 'ByteStream &QPdf::ByteStream::operator<<(int val)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#operator<<

    Parameters
    ----------

    val : int
      Passed on as it is.

    Returns
    -------

    Optional[ByteStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  ByteStream &QPdf::ByteStream::operator<<(int val)
    address = self.uglySide.call('ritual_ZN4QPdf10ByteStreamlsEi', val)
    return ByteStream._cuteAt(address)

  @overload(QPointF)
  def __lshift__(self, p: QPointF) -> Optional[ByteStream]:
    """
    Calls Qt's 'ByteStream &QPdf::ByteStream::operator<<(const QPointF &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#operator<<

    Parameters
    ----------

    p : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    Optional[ByteStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  ByteStream &QPdf::ByteStream::operator<<(const QPointF &p)
    address = self.uglySide.call(
        'ritual_ZN4QPdf10ByteStreamlsERK7QPointF',
        self._valueOf(p, 'QPointF'),
    )
    return ByteStream._cuteAt(address)

  @overload.fallback
  def __lshift__(self, *args: object) -> object:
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
  @overload(bool)
  def __init__(self, fileBacking: bool = False) -> None:
    """
    Notes what was given, for Qt's 'QPdf::ByteStream::ByteStream(bool
    fileBacking)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#ByteStream

    Parameters
    ----------

    fileBacking : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  QPdf::ByteStream::ByteStream(bool fileBacking)
    self._noteCreation(ByteStream, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QPdf10ByteStreamC1Eb', fileBacking,
    ))

  @overload(QByteArray)
  @overload(NoneType)
  @overload(QByteArray, bool)
  @overload(NoneType, bool)
  def __init__(
      self,
      ba: Optional[QByteArray],
      fileBacking: bool = False,
  ) -> None:
    """
    Notes what was given, for Qt's 'QPdf::ByteStream::ByteStream(QByteArray
    *ba, bool fileBacking)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#ByteStream

    Parameters
    ----------

    ba : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fileBacking : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  QPdf::ByteStream::ByteStream(QByteArray *ba, bool fileBacking)
    self._noteCreation(ByteStream, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QPdf10ByteStreamC1EP10QByteArrayb',
        self._addressOf(ba), fileBacking,
    ))

  @overload(THIS)
  def __init__(self, other: ByteStream) -> None:
    """
    Notes what was given, for Qt's 'QPdf::ByteStream::ByteStream(const
    QPdf::ByteStream &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#ByteStream

    Parameters
    ----------

    other : ByteStream
      Passed on as a value: Qt reads the C++ QPdf::ByteStream, which stays
      Python's own.
    """
    #  QPdf::ByteStream::ByteStream(const QPdf::ByteStream &other)
    self._noteCreation(ByteStream, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QPdf10ByteStreamC1ERKS0_', self._valueOf(other),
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

  def stream(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QPdf::ByteStream::stream()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#stream

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QPdf::ByteStream::stream()
    address = self.uglySide.call('ritual_ZN4QPdf10ByteStream6streamEv')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  def clear(self) -> None:
    """
    Calls Qt's 'void QPdf::ByteStream::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#clear
    """
    #  void QPdf::ByteStream::clear()
    self.uglySide.call('ritual_ZN4QPdf10ByteStream5clearEv')

  def prepareBuffer(self) -> None:
    """
    Calls Qt's 'void QPdf::ByteStream::prepareBuffer()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdf-bytestream.html#prepareBuffer
    """
    #  void QPdf::ByteStream::prepareBuffer()
    self.uglySide.call('ritual_ZN4QPdf10ByteStream13prepareBufferEv')
