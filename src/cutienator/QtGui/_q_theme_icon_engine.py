"""
QThemeIconEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qiconloader_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QThemeIconEngine to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QIconEngine, QProxyIconEngine

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QDataStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']


class QThemeIconEngine(QProxyIconEngine):
  """
  The cute side of Qt's QThemeIconEngine: a plain Python object standing in
  front of one C++ QThemeIconEngine.

  It is built on the cute 'QProxyIconEngine', as Qt's QThemeIconEngine is
  built on Qt's QProxyIconEngine, and has everything that class has.

  C++ hands a QThemeIconEngine around as a copy, so every C++
  QThemeIconEngine behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QThemeIconEngine that has a ritual and that Python
  can call so far, 5 names in all: 'clone', 'read', 'write', 'proxiedEngine',
  'key'. None can be made from Python: one comes out of a function of another
  class that gives one back. The data members of Qt's QThemeIconEngine that
  Python can read are attributes, 2 in all: 'm_iconName', 'm_themeKey'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QThemeIconEngine::~QThemeIconEngine()': the destructor: Python
    removes its C++ QThemeIconEngine by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 leans on 'QThemeIconEngine.

  What to expect
  --------------

  - The C++ QThemeIconEngine is created at the first use, not by
    'QThemeIconEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QThemeIconEngine back gives a copy the ritual made
    for Python, in a new cute QThemeIconEngine.
  - Each name of Qt's QThemeIconEngine that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QThemeIconEngine'

  #  Qt's '~QThemeIconEngine()'. Naming it makes this a value class: Python
  #  owns every C++ QThemeIconEngine behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QThemeIconEngineD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QThemeIconEngine, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_iconName = Field()
  m_themeKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_iconName.GET
  def _getM_iconName(self) -> str:
    """
    Reads Qt's data member 'QString QThemeIconEngine::m_iconName'.
    """
    #  reads the data member QString QThemeIconEngine::m_iconName
    return self.uglySide.call('ritual_get_16QThemeIconEngine10m_iconName')

  @m_themeKey.GET
  def _getM_themeKey(self) -> int:
    """
    Reads Qt's data member 'uint QThemeIconEngine::m_themeKey'.
    """
    #  reads the data member uint QThemeIconEngine::m_themeKey
    return self.uglySide.call('ritual_get_16QThemeIconEngine10m_themeKey')

  def clone(self) -> Optional[QIconEngine]:
    """
    Calls Qt's 'QIconEngine *QThemeIconEngine::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qthemeiconengine.html#clone

    Returns
    -------

    Optional[QIconEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIconEngine *QThemeIconEngine::clone() const
    address = self.uglySide.call('ritual_ZNK16QThemeIconEngine5cloneEv')
    return QIconEngine._cuteAt(address)

  @overload(QDataStream)
  def write(self, out: QDataStream) -> bool:
    """
    Calls Qt's 'bool QThemeIconEngine::write(QDataStream &out) const'.

    Qt's own words: https://doc.qt.io/qt-6/qthemeiconengine.html#write

    Parameters
    ----------

    out : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QThemeIconEngine::write(QDataStream &out) const
    ritual = 'ritual_ZNK16QThemeIconEngine5writeER11QDataStream'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QThemeIconEngine5writeER11QDataStream'
    return self.uglySide.call(ritual, self._addressOf(out))

  def proxiedEngine(self) -> Optional[QIconEngine]:
    """
    Calls Qt's 'QIconEngine *QThemeIconEngine::proxiedEngine() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qthemeiconengine.html#proxiedEngine

    Returns
    -------

    Optional[QIconEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIconEngine *QThemeIconEngine::proxiedEngine() const
    address = self.uglySide.call(
        'ritual_ZNK16QThemeIconEngine13proxiedEngineEv',
    )
    return QIconEngine._cuteAt(address)

  def key(self) -> str:
    """
    Calls Qt's 'QString QThemeIconEngine::key() const'.

    Qt's own words: https://doc.qt.io/qt-6/qthemeiconengine.html#key

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QThemeIconEngine::key() const
    ritual = 'ritual_ZNK16QThemeIconEngine3keyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QThemeIconEngine3keyEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_iconName.SET
  def _setM_iconName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QThemeIconEngine::m_iconName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_iconName', value, str)
    #  writes the data member QString QThemeIconEngine::m_iconName
    self.uglySide.call('ritual_set_16QThemeIconEngine10m_iconName', value)

  @m_themeKey.SET
  def _setM_themeKey(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QThemeIconEngine::m_themeKey'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_themeKey', value, int)
    #  writes the data member uint QThemeIconEngine::m_themeKey
    self.uglySide.call('ritual_set_16QThemeIconEngine10m_themeKey', value)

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
    - Qt's 'QThemeIconEngine::QThemeIconEngine(const QString &iconName)':
      leans on 'QThemeIconEngine::proxiedEngine() const', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    - Qt's 'QThemeIconEngine::QThemeIconEngine(const QThemeIconEngine
      &other)': leans on 'QThemeIconEngine::proxiedEngine() const', which
      Qt's source does not mark for use from outside Qt and has no code for
      that could be taken.
    """
    raise NotImplementedError(
        "'QThemeIconEngine.__init__' has no cute function yet. Qt's "
        "'QThemeIconEngine::QThemeIconEngine(const QString &iconName)': "
        "leans on 'QThemeIconEngine::proxiedEngine() const', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken. Qt's "
        "'QThemeIconEngine::QThemeIconEngine(const QThemeIconEngine "
        "&other)': leans on 'QThemeIconEngine::proxiedEngine() const', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  @overload(QDataStream)
  def read(self, in_: QDataStream) -> bool:
    """
    Calls Qt's 'bool QThemeIconEngine::read(QDataStream &in)'.

    Qt's own words: https://doc.qt.io/qt-6/qthemeiconengine.html#read

    Parameters
    ----------

    in_ : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QThemeIconEngine::read(QDataStream &in)
    ritual = 'ritual_ZN16QThemeIconEngine4readER11QDataStream'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QThemeIconEngine4readER11QDataStream'
    return self.uglySide.call(ritual, self._addressOf(in_))
