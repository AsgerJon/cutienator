"""
QQmlPropertyResolver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlpropertyresolver_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlPropertyResolver to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from . import QQmlPropertyCache

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QQmlPropertyData


class QQmlPropertyResolver(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPropertyResolver: a plain Python object standing
  in front of one C++ QQmlPropertyResolver.

  C++ hands a QQmlPropertyResolver around as a copy, so every C++
  QQmlPropertyResolver behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlPropertyResolver that has a ritual and that
  Python can call so far, 2 names in all: 'property', 'signal'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPropertyResolver that Python can read are attributes, 1 in all:
  'cache'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPropertyResolver::~QQmlPropertyResolver()': the destructor:
    Python removes its C++ QQmlPropertyResolver by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQmlPropertyResolver is created at the first use, not by
    'QQmlPropertyResolver(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPropertyResolver back gives a copy the ritual
    made for Python, in a new cute QQmlPropertyResolver.
  """

  #  The enums Qt writes inside QQmlPropertyResolver, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class RevisionCheck(CuteNum):
    """
    The enum 'QQmlPropertyResolver::RevisionCheck' of Qt, with the 2 names Qt
    gives in it.
    """

    CheckRevision = Kee[int](0)
    IgnoreRevision = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPropertyResolver'

  #  What C++ makes a QQmlPropertyResolver of, unasked, where a
  #  QQmlPropertyResolver is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQmlPropertyResolver is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlPropertyCache.ConstPtr',)

  #  Qt's '~QQmlPropertyResolver()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlPropertyResolver behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QQmlPropertyResolverD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPropertyResolver, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  cache = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cache.GET
  def _getCache(self) -> QQmlPropertyCache.ConstPtr:
    """
    Reads Qt's data member 'QQmlPropertyCache::ConstPtr
    QQmlPropertyResolver::cache' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlPropertyResolver. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlPropertyCache::ConstPtr
    #      QQmlPropertyResolver::cache
    address = self.uglySide.call('ritual_get_20QQmlPropertyResolver5cache')
    return QQmlPropertyCache.ConstPtr._cuteInside(address, self)

  @overload(int)
  def property(self, index: int) -> Optional[QQmlPropertyData]:
    """
    Calls Qt's 'const QQmlPropertyData *QQmlPropertyResolver::property(int
    index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertyresolver.html#property

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQmlPropertyData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QQmlPropertyData *QQmlPropertyResolver::property(int index)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK20QQmlPropertyResolver8propertyEi', index,
    )
    from . import QQmlPropertyData
    return QQmlPropertyData._cuteAt(address)

  @overload(str)
  @overload(str, RevisionCheck)
  def property(
      self,
      name: str,
      check: RevisionCheck = RevisionCheck.CheckRevision,
  ) -> Tuple[Optional[QQmlPropertyData], bool]:
    """
    Calls Qt's 'const QQmlPropertyData *QQmlPropertyResolver::property(const
    QString &name, bool *notInRevision, RevisionCheck check) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertyresolver.html#property

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    check : RevisionCheck
      Passed on as its number. May be left out, as in Qt: it is then
      RevisionCheck.CheckRevision.

    Returns
    -------

    Tuple[Optional[QQmlPropertyData], bool]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object. Then what Qt left in 'notInRevision'.
    """
    #  const QQmlPropertyData *QQmlPropertyResolver::property(const QString
    #      &name, bool *notInRevision, RevisionCheck check) const
    notInRevision = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZNK20QQmlPropertyResolver8propertyERK7QStringPbNS_13Revisio'
        'nCheckE',
        name, ctypes.addressof(notInRevision), check.value,
    )
    from . import QQmlPropertyData
    given = QQmlPropertyData._cuteAt(address)
    return given, notInRevision.value

  @overload(str)
  @overload(str, RevisionCheck)
  def signal(
      self,
      name: str,
      check: RevisionCheck = RevisionCheck.CheckRevision,
  ) -> Tuple[Optional[QQmlPropertyData], bool]:
    """
    Calls Qt's 'const QQmlPropertyData *QQmlPropertyResolver::signal(const
    QString &name, bool *notInRevision, RevisionCheck check) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertyresolver.html#signal

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    check : RevisionCheck
      Passed on as its number. May be left out, as in Qt: it is then
      RevisionCheck.CheckRevision.

    Returns
    -------

    Tuple[Optional[QQmlPropertyData], bool]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object. Then what Qt left in 'notInRevision'.
    """
    #  const QQmlPropertyData *QQmlPropertyResolver::signal(const QString
    #      &name, bool *notInRevision, RevisionCheck check) const
    notInRevision = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZNK20QQmlPropertyResolver6signalERK7QStringPbNS_13RevisionC'
        'heckE',
        name, ctypes.addressof(notInRevision), check.value,
    )
    from . import QQmlPropertyData
    given = QQmlPropertyData._cuteAt(address)
    return given, notInRevision.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cache.SET
  def _setCache(self, value: QQmlPropertyCache.ConstPtr) -> None:
    """
    Writes Qt's data member 'QQmlPropertyCache::ConstPtr
    QQmlPropertyResolver::cache'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlPropertyCache.ConstPtr):
      raise TypeException('cache', value, QQmlPropertyCache.ConstPtr)
    #  writes the data member QQmlPropertyCache::ConstPtr
    #      QQmlPropertyResolver::cache
    self.uglySide.call(
        'ritual_set_20QQmlPropertyResolver5cache', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlPropertyResolver:
    """
    Gives a new QQmlPropertyResolver made by Qt's copy constructor: a C++
    QQmlPropertyResolver of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlPropertyResolver(self)

  def __deepcopy__(self, memo: dict) -> QQmlPropertyResolver:
    """As '__copy__': C++ copies a QQmlPropertyResolver whole."""
    return QQmlPropertyResolver(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlPropertyCache.ConstPtr)
  def __init__(self, cache: QQmlPropertyCache.ConstPtr) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPropertyResolver::QQmlPropertyResolver(const
    QQmlPropertyCache::ConstPtr &cache)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyresolver.html#QQmlPropertyResolver

    Parameters
    ----------

    cache : QQmlPropertyCache.ConstPtr
      Passed on as a value: Qt reads the C++ QQmlPropertyCache::ConstPtr,
      which stays Python's own.
    """
    #  QQmlPropertyResolver::QQmlPropertyResolver(const
    #      QQmlPropertyCache::ConstPtr &cache)
    self._noteCreation(QQmlPropertyResolver, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN20QQmlPropertyResolverC1ERKN17QQmlPropertyCache8ConstPtrE',
        self._valueOf(cache),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlPropertyResolver) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPropertyResolver::QQmlPropertyResolver(const QQmlPropertyResolver
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyresolver.html#QQmlPropertyResolver

    Parameters
    ----------

    other : QQmlPropertyResolver
      Passed on as a value: Qt reads the C++ QQmlPropertyResolver, which
      stays Python's own.
    """
    #  QQmlPropertyResolver::QQmlPropertyResolver(const QQmlPropertyResolver
    #      &other)
    self._noteCreation(QQmlPropertyResolver, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlPropertyResolverC1ERKS_',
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
