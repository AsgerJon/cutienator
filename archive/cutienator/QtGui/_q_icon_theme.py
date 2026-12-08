"""
QIconTheme binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qiconloader_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QIconTheme to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QIconDirInfo


class QIconTheme(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIconTheme: a plain Python object standing in front
  of one C++ QIconTheme.

  C++ hands a QIconTheme around as a copy, so every C++ QIconTheme behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QIconTheme that has a ritual and that Python can
  call so far, 4 names in all: 'parents', 'keyList', 'contentDirs',
  'isValid'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QIconTheme that Python can read are attributes, 4 in all:
  'm_contentDirs', 'm_keyList', 'm_parents', 'm_valid'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIconTheme::~QIconTheme()': the destructor: Python removes its C++
    QIconTheme by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 8 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QIconTheme is created at the first use, not by 'QIconTheme(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QIconTheme back gives a copy the ritual made for
    Python, in a new cute QIconTheme.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIconTheme'

  #  Qt's '~QIconTheme()'. Naming it makes this a value class: Python owns
  #  every C++ QIconTheme behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QIconThemeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIconTheme, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_contentDirs = Field()
  m_keyList = Field()
  m_parents = Field()
  m_valid = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_contentDirs.GET
  def _getM_contentDirs(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QIconTheme::m_contentDirs' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QIconTheme. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList QIconTheme::m_contentDirs
    address = self.uglySide.call('ritual_get_10QIconTheme13m_contentDirs')
    return QStringList._cuteInside(address, self)

  @m_keyList.GET
  def _getM_keyList(self) -> QList[QIconDirInfo]:
    """
    Reads Qt's data member 'QList<QIconDirInfo> QIconTheme::m_keyList' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QIconTheme. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QIconDirInfo> QIconTheme::m_keyList
    address = self.uglySide.call('ritual_get_10QIconTheme9m_keyList')
    from . import QIconDirInfo
    return QList[QIconDirInfo]._cuteInside(address, self)

  @m_parents.GET
  def _getM_parents(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QIconTheme::m_parents' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QIconTheme. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList QIconTheme::m_parents
    address = self.uglySide.call('ritual_get_10QIconTheme9m_parents')
    return QStringList._cuteInside(address, self)

  @m_valid.GET
  def _getM_valid(self) -> bool:
    """
    Reads Qt's data member 'bool QIconTheme::m_valid'.
    """
    #  reads the data member bool QIconTheme::m_valid
    return self.uglySide.call('ritual_get_10QIconTheme7m_valid')

  def parents(self) -> QStringList:
    """
    Calls Qt's 'QStringList QIconTheme::parents() const'.

    Qt's own words: https://doc.qt.io/qt-6/qicontheme.html#parents

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QIconTheme::parents() const
    address = self.uglySide.call('ritual_ZNK10QIconTheme7parentsEv')
    return QStringList._cuteOwning(address)

  def keyList(self) -> QList[QIconDirInfo]:
    """
    Calls Qt's 'QList<QIconDirInfo> QIconTheme::keyList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qicontheme.html#keyList

    Returns
    -------

    QList[QIconDirInfo]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QIconDirInfo> QIconTheme::keyList() const
    address = self.uglySide.call('ritual_ZNK10QIconTheme7keyListEv')
    from . import QIconDirInfo
    return QList[QIconDirInfo]._cuteOwning(address)

  def contentDirs(self) -> QStringList:
    """
    Calls Qt's 'QStringList QIconTheme::contentDirs() const'.

    Qt's own words: https://doc.qt.io/qt-6/qicontheme.html#contentDirs

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QIconTheme::contentDirs() const
    address = self.uglySide.call('ritual_ZNK10QIconTheme11contentDirsEv')
    return QStringList._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QIconTheme::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qicontheme.html#isValid
    """
    #  bool QIconTheme::isValid() const
    return self.uglySide.call('ritual_ZNK10QIconTheme7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_contentDirs.SET
  def _setM_contentDirs(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QIconTheme::m_contentDirs'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_contentDirs', value, QStringList)
    #  writes the data member QStringList QIconTheme::m_contentDirs
    self.uglySide.call(
        'ritual_set_10QIconTheme13m_contentDirs', self._valueOf(value),
    )

  @m_keyList.SET
  def _setM_keyList(self, value: QList[QIconDirInfo]) -> None:
    """
    Writes Qt's data member 'QList<QIconDirInfo> QIconTheme::m_keyList'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QIconDirInfo
    if isinstance(value, (list, tuple)):
      value = QList[QIconDirInfo](value)
    if not isinstance(value, QList[QIconDirInfo]):
      raise TypeException('m_keyList', value, QList[QIconDirInfo])
    #  writes the data member QList<QIconDirInfo> QIconTheme::m_keyList
    self.uglySide.call(
        'ritual_set_10QIconTheme9m_keyList', self._valueOf(value),
    )

  @m_parents.SET
  def _setM_parents(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QIconTheme::m_parents'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_parents', value, QStringList)
    #  writes the data member QStringList QIconTheme::m_parents
    self.uglySide.call(
        'ritual_set_10QIconTheme9m_parents', self._valueOf(value),
    )

  @m_valid.SET
  def _setM_valid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QIconTheme::m_valid'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_valid', value, bool)
    #  writes the data member bool QIconTheme::m_valid
    self.uglySide.call('ritual_set_10QIconTheme7m_valid', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QIconTheme:
    """
    Gives a new QIconTheme made by Qt's copy constructor: a C++ QIconTheme of
    its own, which Python owns, holding what this one holds.
    """
    return QIconTheme(self)

  def __deepcopy__(self, memo: dict) -> QIconTheme:
    """As '__copy__': C++ copies a QIconTheme whole."""
    return QIconTheme(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QIconTheme::QIconTheme()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qicontheme.html#QIconTheme
    """
    #  QIconTheme::QIconTheme()
    self._noteCreation(QIconTheme, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QIconThemeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QIconTheme) -> None:
    """
    Notes what was given, for Qt's 'QIconTheme::QIconTheme(const QIconTheme
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qicontheme.html#QIconTheme

    Parameters
    ----------

    other : QIconTheme
      Passed on as a value: Qt reads the C++ QIconTheme, which stays Python's
      own.
    """
    #  QIconTheme::QIconTheme(const QIconTheme &other)
    self._noteCreation(QIconTheme, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QIconThemeC1ERKS_', self._valueOf(other),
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
