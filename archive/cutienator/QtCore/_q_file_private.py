"""
QFilePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qfile_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QFilePrivate to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QFileDevice, QFileDevicePrivate, QIODeviceBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QAbstractFileEngine, QDebug, QFile
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFilePrivate(QFileDevicePrivate):
  """
  The cute side of Qt's QFilePrivate: a plain Python object standing in front
  of one C++ QFilePrivate.

  It is built on the cute 'QFileDevicePrivate', as Qt's QFilePrivate is built
  on Qt's QFileDevicePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QFilePrivate that has a ritual and that Python can
  call so far, 4 names in all: 'q_func', 'openExternalFile', 'engine',
  'writeToDebugStream'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QFilePrivate that Python can read are attributes,
  1 in all: 'fileName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QFile *QFilePrivate::q_func() const': takes in Python what
    'QFile *QFilePrivate::q_func()' takes.
  - Qt's 'QFilePrivate::~QFilePrivate()': the destructor: Python never
    removes a C++ QFilePrivate.

  What has no ritual
  ------------------

  1 of the 9 functions Qt declares: 1 leans on 'QFileSystemEngine.

  What to expect
  --------------

  - The C++ QFilePrivate is created at the first use, not by
    'QFilePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFilePrivate.
  - Each name of Qt's QFilePrivate that has no cute function yet, 'copy',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFilePrivate'

  #  A C++ QFilePrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFilePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFilePrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  fileName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.GET
  def _getFileName(self) -> str:
    """
    Reads Qt's data member 'QString QFilePrivate::fileName'.
    """
    #  reads the data member QString QFilePrivate::fileName
    return self.uglySide.call('ritual_get_12QFilePrivate8fileName')

  def engine(self) -> Optional[QAbstractFileEngine]:
    """
    Calls Qt's 'QAbstractFileEngine *QFilePrivate::engine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileprivate.html#engine

    Returns
    -------

    Optional[QAbstractFileEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractFileEngine *QFilePrivate::engine() const
    ritual = 'ritual_ZNK12QFilePrivate6engineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QFilePrivate6engineEv'
    address = self.uglySide.call(ritual)
    from . import QAbstractFileEngine
    return QAbstractFileEngine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.SET
  def _setFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFilePrivate::fileName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fileName', value, str)
    #  writes the data member QString QFilePrivate::fileName
    self.uglySide.call('ritual_set_12QFilePrivate8fileName', value)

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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QFilePrivate::QFilePrivate()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfileprivate.html#QFilePrivate
    """
    #  QFilePrivate::QFilePrivate()
    self._noteCreation(QFilePrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QFilePrivateC1Ev',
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

  def q_func(self) -> Optional[QFile]:
    """
    Calls Qt's 'QFile *QFilePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qfileprivate.html#q_func

    Returns
    -------

    Optional[QFile]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFile *QFilePrivate::q_func()
    address = self.uglySide.call('ritual_ZN12QFilePrivate6q_funcEv')
    from . import QFile
    return QFile._cuteAt(address)

  @overload(QIODeviceBase.OpenMode, int, QFileDevice.FileHandleFlags)
  def openExternalFile(
      self,
      flags: QIODeviceBase.OpenMode,
      fd: int,
      handleFlags: QFileDevice.FileHandleFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QFilePrivate::openExternalFile(QIODevice::OpenMode
    flags, int fd, QFile::FileHandleFlags handleFlags)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileprivate.html#openExternalFile

    Parameters
    ----------

    flags : QIODeviceBase.OpenMode
      Passed on as its number.

    fd : int
      Passed on as it is.

    handleFlags : QFileDevice.FileHandleFlags
      Passed on as its number.
    """
    #  bool QFilePrivate::openExternalFile(QIODevice::OpenMode flags, int fd,
    #      QFile::FileHandleFlags handleFlags)
    return self.uglySide.call(
        'ritual_ZN12QFilePrivate16openExternalFileE6QFlagsIN13QIODeviceBase'
        '12OpenModeFlagEEiS0_IN11QFileDevice14FileHandleFlagEE',
        flags.value, fd, handleFlags.value,
    )

  @overload(QIODeviceBase.OpenMode, NoneType, QFileDevice.FileHandleFlags)
  def openExternalFile(
      self,
      flags: QIODeviceBase.OpenMode,
      fh: Optional[int],
      handleFlags: QFileDevice.FileHandleFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QFilePrivate::openExternalFile(QIODevice::OpenMode
    flags, FILE *fh, QFile::FileHandleFlags handleFlags)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileprivate.html#openExternalFile

    Parameters
    ----------

    flags : QIODeviceBase.OpenMode
      Passed on as its number.

    fh : Optional[int]
      The address of a 'FILE', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    handleFlags : QFileDevice.FileHandleFlags
      Passed on as its number.
    """
    #  bool QFilePrivate::openExternalFile(QIODevice::OpenMode flags, FILE
    #      *fh, QFile::FileHandleFlags handleFlags)
    return self.uglySide.call(
        'ritual_ZN12QFilePrivate16openExternalFileE6QFlagsIN13QIODeviceBase'
        '12OpenModeFlagEEP8_IO_FILES0_IN11QFileDevice14FileHandleFlagEE',
        flags.value, fh, handleFlags.value,
    )

  @overload(QDebug)
  def writeToDebugStream(self, dbg: QDebug) -> None:
    """
    Calls Qt's 'void QFilePrivate::writeToDebugStream(QDebug &a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileprivate.html#writeToDebugStream

    Parameters
    ----------

    dbg : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QFilePrivate::writeToDebugStream(QDebug &a0) const
    ritual = 'ritual_ZNK12QFilePrivate18writeToDebugStreamER6QDebug'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QFilePrivate18writeToDebugStreamER6QDebug'
    self.uglySide.call(ritual, self._addressOf(dbg))

  @staticmethod
  def copy(*__, **_) -> Never:
    """
    Qt's 'bool QFilePrivate::copy(const QString &newName,
    QFileDevice::Permissions permissions)': leans on
    'QFileSystemEngine::fillMetaData(QFileSystemEntry const&,
    QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QFilePrivate.copy' has no cute function yet. Qt's 'bool "
        "QFilePrivate::copy(const QString &newName, "
        "QFileDevice::Permissions permissions)': leans on "
        "'QFileSystemEngine::fillMetaData(QFileSystemEntry const&, "
        "QFileSystemMetaData&, QFlags<QFileSystemMetaData::MetaDataFlag>)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")
