"""
QQuickGroupGoalAffector binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickgroupgoal_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickGroupGoalAffector to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtQuick import QQuickItem
from . import QQuickParticleAffector

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QQuickParticleData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickParticleData = WAIT['QQuickParticleData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickGroupGoalAffector(QQuickParticleAffector):
  """
  The cute side of Qt's QQuickGroupGoalAffector: a plain Python object
  standing in front of one C++ QQuickGroupGoalAffector.

  It is built on the cute 'QQuickParticleAffector', as Qt's
  QQuickGroupGoalAffector is built on Qt's QQuickParticleAffector, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickGroupGoalAffector that has a ritual and that
  Python can call so far, 9 names in all: 'metaObject', 'tr', 'goalState',
  'jump', 'affectParticle', 'goalStateChanged', 'jumpChanged',
  'setGoalState', 'setJump'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickGroupGoalAffector that Python
  can read are attributes, 2 in all: 'm_goalState', 'm_jump'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickGroupGoalAffector::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickGroupGoalAffector::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickGroupGoalAffector is created at the first use, not by
    'QQuickGroupGoalAffector(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickGroupGoalAffector.
  - Qt tells when it has removed the C++ QQuickGroupGoalAffector. Every call
    on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QQuickGroupGoalAffector::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgroupgoalaffector.html#tr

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
    #  QString QQuickGroupGoalAffector::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN23QQuickGroupGoalAffector2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickGroupGoalAffector'
  #  The signals Qt declares in QQuickGroupGoalAffector, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('goalStateChanged', 'jumpChanged')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickGroupGoalAffector, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_goalState = Field()
  m_jump = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_goalState.GET
  def _getM_goalState(self) -> str:
    """
    Reads Qt's data member 'QString QQuickGroupGoalAffector::m_goalState'.
    """
    #  reads the data member QString QQuickGroupGoalAffector::m_goalState
    return self.uglySide.call(
        'ritual_get_23QQuickGroupGoalAffector11m_goalState',
    )

  @m_jump.GET
  def _getM_jump(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickGroupGoalAffector::m_jump'.
    """
    #  reads the data member bool QQuickGroupGoalAffector::m_jump
    return self.uglySide.call('ritual_get_23QQuickGroupGoalAffector6m_jump')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickGroupGoalAffector::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgroupgoalaffector.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickGroupGoalAffector::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuickGroupGoalAffector10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def goalState(self) -> str:
    """
    Calls Qt's 'QString QQuickGroupGoalAffector::goalState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgroupgoalaffector.html#goalState

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickGroupGoalAffector::goalState() const
    return self.uglySide.call(
        'ritual_ZNK23QQuickGroupGoalAffector9goalStateEv',
    )

  def jump(self) -> bool:
    """
    Calls Qt's 'bool QQuickGroupGoalAffector::jump() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickgroupgoalaffector.html#jump
    """
    #  bool QQuickGroupGoalAffector::jump() const
    return self.uglySide.call('ritual_ZNK23QQuickGroupGoalAffector4jumpEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_goalState.SET
  def _setM_goalState(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickGroupGoalAffector::m_goalState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_goalState', value, str)
    #  writes the data member QString QQuickGroupGoalAffector::m_goalState
    self.uglySide.call(
        'ritual_set_23QQuickGroupGoalAffector11m_goalState', value,
    )

  @m_jump.SET
  def _setM_jump(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickGroupGoalAffector::m_jump'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_jump', value, bool)
    #  writes the data member bool QQuickGroupGoalAffector::m_jump
    self.uglySide.call('ritual_set_23QQuickGroupGoalAffector6m_jump', value)

  @overload(str)
  def setGoalState(self, arg: str) -> None:
    """
    Calls Qt's 'void QQuickGroupGoalAffector::setGoalState(const QString
    &arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgroupgoalaffector.html#setGoalState

    Parameters
    ----------

    arg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickGroupGoalAffector::setGoalState(const QString &arg)
    self.uglySide.call(
        'ritual_ZN23QQuickGroupGoalAffector12setGoalStateERK7QString', arg,
    )

  @overload(bool)
  def setJump(self, arg: bool) -> None:
    """
    Calls Qt's 'void QQuickGroupGoalAffector::setJump(bool arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgroupgoalaffector.html#setJump

    Parameters
    ----------

    arg : bool
      Passed on as it is.
    """
    #  void QQuickGroupGoalAffector::setJump(bool arg)
    self.uglySide.call('ritual_ZN23QQuickGroupGoalAffector7setJumpEb', arg)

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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickGroupGoalAffector::QQuickGroupGoalAffector(QQuickItem *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgroupgoalaffector.html

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickGroupGoalAffector::QQuickGroupGoalAffector(QQuickItem *parent)
    self._noteCreation(QQuickGroupGoalAffector, lambda: Rituals.callFrom(
        'QtQuickParticles',
        'ritual_ZN23QQuickGroupGoalAffectorC1EP10QQuickItem',
        self._addressOf(parent),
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

  @overload(QQuickParticleData, float)
  @overload(NoneType, float)
  def affectParticle(
      self,
      d: Optional[QQuickParticleData],
      dt: float,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickGroupGoalAffector::affectParticle(QQuickParticleData *d, qreal
    dt)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgroupgoalaffector.html#affectParticle

    Parameters
    ----------

    d : Optional[QQuickParticleData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dt : float
      Passed on as it is.
    """
    #  bool QQuickGroupGoalAffector::affectParticle(QQuickParticleData *d,
    #      qreal dt)
    ritual = (
        'ritual_ZN23QQuickGroupGoalAffector14affectParticleEP18QQuickPartic'
        'leDatad')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QQuickGroupGoalAffector14affectParticleEP18QQuick'
          'ParticleDatad')
    return self.uglySide.call(ritual, self._addressOf(d), dt)

  @overload(str)
  def goalStateChanged(self, arg: str) -> None:
    """
    Calls Qt's 'void QQuickGroupGoalAffector::goalStateChanged(const QString
    &arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgroupgoalaffector.html#goalStateChanged

    Parameters
    ----------

    arg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickGroupGoalAffector::goalStateChanged(const QString &arg)
    self.uglySide.call(
        'ritual_ZN23QQuickGroupGoalAffector16goalStateChangedERK7QString',
        arg,
    )

  @overload(bool)
  def jumpChanged(self, arg: bool) -> None:
    """
    Calls Qt's 'void QQuickGroupGoalAffector::jumpChanged(bool arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgroupgoalaffector.html#jumpChanged

    Parameters
    ----------

    arg : bool
      Passed on as it is.
    """
    #  void QQuickGroupGoalAffector::jumpChanged(bool arg)
    self.uglySide.call(
        'ritual_ZN23QQuickGroupGoalAffector11jumpChangedEb', arg,
    )
