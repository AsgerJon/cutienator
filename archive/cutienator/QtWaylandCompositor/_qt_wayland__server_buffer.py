"""
QtWayland::ServerBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwlserverbufferintegration_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtWayland::ServerBuffer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
  from ..QtOpenGL import QOpenGLTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ServerBuffer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtWayland::ServerBuffer: a plain Python object
  standing in front of one C++ QtWayland::ServerBuffer.

  What exists
  -----------

  Every function of Qt's QtWayland::ServerBuffer that has a ritual and that
  Python can call so far, 7 names in all: 'resourceForClient', 'bufferInUse',
  'toOpenGlTexture', 'releaseOpenGlTexture', 'isYInverted', 'size', 'format'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QtWayland::ServerBuffer that Python can read are attributes, 2 in all:
  'm_size', 'm_format'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtWayland::ServerBuffer::~ServerBuffer()': the destructor: Python
    never removes a C++ QtWayland::ServerBuffer.

  What to expect
  --------------

  - The C++ QtWayland::ServerBuffer is created at the first use, not by
    'QtWayland::ServerBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtWayland::ServerBuffer.
  - A class of a program built on QtWayland::ServerBuffer writes a function
    of '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QtWayland::ServerBuffer, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Format(CuteNum):
    """
    The enum 'QtWayland::ServerBuffer::Format' of Qt, with the 3 names Qt
    gives in it.
    """

    RGBA32 = Kee[int](0)
    A8 = Kee[int](1)
    Custom = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtWayland::ServerBuffer'

  #  A C++ QtWayland::ServerBuffer Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtWayland_ServerBuffer'

  #  The functions Qt calls itself that QtWayland::ServerBuffer is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'resourceForClient': (
          ('_ZN9QtWayland12ServerBuffer17resourceForClientEP9wl_client',
           ('address', 'memory', ''),
           (
               ('address', 'memory', ''),
           )),
      ),
      'bufferInUse': (
          ('_ZN9QtWayland12ServerBuffer11bufferInUseEv',
           ('bool', 'number', ''),
           ()),
      ),
      'toOpenGlTexture': (
          ('_ZN9QtWayland12ServerBuffer15toOpenGlTextureEv',
           ('address', 'address', 'QtOpenGL:QOpenGLTexture'),
           ()),
      ),
      'releaseOpenGlTexture': (
          ('_ZN9QtWayland12ServerBuffer20releaseOpenGlTextureEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'isYInverted': (
          ('_ZNK9QtWayland12ServerBuffer11isYInvertedEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtWayland::ServerBuffer, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_size = Field()
  m_format = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QtWayland::ServerBuffer::m_size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QtWayland::ServerBuffer. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize QtWayland::ServerBuffer::m_size
    address = self.uglySide.call(
        'ritual_get_9QtWayland12ServerBuffer6m_size',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_format.GET
  def _getM_format(self) -> Format:
    """
    Reads Qt's data member 'QtWayland::ServerBuffer::Format
    QtWayland::ServerBuffer::m_format'.
    """
    #  reads the data member Format QtWayland::ServerBuffer::m_format
    return ServerBuffer.Format(self.uglySide.call(
        'ritual_get_9QtWayland12ServerBuffer8m_format',
    ))

  def isYInverted(self) -> bool:
    """
    Calls Qt's 'bool QtWayland::ServerBuffer::isYInverted() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-serverbuffer.html#isYInverted
    """
    #  bool QtWayland::ServerBuffer::isYInverted() const
    ritual = 'ritual_ZNK9QtWayland12ServerBuffer11isYInvertedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QtWayland12ServerBuffer11isYInvertedEv'
    return self.uglySide.call(ritual)

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QtWayland::ServerBuffer::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtwayland-serverbuffer.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QtWayland::ServerBuffer::size() const
    address = self.uglySide.call('ritual_ZNK9QtWayland12ServerBuffer4sizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def format(self) -> Format:
    """
    Calls Qt's 'Format QtWayland::ServerBuffer::format() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtwayland-serverbuffer.html#format

    Returns
    -------

    Format
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Format(number)' gives.
    """
    #  Format QtWayland::ServerBuffer::format() const
    return ServerBuffer.Format(self.uglySide.call(
        'ritual_ZNK9QtWayland12ServerBuffer6formatEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QtWayland::ServerBuffer::m_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize QtWayland::ServerBuffer::m_size
    self.uglySide.call(
        'ritual_set_9QtWayland12ServerBuffer6m_size', self._valueOf(value),
    )

  @m_format.SET
  def _setM_format(self, value: Format) -> None:
    """
    Writes Qt's data member 'QtWayland::ServerBuffer::Format
    QtWayland::ServerBuffer::m_format'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, ServerBuffer.Format):
      raise TypeException('m_format', value, ServerBuffer.Format)
    #  writes the data member Format QtWayland::ServerBuffer::m_format
    self.uglySide.call(
        'ritual_set_9QtWayland12ServerBuffer8m_format', value.value,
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

  @overload(QSize, Format)
  def __init__(self, size: QSize, format: Format) -> None:
    """
    Notes what was given, for Qt's
    'QtWayland::ServerBuffer::ServerBuffer(const QSize &size,
    ServerBuffer::Format format)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-serverbuffer.html#ServerBuffer

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    format : Format
      Passed on as its number.
    """
    #  QtWayland::ServerBuffer::ServerBuffer(const QSize &size,
    #      ServerBuffer::Format format)
    self._noteCreation(ServerBuffer, lambda: Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN9QtWayland12ServerBufferC1ERK5QSizeNS0_6FormatE',
        self._valueOf(size), format.value,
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

  @overload(int)
  @overload(NoneType)
  @abstract
  def resourceForClient(self, client: Optional[int]) -> Optional[int]:
    """
    Qt's 'struct ::wl_resource
    *QtWayland::ServerBuffer::resourceForClient(struct ::wl_client *a0)', an
    abstract method: a class built on ServerBuffer writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-serverbuffer.html#resourceForClient

    Parameters
    ----------

    client : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.
    """

  def bufferInUse(self) -> bool:
    """
    Calls Qt's 'bool QtWayland::ServerBuffer::bufferInUse()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-serverbuffer.html#bufferInUse
    """
    #  bool QtWayland::ServerBuffer::bufferInUse()
    ritual = 'ritual_ZN9QtWayland12ServerBuffer11bufferInUseEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QtWayland12ServerBuffer11bufferInUseEv'
    return self.uglySide.call(ritual)

  @abstract
  def toOpenGlTexture(self) -> Optional[QOpenGLTexture]:
    """
    Qt's 'QOpenGLTexture *QtWayland::ServerBuffer::toOpenGlTexture()', an
    abstract method: a class built on ServerBuffer writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-serverbuffer.html#toOpenGlTexture

    Returns
    -------

    Optional[QOpenGLTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  def releaseOpenGlTexture(self) -> None:
    """
    Calls Qt's 'void QtWayland::ServerBuffer::releaseOpenGlTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-serverbuffer.html#releaseOpenGlTexture
    """
    #  void QtWayland::ServerBuffer::releaseOpenGlTexture()
    ritual = 'ritual_ZN9QtWayland12ServerBuffer20releaseOpenGlTextureEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QtWayland12ServerBuffer20releaseOpenGlTextureEv')
    self.uglySide.call(ritual)
