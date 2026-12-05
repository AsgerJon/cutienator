"""
QRhiPipelineCacheDataReader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QRhiPipelineCacheDataReader to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiPipelineCacheDataReader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiPipelineCacheDataReader: a plain Python object
  standing in front of one C++ QRhiPipelineCacheDataReader.

  C++ hands a QRhiPipelineCacheDataReader around as a copy, so every C++
  QRhiPipelineCacheDataReader behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QRhiPipelineCacheDataReader that has a ritual and
  that Python can call so far, 2 names in all: 'readUInt32', 'readByteArray'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QRhiPipelineCacheDataReader that Python can read are attributes, 2 in
  all: 'm_p', 'm_end'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiPipelineCacheDataReader::~QRhiPipelineCacheDataReader()': the
    destructor: Python removes its C++ QRhiPipelineCacheDataReader by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QRhiPipelineCacheDataReader is created at the first use, not by
    'QRhiPipelineCacheDataReader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiPipelineCacheDataReader back gives a copy the
    ritual made for Python, in a new cute QRhiPipelineCacheDataReader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiPipelineCacheDataReader'

  #  Qt's '~QRhiPipelineCacheDataReader()'. Naming it makes this a value
  #  class: Python owns every C++ QRhiPipelineCacheDataReader behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QRhiPipelineCacheDataReaderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiPipelineCacheDataReader, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_p = Field()
  m_end = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_p.GET
  def _getM_p(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QRhiPipelineCacheDataReader::m_p'.
    """
    #  reads the data member const char * QRhiPipelineCacheDataReader::m_p
    chars = self.uglySide.call(
        'ritual_get_27QRhiPipelineCacheDataReader3m_p',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @m_end.GET
  def _getM_end(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QRhiPipelineCacheDataReader::m_end'.
    """
    #  reads the data member const char * QRhiPipelineCacheDataReader::m_end
    chars = self.uglySide.call(
        'ritual_get_27QRhiPipelineCacheDataReader5m_end',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_p.SET
  def _setM_p(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QRhiPipelineCacheDataReader::m_p'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_p', value, str)
    #  writes the data member const char * QRhiPipelineCacheDataReader::m_p
    self.uglySide.call(
        'ritual_set_27QRhiPipelineCacheDataReader3m_p', self._bytesOf(value),
    )

  @m_end.SET
  def _setM_end(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QRhiPipelineCacheDataReader::m_end'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_end', value, str)
    #  writes the data member const char * QRhiPipelineCacheDataReader::m_end
    self.uglySide.call(
        'ritual_set_27QRhiPipelineCacheDataReader5m_end',
        self._bytesOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiPipelineCacheDataReader:
    """
    Gives a new QRhiPipelineCacheDataReader made by Qt's copy constructor: a
    C++ QRhiPipelineCacheDataReader of its own, which Python owns, holding
    what this one holds.
    """
    return QRhiPipelineCacheDataReader(self)

  def __deepcopy__(self, memo: dict) -> QRhiPipelineCacheDataReader:
    """As '__copy__': C++ copies a QRhiPipelineCacheDataReader whole."""
    return QRhiPipelineCacheDataReader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bytes)
  def __init__(self, data: bytes) -> None:
    """
    Notes what was given, for Qt's
    'QRhiPipelineCacheDataReader::QRhiPipelineCacheDataReader(const char
    *data, quint32 size)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhipipelinecachedatareader.html

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  QRhiPipelineCacheDataReader::QRhiPipelineCacheDataReader(const char
    #      *data, quint32 size)
    self._noteCreation(QRhiPipelineCacheDataReader, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN27QRhiPipelineCacheDataReaderC1EPKcj',
        data, len(data),
    ))

  @overload(THIS)
  def __init__(self, other: QRhiPipelineCacheDataReader) -> None:
    """
    Notes what was given, for Qt's
    'QRhiPipelineCacheDataReader::QRhiPipelineCacheDataReader(const
    QRhiPipelineCacheDataReader &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhipipelinecachedatareader.html

    Parameters
    ----------

    other : QRhiPipelineCacheDataReader
      Passed on as a value: Qt reads the C++ QRhiPipelineCacheDataReader,
      which stays Python's own.
    """
    #  QRhiPipelineCacheDataReader::QRhiPipelineCacheDataReader(const
    #      QRhiPipelineCacheDataReader &other)
    self._noteCreation(QRhiPipelineCacheDataReader, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN27QRhiPipelineCacheDataReaderC1ERKS_',
        self._valueOf(other),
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

  def readUInt32(self) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QRhiPipelineCacheDataReader::readUInt32(quint32 *dst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhipipelinecachedatareader.html#readUInt32

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'dst'.
    """
    #  bool QRhiPipelineCacheDataReader::readUInt32(quint32 *dst)
    dst = ctypes.c_uint()
    given = self.uglySide.call(
        'ritual_ZN27QRhiPipelineCacheDataReader10readUInt32EPj',
        ctypes.addressof(dst),
    )
    return given, dst.value

  @overload(QByteArray)
  @overload(NoneType)
  def readByteArray(self, dst: Optional[QByteArray]) -> bool:
    """
    Calls Qt's 'bool QRhiPipelineCacheDataReader::readByteArray(QByteArray
    *dst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhipipelinecachedatareader.html#readByteArray

    Parameters
    ----------

    dst : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QRhiPipelineCacheDataReader::readByteArray(QByteArray *dst)
    return self.uglySide.call(
        'ritual_ZN27QRhiPipelineCacheDataReader13readByteArrayEP10QByteArra'
        'y',
        self._addressOf(dst),
    )
