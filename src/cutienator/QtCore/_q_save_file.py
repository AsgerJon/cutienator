"""
QSaveFile binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsavefile.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', 'setFileName', 'filesystemFileName', written by hand on
#  2026-12-17, and 'writeData', written by hand on 2026-12-22, and 'close',
#  written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin
from ..occult import Rituals
from . import QFileDevice, QIODeviceBase, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from pathlib import Path
  from typing import Optional, Union

  from . import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSaveFile(QFileDevice):
  """
  The cute side of Qt's QSaveFile: a plain Python object standing in front of
  one C++ QSaveFile.

  It is built on the cute 'QFileDevice', as Qt's QSaveFile is built on Qt's
  QFileDevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSaveFile that has a ritual and that Python can call
  so far, 11 names in all: 'metaObject', 'tr', 'fileName', 'setFileName',
  'open', 'commit', 'cancelWriting', 'setDirectWriteFallback',
  'directWriteFallback', 'filesystemFileName', 'writeData'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSaveFile::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QSaveFile::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QSaveFile::~QSaveFile()': the destructor: Python never removes a
    C++ QSaveFile.

  What has no ritual
  ------------------

  9 of the 25 functions Qt declares: 5 not a gap; 2 a template; 2 forbidden.

  What to expect
  --------------

  - The C++ QSaveFile is created by 'QSaveFile(...)' at once, as Qt watches
    it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSaveFile.
  - Qt tells when it has removed the C++ QSaveFile. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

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
    Calls Qt's 'QString QSaveFile::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsavefile.html#tr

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
    #  QString QSaveFile::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QSaveFile2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSaveFile'

  #  A C++ QSaveFile Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSaveFile'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSaveFile::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsavefile.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSaveFile::metaObject() const
    address = self.uglySide.call('ritual_ZNK9QSaveFile10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QSaveFile::fileName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsavefile.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSaveFile::fileName() const
    ritual = 'ritual_ZNK9QSaveFile8fileNameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QSaveFile8fileNameEv'
    return self.uglySide.call(ritual)

  def directWriteFallback(self) -> bool:
    """
    Calls Qt's 'bool QSaveFile::directWriteFallback() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsavefile.html#directWriteFallback
    """
    #  bool QSaveFile::directWriteFallback() const
    return self.uglySide.call('ritual_ZNK9QSaveFile19directWriteFallbackEv')

  def filesystemFileName(self) -> Optional[Path]:
    """
    Calls Qt's 'std::filesystem::path QSaveFile::filesystemFileName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsavefile.html#filesystemFileName

    Returns
    -------

    Optional[Path]
      The path Qt gave back. None where it is empty: 'Path()' is the folder
      a program runs in.
    """
    #  std::filesystem::path QSaveFile::filesystemFileName() const
    return self._pathOf(self.uglySide.call(
        'ritual_ZNK9QSaveFile18filesystemFileNameB5cxx11Ev',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @overload(os.PathLike)
  def setFileName(self, name: Union[str, os.PathLike]) -> None:
    """
    Calls Qt's 'void QSaveFile::setFileName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qsavefile.html#setFileName

    Parameters
    ----------

    name : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.
    """
    #  void QSaveFile::setFileName(const QString &name)
    name = os.fsdecode(name)
    self.uglySide.call('ritual_ZN9QSaveFile11setFileNameERK7QString', name)

  @overload(bool)
  def setDirectWriteFallback(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QSaveFile::setDirectWriteFallback(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsavefile.html#setDirectWriteFallback

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QSaveFile::setDirectWriteFallback(bool enabled)
    self.uglySide.call(
        'ritual_ZN9QSaveFile22setDirectWriteFallbackEb', enabled,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QSaveFile::QSaveFile(QObject *parent)' at once: Qt watches
    the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qsavefile.html#QSaveFile

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QSaveFile::QSaveFile(QObject *parent)
    self._noteCreation(QSaveFile, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QSaveFileC1EP7QObject', self._addressOf(parent),
    ))

  @overload(str)
  @overload(str, QObject)
  @overload(str, NoneType)
  @overload(os.PathLike)
  @overload(os.PathLike, QObject)
  @overload(os.PathLike, NoneType)
  def __init__(
      self,
      name: Union[str, os.PathLike],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QSaveFile::QSaveFile(const QString &name, QObject *parent)'
    at once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qsavefile.html#QSaveFile

    Parameters
    ----------

    name : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well, as Qt takes a 'std::filesystem::path'.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QSaveFile::QSaveFile(const QString &name, QObject *parent)
    name = os.fsdecode(name)
    self._noteCreation(QSaveFile, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QSaveFileC1ERK7QStringP7QObject',
        name, self._addressOf(parent),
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

  @overload(QIODeviceBase.OpenMode)
  def open(self, flags: QIODeviceBase.OpenMode) -> bool:
    """
    Calls Qt's 'bool QSaveFile::open(OpenMode flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qsavefile.html#open

    Parameters
    ----------

    flags : QIODeviceBase.OpenMode
      Passed on as its number.
    """
    #  bool QSaveFile::open(OpenMode flags)
    ritual = (
        'ritual_ZN9QSaveFile4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QSaveFile4openE6QFlagsIN13QIODeviceBase12OpenModeF'
          'lagEE')
    return self.uglySide.call(ritual, flags.value)

  def close(self) -> None:
    """
    Raises 'RuntimeError'. Qt has 'void QSaveFile::close()' and keeps it
    private, for 'commit()' cannot save a file that is closed: 'commit()'
    closes the file and puts it in its place, 'cancelWriting()' gives it up.
    """
    info = """A QSaveFile is closed by 'commit()', which saves it: once
      closed it could not be saved"""
    raise RuntimeError(' '.join(info.split()))

  def commit(self) -> bool:
    """
    Calls Qt's 'bool QSaveFile::commit()'.

    Qt's own words: https://doc.qt.io/qt-6/qsavefile.html#commit
    """
    #  bool QSaveFile::commit()
    return self.uglySide.call('ritual_ZN9QSaveFile6commitEv')

  def cancelWriting(self) -> None:
    """
    Calls Qt's 'void QSaveFile::cancelWriting()'.

    Qt's own words: https://doc.qt.io/qt-6/qsavefile.html#cancelWriting
    """
    #  void QSaveFile::cancelWriting()
    self.uglySide.call('ritual_ZN9QSaveFile13cancelWritingEv')

  @overload(bytes)
  def writeData(self, data: bytes) -> int:
    """
    Calls Qt's 'qint64 QSaveFile::writeData(const char *data, qint64 len)'.

    Qt's own words: https://doc.qt.io/qt-6/qsavefile.html#writeData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Raises
    ------

    ValueError
      The device is not open for writing; see 'QIODevice._checkOpen'.
    """
    #  qint64 QSaveFile::writeData(const char *data, qint64 len)
    self._checkOpen('QSaveFile::writeData', 'writable')
    ritual = 'ritual_ZN9QSaveFile9writeDataEPKcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QSaveFile9writeDataEPKcx'
    return self.uglySide.call(ritual, data, len(data))
