"""
QSaveFilePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qsavefile_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSaveFilePrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QFileDevice, QFileDevicePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSaveFile


class QSaveFilePrivate(QFileDevicePrivate):
  """
  The cute side of Qt's QSaveFilePrivate: a plain Python object standing in
  front of one C++ QSaveFilePrivate.

  It is built on the cute 'QFileDevicePrivate', as Qt's QSaveFilePrivate is
  built on Qt's QFileDevicePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSaveFilePrivate that has a ritual and that Python
  can call so far, 3 names in all: 'q_func', 'permissions', 'setPermissions'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QSaveFilePrivate that Python can read are attributes, 6 in all:
  'fileName', 'finalFileName', 'finalPermissions', 'writeError',
  'useTemporaryFile', 'directWriteFallback'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSaveFile *QSaveFilePrivate::q_func() const': takes in Python
    what 'QSaveFile *QSaveFilePrivate::q_func()' takes.
  - Qt's 'QSaveFilePrivate::~QSaveFilePrivate()': the destructor: Python
    never removes a C++ QSaveFilePrivate.
  - Qt's 'writes the data member std::optional<QFileDevice::Permissions>
    QSaveFilePrivate::finalPermissions': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 leans on 'QTemporaryFileEngine.

  What to expect
  --------------

  - The C++ QSaveFilePrivate is created at the first use, not by
    'QSaveFilePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSaveFilePrivate.
  - Each name of Qt's QSaveFilePrivate that has no cute function yet, 'open',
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
  __qt_class__ = 'QSaveFilePrivate'

  #  A C++ QSaveFilePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSaveFilePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSaveFilePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fileName = Field()
  finalFileName = Field()
  finalPermissions = Field()
  writeError = Field()
  useTemporaryFile = Field()
  directWriteFallback = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.GET
  def _getFileName(self) -> str:
    """
    Reads Qt's data member 'QString QSaveFilePrivate::fileName'.
    """
    #  reads the data member QString QSaveFilePrivate::fileName
    return self.uglySide.call('ritual_get_16QSaveFilePrivate8fileName')

  @finalFileName.GET
  def _getFinalFileName(self) -> str:
    """
    Reads Qt's data member 'QString QSaveFilePrivate::finalFileName'.
    """
    #  reads the data member QString QSaveFilePrivate::finalFileName
    return self.uglySide.call('ritual_get_16QSaveFilePrivate13finalFileName')

  @finalPermissions.GET
  def _getFinalPermissions(self) -> Optional[QFileDevice.Permissions]:
    """
    Reads Qt's data member 'std::optional<QFileDevice::Permissions>
    QSaveFilePrivate::finalPermissions'.
    """
    #  reads the data member std::optional<QFileDevice::Permissions>
    #      QSaveFilePrivate::finalPermissions
    address = self.uglySide.call(
        'ritual_get_16QSaveFilePrivate16finalPermissions',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QFileDevice.Permissions(found)

  @writeError.GET
  def _getWriteError(self) -> QFileDevice.FileError:
    """
    Reads Qt's data member 'QFileDevice::FileError
    QSaveFilePrivate::writeError'.
    """
    #  reads the data member QFileDevice::FileError
    #      QSaveFilePrivate::writeError
    return QFileDevice.FileError(self.uglySide.call(
        'ritual_get_16QSaveFilePrivate10writeError',
    ))

  @useTemporaryFile.GET
  def _getUseTemporaryFile(self) -> bool:
    """
    Reads Qt's data member 'bool QSaveFilePrivate::useTemporaryFile'.
    """
    #  reads the data member bool QSaveFilePrivate::useTemporaryFile
    return self.uglySide.call(
        'ritual_get_16QSaveFilePrivate16useTemporaryFile',
    )

  @directWriteFallback.GET
  def _getDirectWriteFallback(self) -> bool:
    """
    Reads Qt's data member 'bool QSaveFilePrivate::directWriteFallback'.
    """
    #  reads the data member bool QSaveFilePrivate::directWriteFallback
    return self.uglySide.call(
        'ritual_get_16QSaveFilePrivate19directWriteFallback',
    )

  def permissions(self) -> QFileDevice.Permissions:
    """
    Calls Qt's 'QFileDevice::Permissions QSaveFilePrivate::permissions()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qsavefileprivate.html#permissions

    Returns
    -------

    QFileDevice.Permissions
      The value standing for the combination Qt gave back.
    """
    #  QFileDevice::Permissions QSaveFilePrivate::permissions() const
    ritual = 'ritual_ZNK16QSaveFilePrivate11permissionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QSaveFilePrivate11permissionsEv'
    return QFileDevice.Permissions(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.SET
  def _setFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSaveFilePrivate::fileName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fileName', value, str)
    #  writes the data member QString QSaveFilePrivate::fileName
    self.uglySide.call('ritual_set_16QSaveFilePrivate8fileName', value)

  @finalFileName.SET
  def _setFinalFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSaveFilePrivate::finalFileName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('finalFileName', value, str)
    #  writes the data member QString QSaveFilePrivate::finalFileName
    self.uglySide.call('ritual_set_16QSaveFilePrivate13finalFileName', value)

  @writeError.SET
  def _setWriteError(self, value: QFileDevice.FileError) -> None:
    """
    Writes Qt's data member 'QFileDevice::FileError
    QSaveFilePrivate::writeError'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QFileDevice.FileError):
      raise TypeException('writeError', value, QFileDevice.FileError)
    #  writes the data member QFileDevice::FileError
    #      QSaveFilePrivate::writeError
    self.uglySide.call(
        'ritual_set_16QSaveFilePrivate10writeError', value.value,
    )

  @useTemporaryFile.SET
  def _setUseTemporaryFile(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSaveFilePrivate::useTemporaryFile'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useTemporaryFile', value, bool)
    #  writes the data member bool QSaveFilePrivate::useTemporaryFile
    self.uglySide.call(
        'ritual_set_16QSaveFilePrivate16useTemporaryFile', value,
    )

  @directWriteFallback.SET
  def _setDirectWriteFallback(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSaveFilePrivate::directWriteFallback'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('directWriteFallback', value, bool)
    #  writes the data member bool QSaveFilePrivate::directWriteFallback
    self.uglySide.call(
        'ritual_set_16QSaveFilePrivate19directWriteFallback', value,
    )

  @overload(QFileDevice.Permissions)
  def setPermissions(self, perms: QFileDevice.Permissions) -> bool:
    """
    Calls Qt's 'bool
    QSaveFilePrivate::setPermissions(QFileDevice::Permissions perms)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsavefileprivate.html#setPermissions

    Parameters
    ----------

    perms : QFileDevice.Permissions
      Passed on as its number.
    """
    #  bool QSaveFilePrivate::setPermissions(QFileDevice::Permissions perms)
    ritual = (
        'ritual_ZN16QSaveFilePrivate14setPermissionsE6QFlagsIN11QFileDevice'
        '10PermissionEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSaveFilePrivate14setPermissionsE6QFlagsIN11QFile'
          'Device10PermissionEE')
    return self.uglySide.call(ritual, perms.value)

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
    Notes what was given, for Qt's 'QSaveFilePrivate::QSaveFilePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsavefileprivate.html#QSaveFilePrivate
    """
    #  QSaveFilePrivate::QSaveFilePrivate()
    self._noteCreation(QSaveFilePrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QSaveFilePrivateC1Ev',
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

  def q_func(self) -> Optional[QSaveFile]:
    """
    Calls Qt's 'QSaveFile *QSaveFilePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsavefileprivate.html#q_func

    Returns
    -------

    Optional[QSaveFile]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSaveFile *QSaveFilePrivate::q_func()
    address = self.uglySide.call('ritual_ZN16QSaveFilePrivate6q_funcEv')
    from . import QSaveFile
    return QSaveFile._cuteAt(address)

  @staticmethod
  def open(*__, **_) -> Never:
    """
    Qt's 'bool QSaveFilePrivate::open(QIODevice::OpenMode mode)': leans on
    'QTemporaryFileEngine::open(QFlags<QIODeviceBase::OpenModeFlag>,
    std::optional<QFlags<QFileDevice::Permission> >)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSaveFilePrivate.open' has no cute function yet. Qt's 'bool "
        "QSaveFilePrivate::open(QIODevice::OpenMode mode)': leans on "
        "'QTemporaryFileEngine::open(QFlags<QIODeviceBase::OpenModeFlag>, "
        "std::optional<QFlags<QFileDevice::Permission> >)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
