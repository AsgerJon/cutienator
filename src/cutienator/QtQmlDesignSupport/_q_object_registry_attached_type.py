"""
QObjectRegistryAttachedType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlDesignSupport/6.12.0/QtQmlDesignSupport/private/qobjectregistry_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QObjectRegistryAttachedType to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum
from ..occult import Rituals
from ..QtCore import QObject
from ..QtQml import QQmlParserStatus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QObjectRegistryAttachedType(QObject, QQmlParserStatus):
  """
  The cute side of Qt's QObjectRegistryAttachedType: a plain Python object
  standing in front of one C++ QObjectRegistryAttachedType.

  It is built on the cute 'QObject', as Qt's QObjectRegistryAttachedType is
  built on Qt's QObject, and has everything that class has. It is built on
  the cute 'QQmlParserStatus' as well, as Qt's QObjectRegistryAttachedType is
  built on Qt's QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QObjectRegistryAttachedType that has a ritual and
  that Python can call so far, 7 names in all: 'metaObject', 'tr', 'key',
  'setKey', 'classBegin', 'componentComplete', 'keyChanged'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QObjectRegistryAttachedType that Python can read are attributes, 3 in all:
  'm_key', 'm_qmlSetupInProgress', 'm_registry'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QObjectRegistryAttachedType::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QObjectRegistryAttachedType::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QObjectRegistryAttachedType::qt_qmlMarker_anonymous()': one of
    Qt's own inner workings.
  - Qt's 'QObjectRegistryAttachedType::~QObjectRegistryAttachedType()': the
    destructor: Python never removes a C++ QObjectRegistryAttachedType.
  - Qt's 'writes the data member QPointer<QObjectRegistrySingleton>
    QObjectRegistryAttachedType::m_registry': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QObjectRegistryAttachedType is created at the first use, not by
    'QObjectRegistryAttachedType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QObjectRegistryAttachedType.
  - Qt tells when it has removed the C++ QObjectRegistryAttachedType. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QObjectRegistryAttachedType, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QObjectRegistryAttachedType::QmlIsAnonymous' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    yes = Kee[int](1)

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
    Calls Qt's 'QString QObjectRegistryAttachedType::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistryattachedtype.html#tr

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
    #  QString QObjectRegistryAttachedType::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN27QObjectRegistryAttachedType2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QObjectRegistryAttachedType'
  #  The signals Qt declares in QObjectRegistryAttachedType, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('keyChanged',)

  #  Qt's QObjectRegistryAttachedType is built on more than one class. The
  #  part of a C++ QObjectRegistryAttachedType that belongs to a class after
  #  the first begins somewhere inside the object, and the ritual named for
  #  that class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus':
          'ritual_cast_QObjectRegistryAttachedType_QQmlParserStatus',
  }

  #  What C++ makes a QObjectRegistryAttachedType of, unasked, where a
  #  QObjectRegistryAttachedType is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QObjectRegistryAttachedType is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QObjectRegistryAttachedType Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QObjectRegistryAttachedType'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QObjectRegistryAttachedType, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_key = Field()
  m_qmlSetupInProgress = Field()
  m_registry = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_key.GET
  def _getM_key(self) -> str:
    """
    Reads Qt's data member 'QString QObjectRegistryAttachedType::m_key'.
    """
    #  reads the data member QString QObjectRegistryAttachedType::m_key
    return self.uglySide.call(
        'ritual_get_27QObjectRegistryAttachedType5m_key',
    )

  @m_qmlSetupInProgress.GET
  def _getM_qmlSetupInProgress(self) -> bool:
    """
    Reads Qt's data member 'bool
    QObjectRegistryAttachedType::m_qmlSetupInProgress'.
    """
    #  reads the data member bool
    #      QObjectRegistryAttachedType::m_qmlSetupInProgress
    return self.uglySide.call(
        'ritual_get_27QObjectRegistryAttachedType20m_qmlSetupInProgress',
    )

  @m_registry.GET
  def _getM_registry(self) -> Optional[QObjectRegistrySingleton]:
    """
    Reads Qt's data member 'QPointer<QObjectRegistrySingleton>
    QObjectRegistryAttachedType::m_registry'.
    """
    #  reads the data member QPointer<QObjectRegistrySingleton>
    #      QObjectRegistryAttachedType::m_registry
    address = self.uglySide.call(
        'ritual_get_27QObjectRegistryAttachedType10m_registry',
    )
    from . import QObjectRegistrySingleton
    return QObjectRegistrySingleton._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QObjectRegistryAttachedType::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistryattachedtype.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QObjectRegistryAttachedType::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK27QObjectRegistryAttachedType10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def key(self) -> str:
    """
    Calls Qt's 'QString QObjectRegistryAttachedType::key() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistryattachedtype.html#key

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QObjectRegistryAttachedType::key() const
    return self.uglySide.call(
        'ritual_ZNK27QObjectRegistryAttachedType3keyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_key.SET
  def _setM_key(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QObjectRegistryAttachedType::m_key'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_key', value, str)
    #  writes the data member QString QObjectRegistryAttachedType::m_key
    self.uglySide.call(
        'ritual_set_27QObjectRegistryAttachedType5m_key', value,
    )

  @m_qmlSetupInProgress.SET
  def _setM_qmlSetupInProgress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QObjectRegistryAttachedType::m_qmlSetupInProgress'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_qmlSetupInProgress', value, bool)
    #  writes the data member bool
    #      QObjectRegistryAttachedType::m_qmlSetupInProgress
    self.uglySide.call(
        'ritual_set_27QObjectRegistryAttachedType20m_qmlSetupInProgress',
        value,
    )

  @overload(str)
  def setKey(self, key: str) -> None:
    """
    Calls Qt's 'void QObjectRegistryAttachedType::setKey(const QString
    &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistryattachedtype.html#setKey

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QObjectRegistryAttachedType::setKey(const QString &key)
    self.uglySide.call(
        'ritual_ZN27QObjectRegistryAttachedType6setKeyERK7QString', key,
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
    Notes what was given, for Qt's
    'QObjectRegistryAttachedType::QObjectRegistryAttachedType(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistryattachedtype.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QObjectRegistryAttachedType::QObjectRegistryAttachedType(QObject
    #      *parent)
    self._noteCreation(QObjectRegistryAttachedType, lambda: Rituals.callFrom(
        'QtQmlDesignSupport',
        'ritual_ZN27QObjectRegistryAttachedTypeC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QObjectRegistryAttachedType::classBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistryattachedtype.html#classBegin
    """
    #  void QObjectRegistryAttachedType::classBegin()
    ritual = 'ritual_ZN27QObjectRegistryAttachedType10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QObjectRegistryAttachedType10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QObjectRegistryAttachedType::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistryattachedtype.html#componentComplete
    """
    #  void QObjectRegistryAttachedType::componentComplete()
    ritual = 'ritual_ZN27QObjectRegistryAttachedType17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QObjectRegistryAttachedType17componentCompleteEv')
    self.uglySide.call(ritual)

  def keyChanged(self) -> None:
    """
    Calls Qt's 'void QObjectRegistryAttachedType::keyChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectregistryattachedtype.html#keyChanged
    """
    #  void QObjectRegistryAttachedType::keyChanged()
    self.uglySide.call(
        'ritual_ZN27QObjectRegistryAttachedType10keyChangedEv',
    )
