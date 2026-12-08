"""
QQuick3DParticleEmitBurst binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticleemitburst_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleEmitBurst to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QList, QObject
from ..QtQml import QQmlParserStatus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DParticleEmitBurst(QObject, QQmlParserStatus):
  """
  The cute side of Qt's QQuick3DParticleEmitBurst: a plain Python object
  standing in front of one C++ QQuick3DParticleEmitBurst.

  It is built on the cute 'QObject', as Qt's QQuick3DParticleEmitBurst is
  built on Qt's QObject, and has everything that class has. It is built on
  the cute 'QQmlParserStatus' as well, as Qt's QQuick3DParticleEmitBurst is
  built on Qt's QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DParticleEmitBurst that has a ritual and that
  Python can call so far, 13 names in all: 'metaObject', 'tr', 'time',
  'amount', 'duration', 'setTime', 'setAmount', 'setDuration', 'timeChanged',
  'amountChanged', 'durationChanged', 'componentComplete', 'classBegin'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuick3DParticleEmitBurst that Python can read are attributes, 4 in all:
  'm_parentEmitter', 'm_time', 'm_amount', 'm_duration'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DParticleEmitBurst::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuick3DParticleEmitBurst::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DParticleEmitBurst::~QQuick3DParticleEmitBurst()': the
    destructor: Python never removes a C++ QQuick3DParticleEmitBurst.

  What has no ritual
  ------------------

  2 of the 19 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DParticleEmitBurst is created at the first use, not by
    'QQuick3DParticleEmitBurst(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DParticleEmitBurst.
  - Qt tells when it has removed the C++ QQuick3DParticleEmitBurst. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QQuick3DParticleEmitBurst::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticleemitburst.html#tr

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
    #  QString QQuick3DParticleEmitBurst::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN25QQuick3DParticleEmitBurst2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleEmitBurst'
  #  The signals Qt declares in QQuick3DParticleEmitBurst, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('timeChanged', 'amountChanged', 'durationChanged')

  #  Qt's QQuick3DParticleEmitBurst is built on more than one class. The part
  #  of a C++ QQuick3DParticleEmitBurst that belongs to a class after the
  #  first begins somewhere inside the object, and the ritual named for that
  #  class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus':
          'ritual_cast_QQuick3DParticleEmitBurst_QQmlParserStatus',
  }

  #  What C++ makes a QQuick3DParticleEmitBurst of, unasked, where a
  #  QQuick3DParticleEmitBurst is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQuick3DParticleEmitBurst is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQuick3DParticleEmitBurst Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DParticleEmitBurst'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleEmitBurst, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_parentEmitter = Field()
  m_time = Field()
  m_amount = Field()
  m_duration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parentEmitter.GET
  def _getM_parentEmitter(self) -> Optional[QQuick3DParticleEmitter]:
    """
    Reads Qt's data member 'QQuick3DParticleEmitter *
    QQuick3DParticleEmitBurst::m_parentEmitter'.
    """
    #  reads the data member QQuick3DParticleEmitter *
    #      QQuick3DParticleEmitBurst::m_parentEmitter
    address = self.uglySide.call(
        'ritual_get_25QQuick3DParticleEmitBurst15m_parentEmitter',
    )
    from . import QQuick3DParticleEmitter
    return QQuick3DParticleEmitter._cuteAt(address)

  @m_time.GET
  def _getM_time(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleEmitBurst::m_time'.
    """
    #  reads the data member int QQuick3DParticleEmitBurst::m_time
    return self.uglySide.call(
        'ritual_get_25QQuick3DParticleEmitBurst6m_time',
    )

  @m_amount.GET
  def _getM_amount(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleEmitBurst::m_amount'.
    """
    #  reads the data member int QQuick3DParticleEmitBurst::m_amount
    return self.uglySide.call(
        'ritual_get_25QQuick3DParticleEmitBurst8m_amount',
    )

  @m_duration.GET
  def _getM_duration(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleEmitBurst::m_duration'.
    """
    #  reads the data member int QQuick3DParticleEmitBurst::m_duration
    return self.uglySide.call(
        'ritual_get_25QQuick3DParticleEmitBurst10m_duration',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DParticleEmitBurst::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburst.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DParticleEmitBurst::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuick3DParticleEmitBurst10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def time(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleEmitBurst::time() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburst.html#time
    """
    #  int QQuick3DParticleEmitBurst::time() const
    return self.uglySide.call('ritual_ZNK25QQuick3DParticleEmitBurst4timeEv')

  def amount(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleEmitBurst::amount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburst.html#amount
    """
    #  int QQuick3DParticleEmitBurst::amount() const
    return self.uglySide.call(
        'ritual_ZNK25QQuick3DParticleEmitBurst6amountEv',
    )

  def duration(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleEmitBurst::duration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburst.html#duration
    """
    #  int QQuick3DParticleEmitBurst::duration() const
    return self.uglySide.call(
        'ritual_ZNK25QQuick3DParticleEmitBurst8durationEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parentEmitter.SET
  def _setM_parentEmitter(self, value: QQuick3DParticleEmitter) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleEmitter *
    QQuick3DParticleEmitBurst::m_parentEmitter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DParticleEmitter
    if not isinstance(value, (QQuick3DParticleEmitter, NoneType)):
      raise TypeException(
          'm_parentEmitter', value, QQuick3DParticleEmitter, NoneType)
    #  writes the data member QQuick3DParticleEmitter *
    #      QQuick3DParticleEmitBurst::m_parentEmitter
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleEmitBurst15m_parentEmitter',
        self._addressOf(value),
    )

  @m_time.SET
  def _setM_time(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleEmitBurst::m_time'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_time', value, int)
    #  writes the data member int QQuick3DParticleEmitBurst::m_time
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleEmitBurst6m_time', value,
    )

  @m_amount.SET
  def _setM_amount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleEmitBurst::m_amount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_amount', value, int)
    #  writes the data member int QQuick3DParticleEmitBurst::m_amount
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleEmitBurst8m_amount', value,
    )

  @m_duration.SET
  def _setM_duration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleEmitBurst::m_duration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_duration', value, int)
    #  writes the data member int QQuick3DParticleEmitBurst::m_duration
    self.uglySide.call(
        'ritual_set_25QQuick3DParticleEmitBurst10m_duration', value,
    )

  @overload(int)
  def setTime(self, time: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitBurst::setTime(int time)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburst.html#setTime

    Parameters
    ----------

    time : int
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitBurst::setTime(int time)
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleEmitBurst7setTimeEi', time,
    )

  @overload(int)
  def setAmount(self, amount: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitBurst::setAmount(int amount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburst.html#setAmount

    Parameters
    ----------

    amount : int
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitBurst::setAmount(int amount)
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleEmitBurst9setAmountEi', amount,
    )

  @overload(int)
  def setDuration(self, duration: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitBurst::setDuration(int duration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburst.html#setDuration

    Parameters
    ----------

    duration : int
      Passed on as it is.
    """
    #  void QQuick3DParticleEmitBurst::setDuration(int duration)
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleEmitBurst11setDurationEi', duration,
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
    'QQuick3DParticleEmitBurst::QQuick3DParticleEmitBurst(QObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburst.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DParticleEmitBurst::QQuick3DParticleEmitBurst(QObject *parent)
    self._noteCreation(QQuick3DParticleEmitBurst, lambda: Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN25QQuick3DParticleEmitBurstC1EP7QObject',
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

  def timeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitBurst::timeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburst.html#timeChanged
    """
    #  void QQuick3DParticleEmitBurst::timeChanged()
    self.uglySide.call('ritual_ZN25QQuick3DParticleEmitBurst11timeChangedEv')

  def amountChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitBurst::amountChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburst.html#amountChanged
    """
    #  void QQuick3DParticleEmitBurst::amountChanged()
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleEmitBurst13amountChangedEv',
    )

  def durationChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitBurst::durationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburst.html#durationChanged
    """
    #  void QQuick3DParticleEmitBurst::durationChanged()
    self.uglySide.call(
        'ritual_ZN25QQuick3DParticleEmitBurst15durationChangedEv',
    )

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitBurst::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburst.html#componentComplete
    """
    #  void QQuick3DParticleEmitBurst::componentComplete()
    ritual = 'ritual_ZN25QQuick3DParticleEmitBurst17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQuick3DParticleEmitBurst17componentCompleteEv')
    self.uglySide.call(ritual)

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleEmitBurst::classBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburst.html#classBegin
    """
    #  void QQuick3DParticleEmitBurst::classBegin()
    ritual = 'ritual_ZN25QQuick3DParticleEmitBurst10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QQuick3DParticleEmitBurst10classBeginEv'
    self.uglySide.call(ritual)


#  Qt's 'QList<QQuick3DParticleEmitBurst *>': the list of
#  QQuick3DParticleEmitBurst, which 'QList[QQuick3DParticleEmitBurst]' gives.
#  It is made here, so that there is one as soon as there can be a
#  QQuick3DParticleEmitBurst.
QList.createSpecialization(
    QQuick3DParticleEmitBurst, 'address',
    make='ritual_list_make_QQuick3DParticleEmitBurst_ptr',
    add='ritual_list_add_QQuick3DParticleEmitBurst_ptr',
    size='ritual_list_size_QQuick3DParticleEmitBurst_ptr',
    at='ritual_list_at_QQuick3DParticleEmitBurst_ptr',
    drop='ritual_list_drop_QQuick3DParticleEmitBurst_ptr',
)
