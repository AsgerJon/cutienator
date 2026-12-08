"""
QHostInfoCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhostinfo_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QHostInfoCache to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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
  from typing import Tuple

  from . import QHostInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHostInfo = WAIT['QHostInfo']


class QHostInfoCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHostInfoCache: a plain Python object standing in
  front of one C++ QHostInfoCache.

  What exists
  -----------

  Every function of Qt's QHostInfoCache that has a ritual and that Python can
  call so far, 5 names in all: 'get', 'put', 'clear', 'isEnabled',
  'setEnabled'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QHostInfoCache that Python can read are attributes, 1
  in all: 'max_age'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QHostInfoCache is created at the first use, not by
    'QHostInfoCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHostInfoCache.
  """

  #  The classes Qt writes inside QHostInfoCache, each a class in here as in
  #  C++.

  class QHostInfoCacheElement(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHostInfoCache::QHostInfoCacheElement: a plain
    Python object standing in front of one C++
    QHostInfoCache::QHostInfoCacheElement.

    C++ hands a QHostInfoCache::QHostInfoCacheElement around as a copy, so
    every C++ QHostInfoCache::QHostInfoCacheElement behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QHostInfoCache::QHostInfoCacheElement yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QHostInfoCache::QHostInfoCacheElement that Python can read are
    attributes, 2 in all: 'info', 'age'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHostInfoCache::QHostInfoCacheElement::~QHostInfoCacheElement()':
      the destructor: Python removes its C++
      QHostInfoCache::QHostInfoCacheElement by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QHostInfoCache::QHostInfoCacheElement is created at the first
      use, not by 'QHostInfoCache::QHostInfoCacheElement(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHostInfoCache::QHostInfoCacheElement back gives a
      copy the ritual made for Python, in a new cute
      QHostInfoCache::QHostInfoCacheElement.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHostInfoCache::QHostInfoCacheElement'

    #  Qt's '~QHostInfoCache::QHostInfoCacheElement()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QHostInfoCache::QHostInfoCacheElement behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN14QHostInfoCache21QHostInfoCacheElementD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QHostInfoCache::QHostInfoCacheElement, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    info = Field()
    age = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @info.GET
    def _getInfo(self) -> QHostInfo:
      """
      Reads Qt's data member 'QHostInfo
      QHostInfoCache::QHostInfoCacheElement::info' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QHostInfoCache::QHostInfoCacheElement. It keeps this object alive while
      it is held.
      """
      #  reads the data member QHostInfo
      #      QHostInfoCache::QHostInfoCacheElement::info
      address = self.uglySide.call(
          'ritual_get_14QHostInfoCache21QHostInfoCacheElement4info',
      )
      from . import QHostInfo
      return QHostInfo._cuteInside(address, self)

    @age.GET
    def _getAge(self) -> QElapsedTimer:
      """
      Reads Qt's data member 'QElapsedTimer
      QHostInfoCache::QHostInfoCacheElement::age' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QHostInfoCache::QHostInfoCacheElement. It keeps this object alive while
      it is held.
      """
      #  reads the data member QElapsedTimer
      #      QHostInfoCache::QHostInfoCacheElement::age
      address = self.uglySide.call(
          'ritual_get_14QHostInfoCache21QHostInfoCacheElement3age',
      )
      from ..QtCore import QElapsedTimer
      return QElapsedTimer._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @info.SET
    def _setInfo(self, value: QHostInfo) -> None:
      """
      Writes Qt's data member 'QHostInfo
      QHostInfoCache::QHostInfoCacheElement::info'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QHostInfo
      if not isinstance(value, QHostInfo):
        raise TypeException('info', value, QHostInfo)
      #  writes the data member QHostInfo
      #      QHostInfoCache::QHostInfoCacheElement::info
      self.uglySide.call(
          'ritual_set_14QHostInfoCache21QHostInfoCacheElement4info',
          self._valueOf(value),
      )

    @age.SET
    def _setAge(self, value: QElapsedTimer) -> None:
      """
      Writes Qt's data member 'QElapsedTimer
      QHostInfoCache::QHostInfoCacheElement::age'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QElapsedTimer
      if not isinstance(value, QElapsedTimer):
        raise TypeException('age', value, QElapsedTimer)
      #  writes the data member QElapsedTimer
      #      QHostInfoCache::QHostInfoCacheElement::age
      self.uglySide.call(
          'ritual_set_14QHostInfoCache21QHostInfoCacheElement3age',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QHostInfoCacheElement:
      """
      Gives a new QHostInfoCache::QHostInfoCacheElement made by Qt's copy
      constructor: a C++ QHostInfoCache::QHostInfoCacheElement of its own,
      which Python owns, holding what this one holds.
      """
      return QHostInfoCache.QHostInfoCacheElement(self)

    def __deepcopy__(self, memo: dict) -> QHostInfoCacheElement:
      """As '__copy__': C++ copies a QHostInfoCache::QHostInfoCacheElement whole."""
      return QHostInfoCache.QHostInfoCacheElement(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QHostInfoCache::QHostInfoCacheElement::QHostInfoCacheElement()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhostinfocache-qhostinfocacheelement.html
      """
      #  QHostInfoCache::QHostInfoCacheElement::QHostInfoCacheElement()
      self._noteCreation(
          QHostInfoCache.QHostInfoCacheElement, lambda: Rituals.callFrom(
              'QtNetwork',
              'ritual_ZN14QHostInfoCache21QHostInfoCacheElementC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QHostInfoCache.QHostInfoCacheElement) -> None:
      """
      Notes what was given, for Qt's
      'QHostInfoCache::QHostInfoCacheElement::QHostInfoCacheElement(const
      QHostInfoCache::QHostInfoCacheElement &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhostinfocache-qhostinfocacheelement.html

      Parameters
      ----------

      other : QHostInfoCache.QHostInfoCacheElement
        Passed on as a value: Qt reads the C++
        QHostInfoCache::QHostInfoCacheElement, which stays Python's own.
      """
      #  QHostInfoCache::QHostInfoCacheElement::QHostInfoCacheElement(const
      #      QHostInfoCache::QHostInfoCacheElement &other)
      self._noteCreation(
          QHostInfoCache.QHostInfoCacheElement, lambda: Rituals.callFrom(
              'QtNetwork',
              'ritual_ZN14QHostInfoCache21QHostInfoCacheElementC1ERKS0_',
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
  __qt_class__ = 'QHostInfoCache'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHostInfoCache, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  max_age = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @max_age.GET
  def _getMax_age(self) -> int:
    """
    Reads Qt's data member 'int QHostInfoCache::max_age'.
    """
    #  reads the data member const int QHostInfoCache::max_age
    return self.uglySide.call('ritual_get_14QHostInfoCache7max_age')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setEnabled(self, e: bool) -> None:
    """
    Calls Qt's 'void QHostInfoCache::setEnabled(bool e)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfocache.html#setEnabled

    Parameters
    ----------

    e : bool
      Passed on as it is.
    """
    #  void QHostInfoCache::setEnabled(bool e)
    self.uglySide.call('ritual_ZN14QHostInfoCache10setEnabledEb', e)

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
    Notes what was given, for Qt's 'QHostInfoCache::QHostInfoCache()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfocache.html#QHostInfoCache
    """
    #  QHostInfoCache::QHostInfoCache()
    self._noteCreation(QHostInfoCache, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN14QHostInfoCacheC1Ev',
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

  @overload(str)
  def get(self, name: str) -> Tuple[QHostInfo, bool]:
    """
    Calls Qt's 'QHostInfo QHostInfoCache::get(const QString &name, bool
    *valid)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfocache.html#get

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[QHostInfo, bool]
      A new cute QHostInfo around the copy Qt gave back. Python owns it. Then
      what Qt left in 'valid'.
    """
    #  QHostInfo QHostInfoCache::get(const QString &name, bool *valid)
    valid = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZN14QHostInfoCache3getERK7QStringPb',
        name, ctypes.addressof(valid),
    )
    from . import QHostInfo
    given = QHostInfo._cuteOwning(address)
    return given, valid.value

  @overload(str, QHostInfo)
  def put(self, name: str, info: QHostInfo) -> None:
    """
    Calls Qt's 'void QHostInfoCache::put(const QString &name, const QHostInfo
    &info)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfocache.html#put

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    info : QHostInfo
      Passed on as a value: Qt reads the C++ QHostInfo, which stays Python's
      own.
    """
    #  void QHostInfoCache::put(const QString &name, const QHostInfo &info)
    self.uglySide.call(
        'ritual_ZN14QHostInfoCache3putERK7QStringRK9QHostInfo',
        name, self._valueOf(info),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QHostInfoCache::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfocache.html#clear
    """
    #  void QHostInfoCache::clear()
    self.uglySide.call('ritual_ZN14QHostInfoCache5clearEv')

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QHostInfoCache::isEnabled()'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfocache.html#isEnabled
    """
    #  bool QHostInfoCache::isEnabled()
    return self.uglySide.call('ritual_ZN14QHostInfoCache9isEnabledEv')
