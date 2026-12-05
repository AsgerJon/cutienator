"""
QFileSystemEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qfilesystementry_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QFileSystemEntry to be private: it declares the class in a header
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
  from typing import Never

  from . import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QFileSystemEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFileSystemEntry: a plain Python object standing in
  front of one C++ QFileSystemEntry.

  C++ hands a QFileSystemEntry around as a copy, so every C++
  QFileSystemEntry behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFileSystemEntry that has a ritual and that Python
  can call so far, 16 names in all: 'filePath', 'fileName', 'path',
  'nativeFilePath', 'baseName', 'completeBaseName', 'suffix',
  'completeSuffix', 'isRoot', 'isEmpty', 'clear', 'isRootPath',
  'resolveFilePath', 'resolveNativeFilePath', 'findLastSeparator',
  'findFileNameSeparators'. It can be made from Python, in 6 ways; see
  '__init__'. The data members of Qt's QFileSystemEntry that Python can read
  are attributes, 5 in all: 'm_filePath', 'm_nativeFilePath',
  'm_lastSeparator', 'm_firstDotInFileName', 'm_lastDotInFileName'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFileSystemEntry::~QFileSystemEntry()': the destructor: Python
    removes its C++ QFileSystemEntry by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 26 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied; 1 leans on
  'qt_isPathNormalized(QString const&, QFlags<QDirPrivate.

  What to expect
  --------------

  - The C++ QFileSystemEntry is created at the first use, not by
    'QFileSystemEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFileSystemEntry back gives a copy the ritual made
    for Python, in a new cute QFileSystemEntry.
  - Each name of Qt's QFileSystemEntry that has no cute function yet,
    'isAbsolute', 'isClean', 'isRelative', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QFileSystemEntry, each a class in here as
  #  in C++.

  class FromInternalPath(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFileSystemEntry::FromInternalPath: a plain Python
    object standing in front of one C++ QFileSystemEntry::FromInternalPath.

    C++ hands a QFileSystemEntry::FromInternalPath around as a copy, so every
    C++ QFileSystemEntry::FromInternalPath behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QFileSystemEntry::FromInternalPath yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFileSystemEntry::FromInternalPath::~FromInternalPath()': the
      destructor: Python removes its C++ QFileSystemEntry::FromInternalPath
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QFileSystemEntry::FromInternalPath is created at the first use,
      not by 'QFileSystemEntry::FromInternalPath(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFileSystemEntry::FromInternalPath back gives a
      copy the ritual made for Python, in a new cute
      QFileSystemEntry::FromInternalPath.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFileSystemEntry::FromInternalPath'

    #  Qt's '~QFileSystemEntry::FromInternalPath()'. Naming it makes this a
    #  value class: Python owns every C++ QFileSystemEntry::FromInternalPath
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QFileSystemEntry16FromInternalPathD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FromInternalPath:
      """
      Gives a new QFileSystemEntry::FromInternalPath made by Qt's copy
      constructor: a C++ QFileSystemEntry::FromInternalPath of its own, which
      Python owns, holding what this one holds.
      """
      return QFileSystemEntry.FromInternalPath(self)

    def __deepcopy__(self, memo: dict) -> FromInternalPath:
      """As '__copy__': C++ copies a QFileSystemEntry::FromInternalPath whole."""
      return QFileSystemEntry.FromInternalPath(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QFileSystemEntry::FromInternalPath::FromInternalPath()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfilesystementry-frominternalpath.html
      """
      #  QFileSystemEntry::FromInternalPath::FromInternalPath()
      self._noteCreation(
          QFileSystemEntry.FromInternalPath, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN16QFileSystemEntry16FromInternalPathC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QFileSystemEntry.FromInternalPath) -> None:
      """
      Notes what was given, for Qt's
      'QFileSystemEntry::FromInternalPath::FromInternalPath(const
      QFileSystemEntry::FromInternalPath &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfilesystementry-frominternalpath.html

      Parameters
      ----------

      other : QFileSystemEntry.FromInternalPath
        Passed on as a value: Qt reads the C++
        QFileSystemEntry::FromInternalPath, which stays Python's own.
      """
      #  QFileSystemEntry::FromInternalPath::FromInternalPath(const
      #      QFileSystemEntry::FromInternalPath &other)
      self._noteCreation(
          QFileSystemEntry.FromInternalPath, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN16QFileSystemEntry16FromInternalPathC1ERKS0_',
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

  class FromNativePath(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFileSystemEntry::FromNativePath: a plain Python
    object standing in front of one C++ QFileSystemEntry::FromNativePath.

    C++ hands a QFileSystemEntry::FromNativePath around as a copy, so every
    C++ QFileSystemEntry::FromNativePath behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QFileSystemEntry::FromNativePath yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFileSystemEntry::FromNativePath::~FromNativePath()': the
      destructor: Python removes its C++ QFileSystemEntry::FromNativePath by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QFileSystemEntry::FromNativePath is created at the first use,
      not by 'QFileSystemEntry::FromNativePath(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFileSystemEntry::FromNativePath back gives a copy
      the ritual made for Python, in a new cute
      QFileSystemEntry::FromNativePath.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFileSystemEntry::FromNativePath'

    #  Qt's '~QFileSystemEntry::FromNativePath()'. Naming it makes this a
    #  value class: Python owns every C++ QFileSystemEntry::FromNativePath
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QFileSystemEntry14FromNativePathD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FromNativePath:
      """
      Gives a new QFileSystemEntry::FromNativePath made by Qt's copy
      constructor: a C++ QFileSystemEntry::FromNativePath of its own, which
      Python owns, holding what this one holds.
      """
      return QFileSystemEntry.FromNativePath(self)

    def __deepcopy__(self, memo: dict) -> FromNativePath:
      """As '__copy__': C++ copies a QFileSystemEntry::FromNativePath whole."""
      return QFileSystemEntry.FromNativePath(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QFileSystemEntry::FromNativePath::FromNativePath()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfilesystementry-fromnativepath.html
      """
      #  QFileSystemEntry::FromNativePath::FromNativePath()
      self._noteCreation(
          QFileSystemEntry.FromNativePath, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN16QFileSystemEntry14FromNativePathC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QFileSystemEntry.FromNativePath) -> None:
      """
      Notes what was given, for Qt's
      'QFileSystemEntry::FromNativePath::FromNativePath(const
      QFileSystemEntry::FromNativePath &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfilesystementry-fromnativepath.html

      Parameters
      ----------

      other : QFileSystemEntry.FromNativePath
        Passed on as a value: Qt reads the C++
        QFileSystemEntry::FromNativePath, which stays Python's own.
      """
      #  QFileSystemEntry::FromNativePath::FromNativePath(const
      #      QFileSystemEntry::FromNativePath &other)
      self._noteCreation(
          QFileSystemEntry.FromNativePath, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN16QFileSystemEntry14FromNativePathC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def isRootPath(path: str) -> bool:
    """
    Calls Qt's 'bool QFileSystemEntry::isRootPath(const QString &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qfilesystementry.html#isRootPath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QFileSystemEntry::isRootPath(const QString &path)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QFileSystemEntry10isRootPathERK7QString', path,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFileSystemEntry'

  #  Qt's '~QFileSystemEntry()'. Naming it makes this a value class: Python
  #  owns every C++ QFileSystemEntry behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QFileSystemEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFileSystemEntry, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_filePath = Field()
  m_nativeFilePath = Field()
  m_lastSeparator = Field()
  m_firstDotInFileName = Field()
  m_lastDotInFileName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filePath.GET
  def _getM_filePath(self) -> str:
    """
    Reads Qt's data member 'QString QFileSystemEntry::m_filePath'.
    """
    #  reads the data member QString QFileSystemEntry::m_filePath
    return self.uglySide.call('ritual_get_16QFileSystemEntry10m_filePath')

  @m_nativeFilePath.GET
  def _getM_nativeFilePath(self) -> QByteArray:
    """
    Reads Qt's data member 'QFileSystemEntry::NativePath
    QFileSystemEntry::m_nativeFilePath'.
    """
    #  reads the data member NativePath QFileSystemEntry::m_nativeFilePath
    address = self.uglySide.call(
        'ritual_get_16QFileSystemEntry16m_nativeFilePath',
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @m_lastSeparator.GET
  def _getM_lastSeparator(self) -> int:
    """
    Reads Qt's data member 'qint16 QFileSystemEntry::m_lastSeparator'.
    """
    #  reads the data member qint16 QFileSystemEntry::m_lastSeparator
    return self.uglySide.call(
        'ritual_get_16QFileSystemEntry15m_lastSeparator',
    )

  @m_firstDotInFileName.GET
  def _getM_firstDotInFileName(self) -> int:
    """
    Reads Qt's data member 'qint16 QFileSystemEntry::m_firstDotInFileName'.
    """
    #  reads the data member qint16 QFileSystemEntry::m_firstDotInFileName
    return self.uglySide.call(
        'ritual_get_16QFileSystemEntry20m_firstDotInFileName',
    )

  @m_lastDotInFileName.GET
  def _getM_lastDotInFileName(self) -> int:
    """
    Reads Qt's data member 'qint16 QFileSystemEntry::m_lastDotInFileName'.
    """
    #  reads the data member qint16 QFileSystemEntry::m_lastDotInFileName
    return self.uglySide.call(
        'ritual_get_16QFileSystemEntry19m_lastDotInFileName',
    )

  def filePath(self) -> str:
    """
    Calls Qt's 'QString QFileSystemEntry::filePath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfilesystementry.html#filePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileSystemEntry::filePath() const
    return self.uglySide.call('ritual_ZNK16QFileSystemEntry8filePathEv')

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QFileSystemEntry::fileName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfilesystementry.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileSystemEntry::fileName() const
    return self.uglySide.call('ritual_ZNK16QFileSystemEntry8fileNameEv')

  def path(self) -> str:
    """
    Calls Qt's 'QString QFileSystemEntry::path() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfilesystementry.html#path

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileSystemEntry::path() const
    return self.uglySide.call('ritual_ZNK16QFileSystemEntry4pathEv')

  def nativeFilePath(self) -> QByteArray:
    """
    Calls Qt's 'NativePath QFileSystemEntry::nativeFilePath() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfilesystementry.html#nativeFilePath

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  NativePath QFileSystemEntry::nativeFilePath() const
    address = self.uglySide.call(
        'ritual_ZNK16QFileSystemEntry14nativeFilePathEv',
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def baseName(self) -> str:
    """
    Calls Qt's 'QString QFileSystemEntry::baseName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfilesystementry.html#baseName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileSystemEntry::baseName() const
    return self.uglySide.call('ritual_ZNK16QFileSystemEntry8baseNameEv')

  def completeBaseName(self) -> str:
    """
    Calls Qt's 'QString QFileSystemEntry::completeBaseName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfilesystementry.html#completeBaseName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileSystemEntry::completeBaseName() const
    return self.uglySide.call(
        'ritual_ZNK16QFileSystemEntry16completeBaseNameEv',
    )

  def suffix(self) -> str:
    """
    Calls Qt's 'QString QFileSystemEntry::suffix() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfilesystementry.html#suffix

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileSystemEntry::suffix() const
    return self.uglySide.call('ritual_ZNK16QFileSystemEntry6suffixEv')

  def completeSuffix(self) -> str:
    """
    Calls Qt's 'QString QFileSystemEntry::completeSuffix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfilesystementry.html#completeSuffix

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileSystemEntry::completeSuffix() const
    return self.uglySide.call(
        'ritual_ZNK16QFileSystemEntry14completeSuffixEv',
    )

  def isRoot(self) -> bool:
    """
    Calls Qt's 'bool QFileSystemEntry::isRoot() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfilesystementry.html#isRoot
    """
    #  bool QFileSystemEntry::isRoot() const
    return self.uglySide.call('ritual_ZNK16QFileSystemEntry6isRootEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QFileSystemEntry::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfilesystementry.html#isEmpty
    """
    #  bool QFileSystemEntry::isEmpty() const
    return self.uglySide.call('ritual_ZNK16QFileSystemEntry7isEmptyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filePath.SET
  def _setM_filePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFileSystemEntry::m_filePath'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_filePath', value, str)
    #  writes the data member QString QFileSystemEntry::m_filePath
    self.uglySide.call('ritual_set_16QFileSystemEntry10m_filePath', value)

  @m_nativeFilePath.SET
  def _setM_nativeFilePath(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QFileSystemEntry::NativePath
    QFileSystemEntry::m_nativeFilePath'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_nativeFilePath', value, QByteArray)
    #  writes the data member NativePath QFileSystemEntry::m_nativeFilePath
    self.uglySide.call(
        'ritual_set_16QFileSystemEntry16m_nativeFilePath',
        self._valueOf(value),
    )

  @m_lastSeparator.SET
  def _setM_lastSeparator(self, value: int) -> None:
    """
    Writes Qt's data member 'qint16 QFileSystemEntry::m_lastSeparator'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lastSeparator', value, int)
    #  writes the data member qint16 QFileSystemEntry::m_lastSeparator
    self.uglySide.call(
        'ritual_set_16QFileSystemEntry15m_lastSeparator', value,
    )

  @m_firstDotInFileName.SET
  def _setM_firstDotInFileName(self, value: int) -> None:
    """
    Writes Qt's data member 'qint16 QFileSystemEntry::m_firstDotInFileName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_firstDotInFileName', value, int)
    #  writes the data member qint16 QFileSystemEntry::m_firstDotInFileName
    self.uglySide.call(
        'ritual_set_16QFileSystemEntry20m_firstDotInFileName', value,
    )

  @m_lastDotInFileName.SET
  def _setM_lastDotInFileName(self, value: int) -> None:
    """
    Writes Qt's data member 'qint16 QFileSystemEntry::m_lastDotInFileName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lastDotInFileName', value, int)
    #  writes the data member qint16 QFileSystemEntry::m_lastDotInFileName
    self.uglySide.call(
        'ritual_set_16QFileSystemEntry19m_lastDotInFileName', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFileSystemEntry:
    """
    Gives a new QFileSystemEntry made by Qt's copy constructor: a C++
    QFileSystemEntry of its own, which Python owns, holding what this one
    holds.
    """
    return QFileSystemEntry(self)

  def __deepcopy__(self, memo: dict) -> QFileSystemEntry:
    """As '__copy__': C++ copies a QFileSystemEntry whole."""
    return QFileSystemEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QFileSystemEntry::QFileSystemEntry()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfilesystementry.html#QFileSystemEntry
    """
    #  QFileSystemEntry::QFileSystemEntry()
    self._noteCreation(QFileSystemEntry, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QFileSystemEntryC1Ev',
    ))

  @overload(str)
  def __init__(self, filePath: str) -> None:
    """
    Notes what was given, for Qt's 'QFileSystemEntry::QFileSystemEntry(const
    QString &filePath)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfilesystementry.html#QFileSystemEntry

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QFileSystemEntry::QFileSystemEntry(const QString &filePath)
    self._noteCreation(QFileSystemEntry, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QFileSystemEntryC1ERK7QString', filePath,
    ))

  @overload(str, FromInternalPath)
  def __init__(self, filePath: str, dummy: FromInternalPath) -> None:
    """
    Notes what was given, for Qt's 'QFileSystemEntry::QFileSystemEntry(const
    QString &filePath, FromInternalPath dummy)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfilesystementry.html#QFileSystemEntry

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    dummy : FromInternalPath
      Passed on as a value: Qt reads the C++
      QFileSystemEntry::FromInternalPath, which stays Python's own.
    """
    #  QFileSystemEntry::QFileSystemEntry(const QString &filePath,
    #      FromInternalPath dummy)
    self._noteCreation(QFileSystemEntry, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QFileSystemEntryC1ERK7QStringNS_16FromInternalPathE',
        filePath, self._valueOf(dummy),
    ))

  @overload(QByteArray, FromNativePath)
  def __init__(
      self,
      nativeFilePath: QByteArray,
      dummy: FromNativePath,
  ) -> None:
    """
    Notes what was given, for Qt's 'QFileSystemEntry::QFileSystemEntry(const
    NativePath &nativeFilePath, FromNativePath dummy)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfilesystementry.html#QFileSystemEntry

    Parameters
    ----------

    nativeFilePath : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    dummy : FromNativePath
      Passed on as a value: Qt reads the C++
      QFileSystemEntry::FromNativePath, which stays Python's own.
    """
    #  QFileSystemEntry::QFileSystemEntry(const NativePath &nativeFilePath,
    #      FromNativePath dummy)
    self._noteCreation(QFileSystemEntry, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QFileSystemEntryC1ERK10QByteArrayNS_14FromNativePathE',
        self._valueOf(nativeFilePath), self._valueOf(dummy),
    ))

  @overload(str, QByteArray)
  def __init__(self, filePath: str, nativeFilePath: QByteArray) -> None:
    """
    Notes what was given, for Qt's 'QFileSystemEntry::QFileSystemEntry(const
    QString &filePath, const NativePath &nativeFilePath)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfilesystementry.html#QFileSystemEntry

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    nativeFilePath : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QFileSystemEntry::QFileSystemEntry(const QString &filePath, const
    #      NativePath &nativeFilePath)
    self._noteCreation(QFileSystemEntry, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QFileSystemEntryC1ERK7QStringRK10QByteArray',
        filePath, self._valueOf(nativeFilePath),
    ))

  @overload(THIS)
  def __init__(self, other: QFileSystemEntry) -> None:
    """
    Notes what was given, for Qt's 'QFileSystemEntry::QFileSystemEntry(const
    QFileSystemEntry &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfilesystementry.html#QFileSystemEntry

    Parameters
    ----------

    other : QFileSystemEntry
      Passed on as a value: Qt reads the C++ QFileSystemEntry, which stays
      Python's own.
    """
    #  QFileSystemEntry::QFileSystemEntry(const QFileSystemEntry &other)
    self._noteCreation(QFileSystemEntry, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QFileSystemEntryC1ERKS_', self._valueOf(other),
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

  def clear(self) -> None:
    """
    Calls Qt's 'void QFileSystemEntry::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qfilesystementry.html#clear
    """
    #  void QFileSystemEntry::clear()
    self.uglySide.call('ritual_ZN16QFileSystemEntry5clearEv')

  def resolveFilePath(self) -> None:
    """
    Calls Qt's 'void QFileSystemEntry::resolveFilePath() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfilesystementry.html#resolveFilePath
    """
    #  void QFileSystemEntry::resolveFilePath() const
    self.uglySide.call('ritual_ZNK16QFileSystemEntry15resolveFilePathEv')

  def resolveNativeFilePath(self) -> None:
    """
    Calls Qt's 'void QFileSystemEntry::resolveNativeFilePath() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfilesystementry.html#resolveNativeFilePath
    """
    #  void QFileSystemEntry::resolveNativeFilePath() const
    self.uglySide.call(
        'ritual_ZNK16QFileSystemEntry21resolveNativeFilePathEv',
    )

  def findLastSeparator(self) -> None:
    """
    Calls Qt's 'void QFileSystemEntry::findLastSeparator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfilesystementry.html#findLastSeparator
    """
    #  void QFileSystemEntry::findLastSeparator() const
    self.uglySide.call('ritual_ZNK16QFileSystemEntry17findLastSeparatorEv')

  def findFileNameSeparators(self) -> None:
    """
    Calls Qt's 'void QFileSystemEntry::findFileNameSeparators() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfilesystementry.html#findFileNameSeparators
    """
    #  void QFileSystemEntry::findFileNameSeparators() const
    self.uglySide.call(
        'ritual_ZNK16QFileSystemEntry22findFileNameSeparatorsEv',
    )

  @staticmethod
  def isAbsolute(*__, **_) -> Never:
    """
    Qt's 'bool QFileSystemEntry::isAbsolute() const': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QFileSystemEntry.isAbsolute' has no cute function yet. Qt's 'bool "
        "QFileSystemEntry::isAbsolute() const': cannot be called and cannot "
        "be called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def isClean(*__, **_) -> Never:
    """
    Qt's 'bool QFileSystemEntry::isClean() const': leans on
    'qt_isPathNormalized(QString const&,
    QFlags<QDirPrivate::PathNormalization>)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QFileSystemEntry.isClean' has no cute function yet. Qt's 'bool "
        "QFileSystemEntry::isClean() const': leans on "
        "'qt_isPathNormalized(QString const&, "
        "QFlags<QDirPrivate::PathNormalization>)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def isRelative(*__, **_) -> Never:
    """
    Qt's 'bool QFileSystemEntry::isRelative() const': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QFileSystemEntry.isRelative' has no cute function yet. Qt's 'bool "
        "QFileSystemEntry::isRelative() const': cannot be called and cannot "
        "be called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")
