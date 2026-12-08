"""
Qt3DCore::Debug::AspectCommandDebugger binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/aspectcommanddebugger_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DCore::Debug::AspectCommandDebugger to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtNetwork import QTcpServer
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaObject
  from ..QtNetwork import QTcpSocket
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QTcpSocket = WAIT['QTcpSocket']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AspectCommandDebugger(QTcpServer):
  """
  The cute side of Qt's Qt3DCore::Debug::AspectCommandDebugger: a plain
  Python object standing in front of one C++
  Qt3DCore::Debug::AspectCommandDebugger.

  It is built on the cute 'QTcpServer', as Qt's
  Qt3DCore::Debug::AspectCommandDebugger is built on Qt's QTcpServer, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::Debug::AspectCommandDebugger that has a
  ritual and that Python can call so far, 7 names in all: 'metaObject', 'tr',
  'initialize', 'asynchronousReplyFinished', 'sendReply',
  'onCommandReceived', 'executeCommand'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  Qt3DCore::Debug::AspectCommandDebugger that Python can read are attributes,
  3 in all: 'm_connections', 'm_service', 'm_readBuffer'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DCore::Debug::AspectCommandDebugger::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    Qt3DCore::Debug::AspectCommandDebugger::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DCore::Debug::AspectCommandDebugger is created at the first
    use, not by 'Qt3DCore::Debug::AspectCommandDebugger(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::Debug::AspectCommandDebugger.
  - Qt tells when it has removed the C++
    Qt3DCore::Debug::AspectCommandDebugger. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
  """

  #  The classes Qt writes inside Qt3DCore::Debug::AspectCommandDebugger,
  #  each a class in here as in C++.

  class ReadBuffer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer:
    a plain Python object standing in front of one C++
    Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer.

    C++ hands a Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer around as
    a copy, so every C++ Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer
    that has a ritual and that Python can call so far, 3 names in all:
    'size', 'insert', 'trim'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer that Python can read
    are attributes, 3 in all: 'buffer', 'startIdx', 'endIdx'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::~ReadBuffer()':
      the destructor: Python removes its C++
      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer is created
      at the first use, not by
      'Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer
      back gives a copy the ritual made for Python, in a new cute
      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QByteArray = WAIT['QByteArray']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer'

    #  Qt's '~Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer()'. Naming
    #  it makes this a value class: Python owns every C++
    #  Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger10ReadBufferD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    buffer = Field()
    startIdx = Field()
    endIdx = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @buffer.GET
    def _getBuffer(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::buffer' in place:
      what it gives stands for the member itself, and a change made through
      it changes this Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer. It
      keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::buffer
      address = self.uglySide.call(
          'ritual_get_8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer6bu'
          'ffer',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @startIdx.GET
    def _getStartIdx(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::startIdx'.
      """
      #  reads the data member qsizetype
      #      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::startIdx
      return self.uglySide.call(
          'ritual_get_8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer8st'
          'artIdx',
      )

    @endIdx.GET
    def _getEndIdx(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::endIdx'.
      """
      #  reads the data member qsizetype
      #      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::endIdx
      return self.uglySide.call(
          'ritual_get_8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer6en'
          'dIdx',
      )

    def size(self) -> int:
      """
      Calls Qt's 'qsizetype
      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::size() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dcore-debug-aspectcommanddebugger-readbuffer.html
      """
      #  qsizetype Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::size()
      #      const
      return self.uglySide.call(
          'ritual_ZNK8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer4siz'
          'eEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @buffer.SET
    def _setBuffer(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::buffer'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('buffer', value, QByteArray)
      #  writes the data member QByteArray
      #      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::buffer
      self.uglySide.call(
          'ritual_set_8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer6bu'
          'ffer',
          self._valueOf(value),
      )

    @startIdx.SET
    def _setStartIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::startIdx'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('startIdx', value, int)
      #  writes the data member qsizetype
      #      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::startIdx
      self.uglySide.call(
          'ritual_set_8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer8st'
          'artIdx',
          value,
      )

    @endIdx.SET
    def _setEndIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::endIdx'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('endIdx', value, int)
      #  writes the data member qsizetype
      #      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::endIdx
      self.uglySide.call(
          'ritual_set_8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer6en'
          'dIdx',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ReadBuffer:
      """
      Gives a new Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer made by
      Qt's copy constructor: a C++
      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer of its own, which
      Python owns, holding what this one holds.
      """
      return AspectCommandDebugger.ReadBuffer(self)

    def __deepcopy__(self, memo: dict) -> ReadBuffer:
      """As '__copy__': C++ copies a Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer whole."""
      return AspectCommandDebugger.ReadBuffer(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::ReadBuffer()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dcore-debug-aspectcommanddebugger-readbuffer.html
      """
      #  Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::ReadBuffer()
      self._noteCreation(
          AspectCommandDebugger.ReadBuffer, lambda: Rituals.callFrom(
              'Qt3DCore',
              'ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger10ReadBufferC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: AspectCommandDebugger.ReadBuffer) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::ReadBuffer(const
      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dcore-debug-aspectcommanddebugger-readbuffer.html

      Parameters
      ----------

      other : AspectCommandDebugger.ReadBuffer
        Passed on as a value: Qt reads the C++
        Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer, which stays
        Python's own.
      """
      #  Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::ReadBuffer(const
      #      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer &other)
      self._noteCreation(
          AspectCommandDebugger.ReadBuffer, lambda: Rituals.callFrom(
              'Qt3DCore',
              'ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger10ReadBufferC'
              '1ERKS2_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QByteArray)
    def insert(self, array: QByteArray) -> None:
      """
      Calls Qt's 'void
      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::insert(const
      QByteArray &array)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dcore-debug-aspectcommanddebugger-readbuffer.html

      Parameters
      ----------

      array : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.
      """
      #  void
      #      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::insert(const
      #      QByteArray &array)
      self.uglySide.call(
          'ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer6inse'
          'rtERK10QByteArray',
          self._valueOf(array),
      )

    def trim(self) -> None:
      """
      Calls Qt's 'void
      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::trim()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dcore-debug-aspectcommanddebugger-readbuffer.html
      """
      #  void Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::trim()
      self.uglySide.call(
          'ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer4trim'
          'Ev',
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString Qt3DCore::Debug::AspectCommandDebugger::tr(const char
    *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-debug-aspectcommanddebugger.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DCore::Debug::AspectCommandDebugger::tr(const char *s,
    #      const char *c, int n)
    return Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger2trEPKcS3_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::Debug::AspectCommandDebugger'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::Debug::AspectCommandDebugger, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_connections = Field()
  m_service = Field()
  m_readBuffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_connections.GET
  def _getM_connections(self) -> QList[QTcpSocket]:
    """
    Reads Qt's data member 'QList<QTcpSocket *>
    Qt3DCore::Debug::AspectCommandDebugger::m_connections' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DCore::Debug::AspectCommandDebugger. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QTcpSocket *>
    #      Qt3DCore::Debug::AspectCommandDebugger::m_connections
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore5Debug21AspectCommandDebugger13m_connections',
    )
    from ..QtNetwork import QTcpSocket
    return QList[QTcpSocket]._cuteInside(address, self)

  @m_service.GET
  def _getM_service(self) -> Optional[Qt3DCore.QSystemInformationService]:
    """
    Reads Qt's data member 'Qt3DCore::QSystemInformationService *
    Qt3DCore::Debug::AspectCommandDebugger::m_service'.
    """
    #  reads the data member QSystemInformationService *
    #      Qt3DCore::Debug::AspectCommandDebugger::m_service
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore5Debug21AspectCommandDebugger9m_service',
    )
    return Qt3DCore.QSystemInformationService._cuteAt(address)

  @m_readBuffer.GET
  def _getM_readBuffer(self) -> ReadBuffer:
    """
    Reads Qt's data member
    'Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer
    Qt3DCore::Debug::AspectCommandDebugger::m_readBuffer' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DCore::Debug::AspectCommandDebugger. It keeps this object alive
    while it is held.
    """
    #  reads the data member ReadBuffer
    #      Qt3DCore::Debug::AspectCommandDebugger::m_readBuffer
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore5Debug21AspectCommandDebugger12m_readBuffer',
    )
    return Qt3DCore.Debug.AspectCommandDebugger.ReadBuffer._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *Qt3DCore::Debug::AspectCommandDebugger::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-debug-aspectcommanddebugger.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *Qt3DCore::Debug::AspectCommandDebugger::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore5Debug21AspectCommandDebugger10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_connections.SET
  def _setM_connections(self, value: QList[QTcpSocket]) -> None:
    """
    Writes Qt's data member 'QList<QTcpSocket *>
    Qt3DCore::Debug::AspectCommandDebugger::m_connections'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QTcpSocket
    if isinstance(value, (list, tuple)):
      value = QList[QTcpSocket](value)
    if not isinstance(value, QList[QTcpSocket]):
      raise TypeException('m_connections', value, QList[QTcpSocket])
    #  writes the data member QList<QTcpSocket *>
    #      Qt3DCore::Debug::AspectCommandDebugger::m_connections
    self.uglySide.call(
        'ritual_set_8Qt3DCore5Debug21AspectCommandDebugger13m_connections',
        self._valueOf(value),
    )

  @m_service.SET
  def _setM_service(self, value: Qt3DCore.QSystemInformationService) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QSystemInformationService *
    Qt3DCore::Debug::AspectCommandDebugger::m_service'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QSystemInformationService, NoneType)):
      raise TypeException(
          'm_service', value, Qt3DCore.QSystemInformationService, NoneType)
    #  writes the data member QSystemInformationService *
    #      Qt3DCore::Debug::AspectCommandDebugger::m_service
    self.uglySide.call(
        'ritual_set_8Qt3DCore5Debug21AspectCommandDebugger9m_service',
        self._addressOf(value),
    )

  @m_readBuffer.SET
  def _setM_readBuffer(self, value: ReadBuffer) -> None:
    """
    Writes Qt's data member
    'Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer
    Qt3DCore::Debug::AspectCommandDebugger::m_readBuffer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.Debug.AspectCommandDebugger.ReadBuffer):
      raise TypeException(
          'm_readBuffer', value, Qt3DCore.Debug.AspectCommandDebugger.ReadBuffer)
    #  writes the data member ReadBuffer
    #      Qt3DCore::Debug::AspectCommandDebugger::m_readBuffer
    self.uglySide.call(
        'ritual_set_8Qt3DCore5Debug21AspectCommandDebugger12m_readBuffer',
        self._valueOf(value),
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

  @overload()
  @overload(WAIT['Qt3DCore.QSystemInformationService'])
  @overload(NoneType)
  def __init__(
      self,
      parent: Optional[Qt3DCore.QSystemInformationService] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::Debug::AspectCommandDebugger::AspectCommandDebugger(
    QSystemInformationService *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-debug-aspectcommanddebugger.html

    Parameters
    ----------

    parent : Optional[Qt3DCore.QSystemInformationService]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DCore::Debug::AspectCommandDebugger::AspectCommandDebugger(
    #      QSystemInformationService *parent)
    self._noteCreation(AspectCommandDebugger, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore5Debug21AspectCommandDebuggerC1EPNS_25QSystemInf'
        'ormationServiceE',
        self._addressOf(parent),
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

  def initialize(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::Debug::AspectCommandDebugger::initialize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-debug-aspectcommanddebugger.html
    """
    #  void Qt3DCore::Debug::AspectCommandDebugger::initialize()
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger10initializeEv',
    )

  @overload(WAIT['Qt3DCore.Debug.AsynchronousCommandReply'])
  @overload(NoneType)
  def asynchronousReplyFinished(
      self,
      reply: Optional[Qt3DCore.Debug.AsynchronousCommandReply],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::Debug::AspectCommandDebugger::asynchronousReplyFinished(
    AsynchronousCommandReply *reply)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-debug-aspectcommanddebugger.html

    Parameters
    ----------

    reply : Optional[Qt3DCore.Debug.AsynchronousCommandReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      Qt3DCore::Debug::AspectCommandDebugger::asynchronousReplyFinished(
    #      AsynchronousCommandReply *reply)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger25asynchronousReply'
        'FinishedEPNS0_24AsynchronousCommandReplyE',
        self._addressOf(reply),
    )

  @overload(QTcpSocket, QByteArray)
  @overload(NoneType, QByteArray)
  def sendReply(
      self,
      socket: Optional[QTcpSocket],
      data: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::Debug::AspectCommandDebugger::sendReply(QTcpSocket *socket,
    const QByteArray &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-debug-aspectcommanddebugger.html

    Parameters
    ----------

    socket : Optional[QTcpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void Qt3DCore::Debug::AspectCommandDebugger::sendReply(QTcpSocket
    #      *socket, const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger9sendReplyEP10QTcpS'
        'ocketRK10QByteArray',
        self._addressOf(socket), self._valueOf(data),
    )

  @overload(QTcpSocket)
  @overload(NoneType)
  def onCommandReceived(self, socket: Optional[QTcpSocket]) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::Debug::AspectCommandDebugger::onCommandReceived(QTcpSocket
    *socket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-debug-aspectcommanddebugger.html

    Parameters
    ----------

    socket : Optional[QTcpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::Debug::AspectCommandDebugger::onCommandReceived(
    #      QTcpSocket *socket)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger17onCommandReceived'
        'EP10QTcpSocket',
        self._addressOf(socket),
    )

  @overload(str, QTcpSocket)
  @overload(str, NoneType)
  def executeCommand(
      self,
      command: str,
      socket: Optional[QTcpSocket],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::Debug::AspectCommandDebugger::executeCommand(const QString
    &command, QTcpSocket *socket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-debug-aspectcommanddebugger.html

    Parameters
    ----------

    command : str
      Passed on as it is: a QString is made of it for the call.

    socket : Optional[QTcpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::Debug::AspectCommandDebugger::executeCommand(const
    #      QString &command, QTcpSocket *socket)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger14executeCommandERK'
        '7QStringP10QTcpSocket',
        command, self._addressOf(socket),
    )
