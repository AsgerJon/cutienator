"""
QQmlTypeLoaderThreadData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypeloaderdata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlTypeLoaderThreadData to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlTypeLoaderThreadData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlTypeLoaderThreadData: a plain Python object
  standing in front of one C++ QQmlTypeLoaderThreadData.

  What exists
  -----------

  No function of Qt's QQmlTypeLoaderThreadData yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlTypeLoaderThreadData that Python can read are attributes, 2 in all:
  'modulesForWhichPluginsHaveBeenProcessed', 'initializedPlugins'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'reads the data member ChecksumCache
    QQmlTypeLoaderThreadData::checksumCache': a map of 'QHash<unsigned long
    long, QByteArray>', whose class has no rituals of that map, so its cute
    class makes no kind of map of it.

  What has no ritual
  ------------------

  4 of the 5 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QQmlTypeLoaderThreadData is created at the first use, not by
    'QQmlTypeLoaderThreadData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlTypeLoaderThreadData.
  """

  #  The classes Qt writes inside QQmlTypeLoaderThreadData, each a class in
  #  here as in C++.

  class QmldirInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlTypeLoaderThreadData::QmldirInfo: a plain
    Python object standing in front of one C++
    QQmlTypeLoaderThreadData::QmldirInfo.

    C++ hands a QQmlTypeLoaderThreadData::QmldirInfo around as a copy, so
    every C++ QQmlTypeLoaderThreadData::QmldirInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlTypeLoaderThreadData::QmldirInfo yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlTypeLoaderThreadData::QmldirInfo that Python can read are attributes,
    4 in all: 'version', 'qmldirFilePath', 'qmldirPathUrl', 'next'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlTypeLoaderThreadData::QmldirInfo::~QmldirInfo()': the
      destructor: Python removes its C++ QQmlTypeLoaderThreadData::QmldirInfo
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlTypeLoaderThreadData::QmldirInfo is created at the first
      use, not by 'QQmlTypeLoaderThreadData::QmldirInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlTypeLoaderThreadData::QmldirInfo back gives a
      copy the ritual made for Python, in a new cute
      QQmlTypeLoaderThreadData::QmldirInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlTypeLoaderThreadData::QmldirInfo'

    #  Qt's '~QQmlTypeLoaderThreadData::QmldirInfo()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QQmlTypeLoaderThreadData::QmldirInfo behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN24QQmlTypeLoaderThreadData10QmldirInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlTypeLoaderThreadData::QmldirInfo, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    version = Field()
    qmldirFilePath = Field()
    qmldirPathUrl = Field()
    next = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @version.GET
    def _getVersion(self) -> QTypeRevision:
      """
      Reads Qt's data member 'QTypeRevision
      QQmlTypeLoaderThreadData::QmldirInfo::version' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlTypeLoaderThreadData::QmldirInfo. It keeps this object alive while
      it is held.
      """
      #  reads the data member QTypeRevision
      #      QQmlTypeLoaderThreadData::QmldirInfo::version
      address = self.uglySide.call(
          'ritual_get_24QQmlTypeLoaderThreadData10QmldirInfo7version',
      )
      from ..QtCore import QTypeRevision
      return QTypeRevision._cuteInside(address, self)

    @qmldirFilePath.GET
    def _getQmldirFilePath(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlTypeLoaderThreadData::QmldirInfo::qmldirFilePath'.
      """
      #  reads the data member QString
      #      QQmlTypeLoaderThreadData::QmldirInfo::qmldirFilePath
      return self.uglySide.call(
          'ritual_get_24QQmlTypeLoaderThreadData10QmldirInfo14qmldirFilePat'
          'h',
      )

    @qmldirPathUrl.GET
    def _getQmldirPathUrl(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlTypeLoaderThreadData::QmldirInfo::qmldirPathUrl'.
      """
      #  reads the data member QString
      #      QQmlTypeLoaderThreadData::QmldirInfo::qmldirPathUrl
      return self.uglySide.call(
          'ritual_get_24QQmlTypeLoaderThreadData10QmldirInfo13qmldirPathUrl',
      )

    @next.GET
    def _getNext(self) -> Optional[QQmlTypeLoaderThreadData.QmldirInfo]:
      """
      Reads Qt's data member 'QQmlTypeLoaderThreadData::QmldirInfo *
      QQmlTypeLoaderThreadData::QmldirInfo::next'.
      """
      #  reads the data member QmldirInfo *
      #      QQmlTypeLoaderThreadData::QmldirInfo::next
      address = self.uglySide.call(
          'ritual_get_24QQmlTypeLoaderThreadData10QmldirInfo4next',
      )
      return QQmlTypeLoaderThreadData.QmldirInfo._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @version.SET
    def _setVersion(self, value: QTypeRevision) -> None:
      """
      Writes Qt's data member 'QTypeRevision
      QQmlTypeLoaderThreadData::QmldirInfo::version'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QTypeRevision
      if not isinstance(value, QTypeRevision):
        raise TypeException('version', value, QTypeRevision)
      #  writes the data member QTypeRevision
      #      QQmlTypeLoaderThreadData::QmldirInfo::version
      self.uglySide.call(
          'ritual_set_24QQmlTypeLoaderThreadData10QmldirInfo7version',
          self._valueOf(value),
      )

    @qmldirFilePath.SET
    def _setQmldirFilePath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlTypeLoaderThreadData::QmldirInfo::qmldirFilePath'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('qmldirFilePath', value, str)
      #  writes the data member QString
      #      QQmlTypeLoaderThreadData::QmldirInfo::qmldirFilePath
      self.uglySide.call(
          'ritual_set_24QQmlTypeLoaderThreadData10QmldirInfo14qmldirFilePat'
          'h',
          value,
      )

    @qmldirPathUrl.SET
    def _setQmldirPathUrl(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlTypeLoaderThreadData::QmldirInfo::qmldirPathUrl'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('qmldirPathUrl', value, str)
      #  writes the data member QString
      #      QQmlTypeLoaderThreadData::QmldirInfo::qmldirPathUrl
      self.uglySide.call(
          'ritual_set_24QQmlTypeLoaderThreadData10QmldirInfo13qmldirPathUrl',
          value,
      )

    @next.SET
    def _setNext(self, value: QQmlTypeLoaderThreadData.QmldirInfo) -> None:
      """
      Writes Qt's data member 'QQmlTypeLoaderThreadData::QmldirInfo *
      QQmlTypeLoaderThreadData::QmldirInfo::next'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QQmlTypeLoaderThreadData.QmldirInfo, NoneType)):
        raise TypeException(
            'next', value, QQmlTypeLoaderThreadData.QmldirInfo, NoneType)
      #  writes the data member QmldirInfo *
      #      QQmlTypeLoaderThreadData::QmldirInfo::next
      self.uglySide.call(
          'ritual_set_24QQmlTypeLoaderThreadData10QmldirInfo4next',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QmldirInfo:
      """
      Gives a new QQmlTypeLoaderThreadData::QmldirInfo made by Qt's copy
      constructor: a C++ QQmlTypeLoaderThreadData::QmldirInfo of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlTypeLoaderThreadData.QmldirInfo(self)

    def __deepcopy__(self, memo: dict) -> QmldirInfo:
      """As '__copy__': C++ copies a QQmlTypeLoaderThreadData::QmldirInfo whole."""
      return QQmlTypeLoaderThreadData.QmldirInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTypeLoaderThreadData::QmldirInfo::QmldirInfo()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeloaderthreaddata-qmldirinfo.html
      """
      #  QQmlTypeLoaderThreadData::QmldirInfo::QmldirInfo()
      self._noteCreation(
          QQmlTypeLoaderThreadData.QmldirInfo, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN24QQmlTypeLoaderThreadData10QmldirInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlTypeLoaderThreadData.QmldirInfo) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTypeLoaderThreadData::QmldirInfo::QmldirInfo(const
      QQmlTypeLoaderThreadData::QmldirInfo &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeloaderthreaddata-qmldirinfo.html

      Parameters
      ----------

      other : QQmlTypeLoaderThreadData.QmldirInfo
        Passed on as a value: Qt reads the C++
        QQmlTypeLoaderThreadData::QmldirInfo, which stays Python's own.
      """
      #  QQmlTypeLoaderThreadData::QmldirInfo::QmldirInfo(const
      #      QQmlTypeLoaderThreadData::QmldirInfo &other)
      self._noteCreation(
          QQmlTypeLoaderThreadData.QmldirInfo, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN24QQmlTypeLoaderThreadData10QmldirInfoC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlTypeLoaderThreadData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlTypeLoaderThreadData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  modulesForWhichPluginsHaveBeenProcessed = Field()
  initializedPlugins = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @modulesForWhichPluginsHaveBeenProcessed.GET
  def _getModulesForWhichPluginsHaveBeenProcessed(self) -> QSet[str]:
    """
    Reads Qt's data member 'QSet<QString>
    QQmlTypeLoaderThreadData::modulesForWhichPluginsHaveBeenProcessed' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlTypeLoaderThreadData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSet<QString>
    #      QQmlTypeLoaderThreadData::modulesForWhichPluginsHaveBeenProcessed
    address = self.uglySide.call(
        'ritual_get_24QQmlTypeLoaderThreadData39modulesForWhichPluginsHaveB'
        'eenProcessed',
    )
    return QSet[str]._cuteInside(address, self)

  @initializedPlugins.GET
  def _getInitializedPlugins(self) -> QSet[str]:
    """
    Reads Qt's data member 'QSet<QString>
    QQmlTypeLoaderThreadData::initializedPlugins' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlTypeLoaderThreadData. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QString>
    #      QQmlTypeLoaderThreadData::initializedPlugins
    address = self.uglySide.call(
        'ritual_get_24QQmlTypeLoaderThreadData18initializedPlugins',
    )
    return QSet[str]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @modulesForWhichPluginsHaveBeenProcessed.SET
  def _setModulesForWhichPluginsHaveBeenProcessed(
      self,
      value: QSet[str],
  ) -> None:
    """
    Writes Qt's data member 'QSet<QString>
    QQmlTypeLoaderThreadData::modulesForWhichPluginsHaveBeenProcessed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[str](value)
    if not isinstance(value, QSet[str]):
      raise TypeException(
          'modulesForWhichPluginsHaveBeenProcessed', value, QSet[str])
    #  writes the data member QSet<QString>
    #      QQmlTypeLoaderThreadData::modulesForWhichPluginsHaveBeenProcessed
    self.uglySide.call(
        'ritual_set_24QQmlTypeLoaderThreadData39modulesForWhichPluginsHaveB'
        'eenProcessed',
        self._valueOf(value),
    )

  @initializedPlugins.SET
  def _setInitializedPlugins(self, value: QSet[str]) -> None:
    """
    Writes Qt's data member 'QSet<QString>
    QQmlTypeLoaderThreadData::initializedPlugins'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[str](value)
    if not isinstance(value, QSet[str]):
      raise TypeException('initializedPlugins', value, QSet[str])
    #  writes the data member QSet<QString>
    #      QQmlTypeLoaderThreadData::initializedPlugins
    self.uglySide.call(
        'ritual_set_24QQmlTypeLoaderThreadData18initializedPlugins',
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlTypeLoaderThreadData::QQmlTypeLoaderThreadData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloaderthreaddata.html
    """
    #  QQmlTypeLoaderThreadData::QQmlTypeLoaderThreadData()
    self._noteCreation(QQmlTypeLoaderThreadData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN24QQmlTypeLoaderThreadDataC1Ev',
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
