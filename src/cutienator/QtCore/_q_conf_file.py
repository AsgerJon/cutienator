"""
QConfFile binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qsettings_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QConfFile to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QConfFile(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QConfFile: a plain Python object standing in front of
  one C++ QConfFile.

  What exists
  -----------

  Every function of Qt's QConfFile that has a ritual and that Python can call
  so far, 1 name in all: 'isWritable'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QConfFile that Python can read are attributes, 5 in all:
  'name', 'timeStamp', 'size', 'ref', 'userPerms'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ParsedSettingsMap QConfFile::mergedKeyMap() const': gives a map of
    'QMap<QSettingsKey, QVariant>', whose class has no rituals of that map,
    so its cute class makes no kind of map of it.
  - Qt's 'reads the data member UnparsedSettingsMap
    QConfFile::unparsedIniSections': a map of 'QMap<QSettingsKey,
    QByteArray>', whose class has no rituals of that map, so its cute class
    makes no kind of map of it.
  - Qt's 'reads the data member ParsedSettingsMap QConfFile::originalKeys': a
    map of 'QMap<QSettingsKey, QVariant>', whose class has no rituals of that
    map, so its cute class makes no kind of map of it.
  - Qt's 'reads the data member ParsedSettingsMap QConfFile::addedKeys': a
    map of 'QMap<QSettingsKey, QVariant>', whose class has no rituals of that
    map, so its cute class makes no kind of map of it.
  - Qt's 'reads the data member ParsedSettingsMap QConfFile::removedKeys': a
    map of 'QMap<QSettingsKey, QVariant>', whose class has no rituals of that
    map, so its cute class makes no kind of map of it.

  What has no ritual
  ------------------

  6 of the 8 functions Qt declares: 4 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 cannot be
  called and cannot be called through the meta-object and cannot be copied; 1
  not a gap.

  What to expect
  --------------

  - The C++ QConfFile is created at the first use, not by 'QConfFile(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QConfFile.
  - Each name of Qt's QConfFile that has no cute function yet, '__init__',
    'clearCache', 'fromName', 'mergedKeyMap', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QConfFile'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QConfFile, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  name = Field()
  timeStamp = Field()
  size = Field()
  ref = Field()
  userPerms = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QConfFile::name'.
    """
    #  reads the data member QString QConfFile::name
    return self.uglySide.call('ritual_get_9QConfFile4name')

  @timeStamp.GET
  def _getTimeStamp(self) -> QDateTime:
    """
    Reads Qt's data member 'QDateTime QConfFile::timeStamp' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QConfFile. It keeps this object alive while it is held.
    """
    #  reads the data member QDateTime QConfFile::timeStamp
    address = self.uglySide.call('ritual_get_9QConfFile9timeStamp')
    from . import QDateTime
    return QDateTime._cuteInside(address, self)

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'qint64 QConfFile::size'.
    """
    #  reads the data member qint64 QConfFile::size
    return self.uglySide.call('ritual_get_9QConfFile4size')

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QConfFile::ref' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QConfFile. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QConfFile::ref
    address = self.uglySide.call('ritual_get_9QConfFile3ref')
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @userPerms.GET
  def _getUserPerms(self) -> bool:
    """
    Reads Qt's data member 'bool QConfFile::userPerms'.
    """
    #  reads the data member bool QConfFile::userPerms
    return self.uglySide.call('ritual_get_9QConfFile9userPerms')

  def isWritable(self) -> bool:
    """
    Calls Qt's 'bool QConfFile::isWritable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qconffile.html#isWritable
    """
    #  bool QConfFile::isWritable() const
    return self.uglySide.call('ritual_ZNK9QConfFile10isWritableEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QConfFile::name'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QConfFile::name
    self.uglySide.call('ritual_set_9QConfFile4name', value)

  @timeStamp.SET
  def _setTimeStamp(self, value: QDateTime) -> None:
    """
    Writes Qt's data member 'QDateTime QConfFile::timeStamp'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QDateTime
    if not isinstance(value, QDateTime):
      raise TypeException('timeStamp', value, QDateTime)
    #  writes the data member QDateTime QConfFile::timeStamp
    self.uglySide.call(
        'ritual_set_9QConfFile9timeStamp', self._valueOf(value),
    )

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QConfFile::size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member qint64 QConfFile::size
    self.uglySide.call('ritual_set_9QConfFile4size', value)

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QConfFile::ref'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QConfFile::ref
    self.uglySide.call('ritual_set_9QConfFile3ref', self._valueOf(value))

  @userPerms.SET
  def _setUserPerms(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QConfFile::userPerms'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('userPerms', value, bool)
    #  writes the data member bool QConfFile::userPerms
    self.uglySide.call('ritual_set_9QConfFile9userPerms', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QConfFile::QConfFile(const QConfFile &a0)': cannot be called and
      cannot be called through the meta-object and cannot be copied: no
      header file has its code, Qt's source does not mark it or its class for
      use from outside Qt or writes it 'inline' or nowhere, and it is no
      signal, slot or invokable function giving back nothing, of a class
      built on QObject, and Qt's source has no code for it that could be told
      from the rest.
    - Qt's 'QConfFile::QConfFile(const QString &name, bool _userPerms)': Qt's
      library has no name for it, and its code in Qt's source does not
      compile apart from its file: use of undeclared identifier
      'usedHashFunc'.
    """
    raise NotImplementedError(
        "'QConfFile.__init__' has no cute function yet. Qt's "
        "'QConfFile::QConfFile(const QConfFile &a0)': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest. Qt's "
        "'QConfFile::QConfFile(const QString &name, bool _userPerms)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'usedHashFunc'.")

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

  @staticmethod
  def clearCache(*__, **_) -> Never:
    """
    Qt's 'void QConfFile::clearCache()': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'settingsGlobalMutex'.
    """
    raise NotImplementedError(
        "'QConfFile.clearCache' has no cute function yet. Qt's 'void "
        "QConfFile::clearCache()': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'settingsGlobalMutex'.")

  @staticmethod
  def fromName(*__, **_) -> Never:
    """
    Qt's 'QConfFile *QConfFile::fromName(const QString &name, bool
    _userPerms)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'usedHashFunc'.
    """
    raise NotImplementedError(
        "'QConfFile.fromName' has no cute function yet. Qt's 'QConfFile "
        "*QConfFile::fromName(const QString &name, bool _userPerms)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'usedHashFunc'.")

  @staticmethod
  def mergedKeyMap(*__, **_) -> Never:
    """
    Qt's 'ParsedSettingsMap QConfFile::mergedKeyMap() const': gives a map of
    'QMap<QSettingsKey, QVariant>', whose class has no rituals of that map,
    so its cute class makes no kind of map of it.
    """
    raise NotImplementedError(
        "'QConfFile.mergedKeyMap' has no cute function yet. Qt's "
        "'ParsedSettingsMap QConfFile::mergedKeyMap() const': gives a map "
        "of 'QMap<QSettingsKey, QVariant>', whose class has no rituals of "
        "that map, so its cute class makes no kind of map of it.")


#  Qt's 'QList<QConfFile *>': the list of QConfFile, which 'QList[QConfFile]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QConfFile.
QList.createSpecialization(
    QConfFile, 'address',
    make='ritual_list_make_QConfFile_ptr',
    add='ritual_list_add_QConfFile_ptr',
    size='ritual_list_size_QConfFile_ptr',
    at='ritual_list_at_QConfFile_ptr',
    drop='ritual_list_drop_QConfFile_ptr',
)
