"""
QKqueueFileSystemWatcherEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qfilesystemwatcher_kqueue_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QKqueueFileSystemWatcherEngine to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from . import QFileSystemWatcherEngine, QHash, QObject, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QKqueueFileSystemWatcherEngine(QFileSystemWatcherEngine):
  """
  The cute side of Qt's QKqueueFileSystemWatcherEngine: a plain Python object
  standing in front of one C++ QKqueueFileSystemWatcherEngine.

  It is built on the cute 'QFileSystemWatcherEngine', as Qt's
  QKqueueFileSystemWatcherEngine is built on Qt's QFileSystemWatcherEngine,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QKqueueFileSystemWatcherEngine that has a ritual and
  that Python can call so far, 6 names in all: 'metaObject', 'tr', 'create',
  'addPaths', 'removePaths', 'readFromKqueue'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  QKqueueFileSystemWatcherEngine that Python can read are attributes, 2 in
  all: 'kqfd', 'idToPath'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QKqueueFileSystemWatcherEngine::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QKqueueFileSystemWatcherEngine::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QKqueueFileSystemWatcherEngine::~QKqueueFileSystemWatcherEngine()':
    the destructor: Python never removes a C++
    QKqueueFileSystemWatcherEngine.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QKqueueFileSystemWatcherEngine is created at the first use, not
    by 'QKqueueFileSystemWatcherEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QKqueueFileSystemWatcherEngine.
  - Qt tells when it has removed the C++ QKqueueFileSystemWatcherEngine.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QKqueueFileSystemWatcherEngine::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qkqueuefilesystemwatcherengine.html#tr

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
    #  QString QKqueueFileSystemWatcherEngine::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN30QKqueueFileSystemWatcherEngine2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def create(
      parent: Optional[QObject],
  ) -> Optional[QKqueueFileSystemWatcherEngine]:
    """
    Calls Qt's 'QKqueueFileSystemWatcherEngine
    *QKqueueFileSystemWatcherEngine::create(QObject *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qkqueuefilesystemwatcherengine.html#create

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QKqueueFileSystemWatcherEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QKqueueFileSystemWatcherEngine
    #      *QKqueueFileSystemWatcherEngine::create(QObject *parent)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN30QKqueueFileSystemWatcherEngine6createEP7QObject',
        CuteMixin._addressOf(parent, 'QObject'),
    )
    return QKqueueFileSystemWatcherEngine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QKqueueFileSystemWatcherEngine'

  #  A C++ QKqueueFileSystemWatcherEngine Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QKqueueFileSystemWatcherEngine'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QKqueueFileSystemWatcherEngine, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  kqfd = Field()
  idToPath = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @kqfd.GET
  def _getKqfd(self) -> int:
    """
    Reads Qt's data member 'int QKqueueFileSystemWatcherEngine::kqfd'.
    """
    #  reads the data member int QKqueueFileSystemWatcherEngine::kqfd
    return self.uglySide.call(
        'ritual_get_30QKqueueFileSystemWatcherEngine4kqfd',
    )

  @idToPath.GET
  def _getIdToPath(self) -> QHash[int, str]:
    """
    Reads Qt's data member 'QHash<int, QString>
    QKqueueFileSystemWatcherEngine::idToPath' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QKqueueFileSystemWatcherEngine. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHash<int, QString>
    #      QKqueueFileSystemWatcherEngine::idToPath
    address = self.uglySide.call(
        'ritual_get_30QKqueueFileSystemWatcherEngine8idToPath',
    )
    return QHash[int, str]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QKqueueFileSystemWatcherEngine::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qkqueuefilesystemwatcherengine.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QKqueueFileSystemWatcherEngine::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK30QKqueueFileSystemWatcherEngine10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @kqfd.SET
  def _setKqfd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QKqueueFileSystemWatcherEngine::kqfd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('kqfd', value, int)
    #  writes the data member int QKqueueFileSystemWatcherEngine::kqfd
    self.uglySide.call(
        'ritual_set_30QKqueueFileSystemWatcherEngine4kqfd', value,
    )

  @idToPath.SET
  def _setIdToPath(self, value: QHash[int, str]) -> None:
    """
    Writes Qt's data member 'QHash<int, QString>
    QKqueueFileSystemWatcherEngine::idToPath'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QHash[int, str](value)
    if not isinstance(value, QHash[int, str]):
      raise TypeException('idToPath', value, QHash[int, str])
    #  writes the data member QHash<int, QString>
    #      QKqueueFileSystemWatcherEngine::idToPath
    self.uglySide.call(
        'ritual_set_30QKqueueFileSystemWatcherEngine8idToPath',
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

  @overload(int, QObject)
  @overload(int, NoneType)
  def __init__(self, kqfd: int, parent: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's
    'QKqueueFileSystemWatcherEngine::QKqueueFileSystemWatcherEngine(int kqfd,
    QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qkqueuefilesystemwatcherengine.html

    Parameters
    ----------

    kqfd : int
      Passed on as it is.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QKqueueFileSystemWatcherEngine::QKqueueFileSystemWatcherEngine(int
    #      kqfd, QObject *parent)
    self._noteCreation(
        QKqueueFileSystemWatcherEngine, lambda: Rituals.callFrom(
            'QtCore',
            'ritual_ZN30QKqueueFileSystemWatcherEngineC1EiP7QObject',
            kqfd, self._addressOf(parent, 'QObject'),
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

  @overload(QStringList, int, int)
  @overload(QStringList, int, NoneType)
  @overload(QStringList, NoneType, int)
  @overload(QStringList, NoneType, NoneType)
  def addPaths(
      self,
      paths: QStringList,
      files: Optional[int],
      directories: Optional[int],
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QKqueueFileSystemWatcherEngine::addPaths(const
    QStringList &paths, QStringList *files, QStringList *directories)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qkqueuefilesystemwatcherengine.html#addPaths

    Parameters
    ----------

    paths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    files : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    directories : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QKqueueFileSystemWatcherEngine::addPaths(const QStringList
    #      &paths, QStringList *files, QStringList *directories)
    ritual = (
        'ritual_ZN30QKqueueFileSystemWatcherEngine8addPathsERK5QListI7QStri'
        'ngEPS2_S5_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QKqueueFileSystemWatcherEngine8addPathsERK5QListI'
          '7QStringEPS2_S5_')
    address = self.uglySide.call(
        ritual, self._valueOf(paths), files, directories,
    )
    return QStringList._cuteOwning(address)

  @overload(QStringList, int, int)
  @overload(QStringList, int, NoneType)
  @overload(QStringList, NoneType, int)
  @overload(QStringList, NoneType, NoneType)
  def removePaths(
      self,
      paths: QStringList,
      files: Optional[int],
      directories: Optional[int],
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QKqueueFileSystemWatcherEngine::removePaths(const
    QStringList &paths, QStringList *files, QStringList *directories)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qkqueuefilesystemwatcherengine.html#removePaths

    Parameters
    ----------

    paths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    files : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    directories : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QKqueueFileSystemWatcherEngine::removePaths(const
    #      QStringList &paths, QStringList *files, QStringList *directories)
    ritual = (
        'ritual_ZN30QKqueueFileSystemWatcherEngine11removePathsERK5QListI7Q'
        'StringEPS2_S5_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QKqueueFileSystemWatcherEngine11removePathsERK5QL'
          'istI7QStringEPS2_S5_')
    address = self.uglySide.call(
        ritual, self._valueOf(paths), files, directories,
    )
    return QStringList._cuteOwning(address)

  def readFromKqueue(self) -> None:
    """
    Calls Qt's 'void QKqueueFileSystemWatcherEngine::readFromKqueue()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qkqueuefilesystemwatcherengine.html#readFromKqueue
    """
    #  void QKqueueFileSystemWatcherEngine::readFromKqueue()
    self.uglySide.call(
        'ritual_ZN30QKqueueFileSystemWatcherEngine14readFromKqueueEv',
    )
