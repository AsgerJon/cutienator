"""
QQuick3DParticleAffector binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticleaffector_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleAffector to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QMetaObject
from ..QtQuick3D import QQuick3DNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQuick3DParticle, QQuick3DParticleData
  from . import QQuick3DParticleDataCurrent, QQuick3DParticleSystem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DParticle = WAIT['QQuick3DParticle']
  QQuick3DParticleData = WAIT['QQuick3DParticleData']
  QQuick3DParticleDataCurrent = WAIT['QQuick3DParticleDataCurrent']
  QQuick3DParticleSystem = WAIT['QQuick3DParticleSystem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DParticleAffector(QQuick3DNode):
  """
  The cute side of Qt's QQuick3DParticleAffector: a plain Python object
  standing in front of one C++ QQuick3DParticleAffector.

  It is built on the cute 'QQuick3DNode', as Qt's QQuick3DParticleAffector is
  built on Qt's QQuick3DNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DParticleAffector that has a ritual and that
  Python can call so far, 18 names in all: 'metaObject', 'tr', 'system',
  'enabled', 'appendParticle', 'particleCount', 'particle', 'clearParticles',
  'replaceParticle', 'removeLastParticle', 'setSystem', 'setEnabled',
  'update', 'systemChanged', 'enabledChanged', 'componentComplete',
  'prepareToAffect', 'affectParticle'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QQuick3DParticleAffector that
  Python can read are attributes, 5 in all: 'm_particles',
  'm_systemSharedParent', 'm_system', 'm_enabled', 'm_connections'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DParticleAffector::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuick3DParticleAffector::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuick3DParticleAffector::qt_qmlMarker_uncreatable()': one of
    Qt's own inner workings.
  - Qt's 'QQuick3DParticleAffector::~QQuick3DParticleAffector()': the
    destructor: Python never removes a C++ QQuick3DParticleAffector.
  - Qt's 'QQmlListProperty<QQuick3DParticle>
    QQuick3DParticleAffector::particles()': gives a type Python has no way to
    take yet.

  What has no ritual
  ------------------

  2 of the 32 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DParticleAffector is created at the first use, not by
    'QQuick3DParticleAffector(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DParticleAffector.
  - Qt tells when it has removed the C++ QQuick3DParticleAffector. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DParticleAffector that has no cute function yet,
    'particles', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  - Qt's QQuick3DParticleAffector has static functions beside functions of
    the object at 'appendParticle', 'particleCount', 'particle',
    'clearParticles', 'replaceParticle', 'removeLastParticle'. Through an
    object, as in C++, a call only a static function takes is handed to it,
    through the class.
  """

  #  The enums Qt writes inside QQuick3DParticleAffector, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQuick3DParticleAffector::QmlIsUncreatable' of Qt, with the 1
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
    Calls Qt's 'QString QQuick3DParticleAffector::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dparticleaffector.html#tr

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
    #  QString QQuick3DParticleAffector::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN24QQuick3DParticleAffector2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleAffector'
  #  The signals Qt declares in QQuick3DParticleAffector, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('update', 'systemChanged', 'enabledChanged')

  #  What C++ makes a QQuick3DParticleAffector of, unasked, where a
  #  QQuick3DParticleAffector is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQuick3DParticleAffector is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQuick3DNode',)

  #  A C++ QQuick3DParticleAffector Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DParticleAffector'

  #  The functions Qt calls itself that QQuick3DParticleAffector is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'prepareToAffect': (
          ('_ZN24QQuick3DParticleAffector15prepareToAffectEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'affectParticle': (
          ('_ZN24QQuick3DParticleAffector14affectParticleERK20QQuick3DParti'
           'cleDataP27QQuick3DParticleDataCurrentf',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value',
                'QtQuick3DParticles:QQuick3DParticleData'),
               ('address', 'address',
                'QtQuick3DParticles:QQuick3DParticleDataCurrent'),
               ('float', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleAffector, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_particles = Field()
  m_systemSharedParent = Field()
  m_system = Field()
  m_enabled = Field()
  m_connections = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_particles.GET
  def _getM_particles(self) -> QList[QQuick3DParticle]:
    """
    Reads Qt's data member 'QList<QQuick3DParticle *>
    QQuick3DParticleAffector::m_particles' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DParticleAffector. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DParticle *>
    #      QQuick3DParticleAffector::m_particles
    address = self.uglySide.call(
        'ritual_get_24QQuick3DParticleAffector11m_particles',
    )
    from . import QQuick3DParticle
    return QList[QQuick3DParticle]._cuteInside(address, self)

  @m_systemSharedParent.GET
  def _getM_systemSharedParent(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QQuick3DNode *
    QQuick3DParticleAffector::m_systemSharedParent'.
    """
    #  reads the data member QQuick3DNode *
    #      QQuick3DParticleAffector::m_systemSharedParent
    address = self.uglySide.call(
        'ritual_get_24QQuick3DParticleAffector20m_systemSharedParent',
    )
    return QQuick3DNode._cuteAt(address)

  @m_system.GET
  def _getM_system(self) -> Optional[QQuick3DParticleSystem]:
    """
    Reads Qt's data member 'QQuick3DParticleSystem *
    QQuick3DParticleAffector::m_system'.
    """
    #  reads the data member QQuick3DParticleSystem *
    #      QQuick3DParticleAffector::m_system
    address = self.uglySide.call(
        'ritual_get_24QQuick3DParticleAffector8m_system',
    )
    from . import QQuick3DParticleSystem
    return QQuick3DParticleSystem._cuteAt(address)

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleAffector::m_enabled'.
    """
    #  reads the data member bool QQuick3DParticleAffector::m_enabled
    return self.uglySide.call(
        'ritual_get_24QQuick3DParticleAffector9m_enabled',
    )

  @m_connections.GET
  def _getM_connections(
      self,
  ) -> QMap[QQuick3DParticle, QMetaObject.Connection]:
    """
    Reads Qt's data member 'QMap<QQuick3DParticle *, QMetaObject::Connection>
    QQuick3DParticleAffector::m_connections' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DParticleAffector. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<QQuick3DParticle *,
    #      QMetaObject::Connection> QQuick3DParticleAffector::m_connections
    address = self.uglySide.call(
        'ritual_get_24QQuick3DParticleAffector13m_connections',
    )
    return QMap[QQuick3DParticle, QMetaObject.Connection]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DParticleAffector::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DParticleAffector::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DParticleAffector10metaObjectEv',
    )
    return QMetaObject._cuteAt(address)

  def system(self) -> Optional[QQuick3DParticleSystem]:
    """
    Calls Qt's 'QQuick3DParticleSystem *QQuick3DParticleAffector::system()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#system

    Returns
    -------

    Optional[QQuick3DParticleSystem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DParticleSystem *QQuick3DParticleAffector::system() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DParticleAffector6systemEv',
    )
    from . import QQuick3DParticleSystem
    return QQuick3DParticleSystem._cuteAt(address)

  def enabled(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DParticleAffector::enabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#enabled
    """
    #  bool QQuick3DParticleAffector::enabled() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DParticleAffector7enabledEv',
    )

  @overload()
  def particleCount(self) -> int:
    """
    Calls Qt's 'qsizetype QQuick3DParticleAffector::particleCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#particleCount
    """
    #  qsizetype QQuick3DParticleAffector::particleCount() const
    return self.uglySide.call(
        'ritual_ZNK24QQuick3DParticleAffector13particleCountEv',
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def particleCount(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuick3DParticleAffector::particleCount(
    QQmlListProperty<QQuick3DParticle> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#particleCount

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DParticle>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuick3DParticleAffector::particleCount(
    #      QQmlListProperty<QQuick3DParticle> *a0)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN24QQuick3DParticleAffector13particleCountEP16QQmlListProp'
        'ertyI16QQuick3DParticleE',
        list,
    )

  @overload(int)
  @overload(NoneType)
  def particleCount(self, *args: object, **kwargs: object) -> int:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DParticleAffector.particleCount(...)', which calls Qt's 'static
    qsizetype QQuick3DParticleAffector::particleCount(
    QQmlListProperty<QQuick3DParticle> *a0)'.
    """
    return QQuick3DParticleAffector.particleCount(*args, **kwargs)

  @overload(int)
  def particle(self, index: int) -> Optional[QQuick3DParticle]:
    """
    Calls Qt's 'QQuick3DParticle
    *QQuick3DParticleAffector::particle(qsizetype a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#particle

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DParticle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DParticle *QQuick3DParticleAffector::particle(qsizetype a0)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK24QQuick3DParticleAffector8particleEx', index,
    )
    from . import QQuick3DParticle
    return QQuick3DParticle._cuteAt(address)

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def particle(list: Optional[int], i: int) -> Optional[QQuick3DParticle]:
    """
    Calls Qt's 'QQuick3DParticle
    *QQuick3DParticleAffector::particle(QQmlListProperty<QQuick3DParticle>
    *a0, qsizetype a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#particle

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DParticle>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DParticle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DParticle *QQuick3DParticleAffector::particle(
    #      QQmlListProperty<QQuick3DParticle> *a0, qsizetype a1)
    address = Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN24QQuick3DParticleAffector8particleEP16QQmlListPropertyI1'
        '6QQuick3DParticleEx',
        list, i,
    )
    from . import QQuick3DParticle
    return QQuick3DParticle._cuteAt(address)

  @overload(int, int)
  @overload(NoneType, int)
  def particle(
      self,
      *args: object,
      **kwargs: object,
  ) -> Optional[QQuick3DParticle]:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DParticleAffector.particle(...)', which calls Qt's 'static
    QQuick3DParticle
    *QQuick3DParticleAffector::particle(QQmlListProperty<QQuick3DParticle>
    *a0, qsizetype a1)'.
    """
    return QQuick3DParticleAffector.particle(*args, **kwargs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_particles.SET
  def _setM_particles(self, value: QList[QQuick3DParticle]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DParticle *>
    QQuick3DParticleAffector::m_particles'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DParticle
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DParticle](value)
    if not isinstance(value, QList[QQuick3DParticle]):
      raise TypeException('m_particles', value, QList[QQuick3DParticle])
    #  writes the data member QList<QQuick3DParticle *>
    #      QQuick3DParticleAffector::m_particles
    self.uglySide.call(
        'ritual_set_24QQuick3DParticleAffector11m_particles',
        self._valueOf(value),
    )

  @m_systemSharedParent.SET
  def _setM_systemSharedParent(self, value: QQuick3DNode) -> None:
    """
    Writes Qt's data member 'QQuick3DNode *
    QQuick3DParticleAffector::m_systemSharedParent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuick3DNode, NoneType)):
      raise TypeException(
          'm_systemSharedParent', value, QQuick3DNode, NoneType)
    #  writes the data member QQuick3DNode *
    #      QQuick3DParticleAffector::m_systemSharedParent
    self.uglySide.call(
        'ritual_set_24QQuick3DParticleAffector20m_systemSharedParent',
        self._addressOf(value),
    )

  @m_system.SET
  def _setM_system(self, value: QQuick3DParticleSystem) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleSystem *
    QQuick3DParticleAffector::m_system'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DParticleSystem
    if not isinstance(value, (QQuick3DParticleSystem, NoneType)):
      raise TypeException(
          'm_system', value, QQuick3DParticleSystem, NoneType)
    #  writes the data member QQuick3DParticleSystem *
    #      QQuick3DParticleAffector::m_system
    self.uglySide.call(
        'ritual_set_24QQuick3DParticleAffector8m_system',
        self._addressOf(value),
    )

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleAffector::m_enabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool QQuick3DParticleAffector::m_enabled
    self.uglySide.call(
        'ritual_set_24QQuick3DParticleAffector9m_enabled', value,
    )

  @m_connections.SET
  def _setM_connections(
      self,
      value: QMap[QQuick3DParticle, QMetaObject.Connection],
  ) -> None:
    """
    Writes Qt's data member 'QMap<QQuick3DParticle *,
    QMetaObject::Connection> QQuick3DParticleAffector::m_connections'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QMap[QQuick3DParticle, QMetaObject.Connection](value)
    if not isinstance(value, QMap[QQuick3DParticle, QMetaObject.Connection]):
      raise TypeException(
          'm_connections', value, QMap[QQuick3DParticle, QMetaObject.Connection])
    #  writes the data member QMap<QQuick3DParticle *,
    #      QMetaObject::Connection> QQuick3DParticleAffector::m_connections
    self.uglySide.call(
        'ritual_set_24QQuick3DParticleAffector13m_connections',
        self._valueOf(value),
    )

  @overload(QQuick3DParticleSystem)
  @overload(NoneType)
  def setSystem(self, system: Optional[QQuick3DParticleSystem]) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleAffector::setSystem(QQuick3DParticleSystem *system)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#setSystem

    Parameters
    ----------

    system : Optional[QQuick3DParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleAffector::setSystem(QQuick3DParticleSystem
    #      *system)
    self.uglySide.call(
        'ritual_ZN24QQuick3DParticleAffector9setSystemEP22QQuick3DParticleS'
        'ystem',
        self._addressOf(system),
    )

  @overload(bool)
  def setEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAffector::setEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#setEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuick3DParticleAffector::setEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN24QQuick3DParticleAffector10setEnabledEb', enabled,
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
  @overload(QQuick3DNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DNode] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleAffector::QQuick3DParticleAffector(QQuick3DNode
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html

    Parameters
    ----------

    parent : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DParticleAffector::QQuick3DParticleAffector(QQuick3DNode
    #      *parent)
    self._noteCreation(QQuick3DParticleAffector, lambda: Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN24QQuick3DParticleAffectorC1EP12QQuick3DNode',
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

  @overload(QQuick3DParticle)
  @overload(NoneType)
  def appendParticle(self, n: Optional[QQuick3DParticle]) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleAffector::appendParticle(QQuick3DParticle *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#appendParticle

    Parameters
    ----------

    n : Optional[QQuick3DParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleAffector::appendParticle(QQuick3DParticle *a0)
    self.uglySide.call(
        'ritual_ZN24QQuick3DParticleAffector14appendParticleEP16QQuick3DPar'
        'ticle',
        self._addressOf(n),
    )

  @staticmethod
  @overload(int, QQuick3DParticle)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DParticle)
  @overload(NoneType, NoneType)
  def appendParticle(
      list: Optional[int],
      p: Optional[QQuick3DParticle],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAffector::appendParticle(
    QQmlListProperty<QQuick3DParticle> *a0, QQuick3DParticle *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#appendParticle

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DParticle>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    p : Optional[QQuick3DParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleAffector::appendParticle(
    #      QQmlListProperty<QQuick3DParticle> *a0, QQuick3DParticle *a1)
    Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN24QQuick3DParticleAffector14appendParticleEP16QQmlListPro'
        'pertyI16QQuick3DParticleEPS1_',
        list, CuteMixin._addressOf(p),
    )

  @overload(int, QQuick3DParticle)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DParticle)
  @overload(NoneType, NoneType)
  def appendParticle(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DParticleAffector.appendParticle(...)', which calls Qt's 'static
    void QQuick3DParticleAffector::appendParticle(
    QQmlListProperty<QQuick3DParticle> *a0, QQuick3DParticle *a1)'.
    """
    return QQuick3DParticleAffector.appendParticle(*args, **kwargs)

  @overload()
  def clearParticles(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAffector::clearParticles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#clearParticles
    """
    #  void QQuick3DParticleAffector::clearParticles()
    self.uglySide.call(
        'ritual_ZN24QQuick3DParticleAffector14clearParticlesEv',
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def clearParticles(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAffector::clearParticles(
    QQmlListProperty<QQuick3DParticle> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#clearParticles

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DParticle>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuick3DParticleAffector::clearParticles(
    #      QQmlListProperty<QQuick3DParticle> *a0)
    Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN24QQuick3DParticleAffector14clearParticlesEP16QQmlListPro'
        'pertyI16QQuick3DParticleE',
        list,
    )

  @overload(int)
  @overload(NoneType)
  def clearParticles(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DParticleAffector.clearParticles(...)', which calls Qt's 'static
    void QQuick3DParticleAffector::clearParticles(
    QQmlListProperty<QQuick3DParticle> *a0)'.
    """
    return QQuick3DParticleAffector.clearParticles(*args, **kwargs)

  @overload(int, QQuick3DParticle)
  @overload(int, NoneType)
  def replaceParticle(
      self,
      index: int,
      n: Optional[QQuick3DParticle],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAffector::replaceParticle(qsizetype a0,
    QQuick3DParticle *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#replaceParticle

    Parameters
    ----------

    index : int
      Passed on as it is.

    n : Optional[QQuick3DParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleAffector::replaceParticle(qsizetype a0,
    #      QQuick3DParticle *a1)
    self.uglySide.call(
        'ritual_ZN24QQuick3DParticleAffector15replaceParticleExP16QQuick3DP'
        'article',
        index, self._addressOf(n),
    )

  @staticmethod
  @overload(int, int, QQuick3DParticle)
  @overload(int, int, NoneType)
  @overload(NoneType, int, QQuick3DParticle)
  @overload(NoneType, int, NoneType)
  def replaceParticle(
      list: Optional[int],
      i: int,
      p: Optional[QQuick3DParticle],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAffector::replaceParticle(
    QQmlListProperty<QQuick3DParticle> *a0, qsizetype a1, QQuick3DParticle
    *a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#replaceParticle

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DParticle>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    i : int
      Passed on as it is.

    p : Optional[QQuick3DParticle]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleAffector::replaceParticle(
    #      QQmlListProperty<QQuick3DParticle> *a0, qsizetype a1,
    #      QQuick3DParticle *a2)
    Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN24QQuick3DParticleAffector15replaceParticleEP16QQmlListPr'
        'opertyI16QQuick3DParticleExPS1_',
        list, i, CuteMixin._addressOf(p),
    )

  @overload(int, int, QQuick3DParticle)
  @overload(int, int, NoneType)
  @overload(NoneType, int, QQuick3DParticle)
  @overload(NoneType, int, NoneType)
  def replaceParticle(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DParticleAffector.replaceParticle(...)', which calls Qt's 'static
    void QQuick3DParticleAffector::replaceParticle(
    QQmlListProperty<QQuick3DParticle> *a0, qsizetype a1, QQuick3DParticle
    *a2)'.
    """
    return QQuick3DParticleAffector.replaceParticle(*args, **kwargs)

  @overload()
  def removeLastParticle(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAffector::removeLastParticle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#removeLastParticle
    """
    #  void QQuick3DParticleAffector::removeLastParticle()
    self.uglySide.call(
        'ritual_ZN24QQuick3DParticleAffector18removeLastParticleEv',
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def removeLastParticle(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAffector::removeLastParticle(
    QQmlListProperty<QQuick3DParticle> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#removeLastParticle

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DParticle>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuick3DParticleAffector::removeLastParticle(
    #      QQmlListProperty<QQuick3DParticle> *a0)
    Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN24QQuick3DParticleAffector18removeLastParticleEP16QQmlLis'
        'tPropertyI16QQuick3DParticleE',
        list,
    )

  @overload(int)
  @overload(NoneType)
  def removeLastParticle(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DParticleAffector.removeLastParticle(...)', which calls Qt's
    'static void QQuick3DParticleAffector::removeLastParticle(
    QQmlListProperty<QQuick3DParticle> *a0)'.
    """
    return QQuick3DParticleAffector.removeLastParticle(*args, **kwargs)

  def update(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAffector::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#update
    """
    #  void QQuick3DParticleAffector::update()
    self.uglySide.call('ritual_ZN24QQuick3DParticleAffector6updateEv')

  def systemChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAffector::systemChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#systemChanged
    """
    #  void QQuick3DParticleAffector::systemChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DParticleAffector13systemChangedEv',
    )

  def enabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAffector::enabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#enabledChanged
    """
    #  void QQuick3DParticleAffector::enabledChanged()
    self.uglySide.call(
        'ritual_ZN24QQuick3DParticleAffector14enabledChangedEv',
    )

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAffector::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#componentComplete
    """
    #  void QQuick3DParticleAffector::componentComplete()
    ritual = 'ritual_ZN24QQuick3DParticleAffector17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuick3DParticleAffector17componentCompleteEv'
    self.uglySide.call(ritual)

  def prepareToAffect(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleAffector::prepareToAffect()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#prepareToAffect
    """
    #  void QQuick3DParticleAffector::prepareToAffect()
    ritual = 'ritual_ZN24QQuick3DParticleAffector15prepareToAffectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuick3DParticleAffector15prepareToAffectEv'
    self.uglySide.call(ritual)

  @overload(QQuick3DParticleData, QQuick3DParticleDataCurrent, float)
  @overload(QQuick3DParticleData, NoneType, float)
  @abstract
  def affectParticle(
      self,
      sd: QQuick3DParticleData,
      d: Optional[QQuick3DParticleDataCurrent],
      time: float,
  ) -> None:
    """
    Qt's 'void QQuick3DParticleAffector::affectParticle(const
    QQuick3DParticleData &sd, QQuick3DParticleDataCurrent *d, float time)',
    an abstract method: a class built on QQuick3DParticleAffector writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleaffector.html#affectParticle

    Parameters
    ----------

    sd : QQuick3DParticleData
      Passed on as a value: Qt reads the C++ QQuick3DParticleData, which
      stays Python's own.

    d : Optional[QQuick3DParticleDataCurrent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    time : float
      Passed on as it is.
    """

  @staticmethod
  def particles(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuick3DParticle>
    QQuick3DParticleAffector::particles()': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QQuick3DParticleAffector.particles' has no cute function yet. "
        "Qt's 'QQmlListProperty<QQuick3DParticle> "
        "QQuick3DParticleAffector::particles()': gives a type Python has no "
        "way to take yet.")


#  Qt's 'QList<QQuick3DParticleAffector *>': the list of
#  QQuick3DParticleAffector, which 'QList[QQuick3DParticleAffector]' gives.
#  It is made here, so that there is one as soon as there can be a
#  QQuick3DParticleAffector.
QList.createSpecialization(
    QQuick3DParticleAffector, 'address',
    make='ritual_list_make_QQuick3DParticleAffector_ptr',
    add='ritual_list_add_QQuick3DParticleAffector_ptr',
    size='ritual_list_size_QQuick3DParticleAffector_ptr',
    at='ritual_list_at_QQuick3DParticleAffector_ptr',
    drop='ritual_list_drop_QQuick3DParticleAffector_ptr',
)


#  Qt's 'QMap<QQuick3DParticleAffector *, QMetaObject::Connection>', which
#  'QMap[QQuick3DParticleAffector, QMetaObject.Connection]' gives. It is
#  completed here, in the file of the class whose rituals it has.
from ..QtCore import QMetaObject
QMap.createSpecialization(
    QQuick3DParticleAffector, QMetaObject.Connection, 'value',
    keyCrossing='address',
    make='ritual_map_make_QMap_QQuick3DParticleAffector_ptr_QMetaObject__Connection',
    put='ritual_map_put_QMap_QQuick3DParticleAffector_ptr_QMetaObject__Connection',
    size='ritual_map_size_QMap_QQuick3DParticleAffector_ptr_QMetaObject__Connection',
    key='ritual_map_key_QMap_QQuick3DParticleAffector_ptr_QMetaObject__Connection',
    value='ritual_map_value_QMap_QQuick3DParticleAffector_ptr_QMetaObject__Connection',
    has='ritual_map_has_QMap_QQuick3DParticleAffector_ptr_QMetaObject__Connection',
    get='ritual_map_get_QMap_QQuick3DParticleAffector_ptr_QMetaObject__Connection',
    drop='ritual_map_drop_QMap_QQuick3DParticleAffector_ptr_QMetaObject__Connection',
)
