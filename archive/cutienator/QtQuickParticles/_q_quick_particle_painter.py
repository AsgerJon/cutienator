"""
QQuickParticlePainter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickparticlepainter_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickParticlePainter to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from ..QtQuick import QQuickItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QQuickParticleData, QQuickParticleSystem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickParticleData = WAIT['QQuickParticleData']
  QQuickParticleSystem = WAIT['QQuickParticleSystem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickParticlePainter(QQuickItem):
  """
  The cute side of Qt's QQuickParticlePainter: a plain Python object standing
  in front of one C++ QQuickParticlePainter.

  It is built on the cute 'QQuickItem', as Qt's QQuickParticlePainter is
  built on Qt's QQuickItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickParticlePainter that has a ritual and that
  Python can call so far, 22 names in all: 'metaObject', 'tr', 'load',
  'reload', 'setCount', 'count', 'performPendingCommits', 'system', 'groups',
  'itemChange', 'countChanged', 'systemChanged', 'groupsChanged',
  'setSystem', 'setGroups', 'calcSystemOffset', 'sceneGraphInvalidated',
  'reset', 'componentComplete', 'initialize', 'commit',
  'recalculateGroupIds'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickParticlePainter that Python can
  read are attributes, 8 in all: 'm_system', 'm_count', 'm_pleaseReset',
  'm_systemOffset', 'm_window', 'm_windowChanged', 'm_groups',
  'm_groupIdsNeedRecalculation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickParticlePainter::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickParticlePainter::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickParticlePainter::qt_qmlMarker_uncreatable()': one of
    Qt's own inner workings.
  - Qt's 'QQuickParticlePainter::~QQuickParticlePainter()': the destructor:
    Python never removes a C++ QQuickParticlePainter.
  - Qt's 'const GroupIDs &QQuickParticlePainter::groupIds() const': gives
    'QQuickParticleVarLengthArray<int, 4>', which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 30 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickParticlePainter is created at the first use, not by
    'QQuickParticlePainter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickParticlePainter.
  - Qt tells when it has removed the C++ QQuickParticlePainter. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickParticlePainter that has no cute function yet,
    'groupIds', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QQuickParticlePainter, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQuickParticlePainter::QmlIsUncreatable' of Qt, with the 1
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
    Calls Qt's 'QString QQuickParticlePainter::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticlepainter.html#tr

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
    #  QString QQuickParticlePainter::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN21QQuickParticlePainter2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickParticlePainter'
  #  The signals Qt declares in QQuickParticlePainter, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('countChanged', 'systemChanged', 'groupsChanged')

  #  A C++ QQuickParticlePainter Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickParticlePainter'

  #  The functions Qt calls itself that QQuickParticlePainter is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'sceneGraphInvalidated': (
          ('_ZN21QQuickParticlePainter21sceneGraphInvalidatedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'reset': (
          ('_ZN21QQuickParticlePainter5resetEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'initialize': (
          ('_ZN21QQuickParticlePainter10initializeEii',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'commit': (
          ('_ZN21QQuickParticlePainter6commitEii',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickParticlePainter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_system = Field()
  m_count = Field()
  m_pleaseReset = Field()
  m_systemOffset = Field()
  m_window = Field()
  m_windowChanged = Field()
  m_groups = Field()
  m_groupIdsNeedRecalculation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_system.GET
  def _getM_system(self) -> Optional[QQuickParticleSystem]:
    """
    Reads Qt's data member 'QQuickParticleSystem *
    QQuickParticlePainter::m_system'.
    """
    #  reads the data member QQuickParticleSystem *
    #      QQuickParticlePainter::m_system
    address = self.uglySide.call(
        'ritual_get_21QQuickParticlePainter8m_system',
    )
    from . import QQuickParticleSystem
    return QQuickParticleSystem._cuteAt(address)

  @m_count.GET
  def _getM_count(self) -> int:
    """
    Reads Qt's data member 'int QQuickParticlePainter::m_count'.
    """
    #  reads the data member int QQuickParticlePainter::m_count
    return self.uglySide.call('ritual_get_21QQuickParticlePainter7m_count')

  @m_pleaseReset.GET
  def _getM_pleaseReset(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickParticlePainter::m_pleaseReset'.
    """
    #  reads the data member bool QQuickParticlePainter::m_pleaseReset
    return self.uglySide.call(
        'ritual_get_21QQuickParticlePainter13m_pleaseReset',
    )

  @m_systemOffset.GET
  def _getM_systemOffset(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickParticlePainter::m_systemOffset' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickParticlePainter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QQuickParticlePainter::m_systemOffset
    address = self.uglySide.call(
        'ritual_get_21QQuickParticlePainter14m_systemOffset',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_window.GET
  def _getM_window(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow * QQuickParticlePainter::m_window'.
    """
    #  reads the data member QQuickWindow * QQuickParticlePainter::m_window
    address = self.uglySide.call(
        'ritual_get_21QQuickParticlePainter8m_window',
    )
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @m_windowChanged.GET
  def _getM_windowChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickParticlePainter::m_windowChanged'.
    """
    #  reads the data member bool QQuickParticlePainter::m_windowChanged
    return self.uglySide.call(
        'ritual_get_21QQuickParticlePainter15m_windowChanged',
    )

  @m_groups.GET
  def _getM_groups(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQuickParticlePainter::m_groups' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickParticlePainter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QQuickParticlePainter::m_groups
    address = self.uglySide.call(
        'ritual_get_21QQuickParticlePainter8m_groups',
    )
    return QStringList._cuteInside(address, self)

  @m_groupIdsNeedRecalculation.GET
  def _getM_groupIdsNeedRecalculation(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickParticlePainter::m_groupIdsNeedRecalculation'.
    """
    #  reads the data member bool
    #      QQuickParticlePainter::m_groupIdsNeedRecalculation
    return self.uglySide.call(
        'ritual_get_21QQuickParticlePainter27m_groupIdsNeedRecalculation',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickParticlePainter::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickParticlePainter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickParticlePainter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def count(self) -> int:
    """
    Calls Qt's 'int QQuickParticlePainter::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticlepainter.html#count
    """
    #  int QQuickParticlePainter::count() const
    return self.uglySide.call('ritual_ZNK21QQuickParticlePainter5countEv')

  def system(self) -> Optional[QQuickParticleSystem]:
    """
    Calls Qt's 'QQuickParticleSystem *QQuickParticlePainter::system() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticlepainter.html#system

    Returns
    -------

    Optional[QQuickParticleSystem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickParticleSystem *QQuickParticlePainter::system() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickParticlePainter6systemEv',
    )
    from . import QQuickParticleSystem
    return QQuickParticleSystem._cuteAt(address)

  def groups(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQuickParticlePainter::groups() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticlepainter.html#groups

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQuickParticlePainter::groups() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickParticlePainter6groupsEv',
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_system.SET
  def _setM_system(self, value: QQuickParticleSystem) -> None:
    """
    Writes Qt's data member 'QQuickParticleSystem *
    QQuickParticlePainter::m_system'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickParticleSystem
    if not isinstance(value, (QQuickParticleSystem, NoneType)):
      raise TypeException('m_system', value, QQuickParticleSystem, NoneType)
    #  writes the data member QQuickParticleSystem *
    #      QQuickParticlePainter::m_system
    self.uglySide.call(
        'ritual_set_21QQuickParticlePainter8m_system',
        self._addressOf(value),
    )

  @m_count.SET
  def _setM_count(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickParticlePainter::m_count'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_count', value, int)
    #  writes the data member int QQuickParticlePainter::m_count
    self.uglySide.call('ritual_set_21QQuickParticlePainter7m_count', value)

  @m_pleaseReset.SET
  def _setM_pleaseReset(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickParticlePainter::m_pleaseReset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pleaseReset', value, bool)
    #  writes the data member bool QQuickParticlePainter::m_pleaseReset
    self.uglySide.call(
        'ritual_set_21QQuickParticlePainter13m_pleaseReset', value,
    )

  @m_systemOffset.SET
  def _setM_systemOffset(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickParticlePainter::m_systemOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_systemOffset', value, QPointF)
    #  writes the data member QPointF QQuickParticlePainter::m_systemOffset
    self.uglySide.call(
        'ritual_set_21QQuickParticlePainter14m_systemOffset',
        self._valueOf(value, 'QPointF'),
    )

  @m_window.SET
  def _setM_window(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow * QQuickParticlePainter::m_window'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('m_window', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow * QQuickParticlePainter::m_window
    self.uglySide.call(
        'ritual_set_21QQuickParticlePainter8m_window',
        self._addressOf(value),
    )

  @m_windowChanged.SET
  def _setM_windowChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickParticlePainter::m_windowChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_windowChanged', value, bool)
    #  writes the data member bool QQuickParticlePainter::m_windowChanged
    self.uglySide.call(
        'ritual_set_21QQuickParticlePainter15m_windowChanged', value,
    )

  @m_groups.SET
  def _setM_groups(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQuickParticlePainter::m_groups'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_groups', value, QStringList)
    #  writes the data member QStringList QQuickParticlePainter::m_groups
    self.uglySide.call(
        'ritual_set_21QQuickParticlePainter8m_groups', self._valueOf(value),
    )

  @m_groupIdsNeedRecalculation.SET
  def _setM_groupIdsNeedRecalculation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickParticlePainter::m_groupIdsNeedRecalculation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_groupIdsNeedRecalculation', value, bool)
    #  writes the data member bool
    #      QQuickParticlePainter::m_groupIdsNeedRecalculation
    self.uglySide.call(
        'ritual_set_21QQuickParticlePainter27m_groupIdsNeedRecalculation',
        value,
    )

  @overload(int)
  def setCount(self, c: int) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::setCount(int c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#setCount

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QQuickParticlePainter::setCount(int c)
    self.uglySide.call('ritual_ZN21QQuickParticlePainter8setCountEi', c)

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def setSystem(self, arg: Optional[QQuickParticleSystem]) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::setSystem(QQuickParticleSystem
    *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#setSystem

    Parameters
    ----------

    arg : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticlePainter::setSystem(QQuickParticleSystem *arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticlePainter9setSystemEP20QQuickParticleSystem',
        self._addressOf(arg),
    )

  @overload(QStringList)
  def setGroups(self, arg: QStringList) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::setGroups(const QStringList
    &arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#setGroups

    Parameters
    ----------

    arg : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickParticlePainter::setGroups(const QStringList &arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticlePainter9setGroupsERK5QListI7QStringE',
        self._valueOf(arg),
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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickParticlePainter::QQuickParticlePainter(QQuickItem *parent)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#QQuickParticlePainter

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickParticlePainter::QQuickParticlePainter(QQuickItem *parent)
    self._noteCreation(QQuickParticlePainter, lambda: Rituals.callFrom(
        'QtQuickParticles',
        'ritual_ZN21QQuickParticlePainterC1EP10QQuickItem',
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

  @overload(QQuickParticleData)
  @overload(NoneType)
  def load(self, d: Optional[QQuickParticleData]) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::load(QQuickParticleData *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticlepainter.html#load

    Parameters
    ----------

    d : Optional[QQuickParticleData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticlePainter::load(QQuickParticleData *a0)
    self.uglySide.call(
        'ritual_ZN21QQuickParticlePainter4loadEP18QQuickParticleData',
        self._addressOf(d),
    )

  @overload(QQuickParticleData)
  @overload(NoneType)
  def reload(self, d: Optional[QQuickParticleData]) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::reload(QQuickParticleData *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticlepainter.html#reload

    Parameters
    ----------

    d : Optional[QQuickParticleData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticlePainter::reload(QQuickParticleData *a0)
    self.uglySide.call(
        'ritual_ZN21QQuickParticlePainter6reloadEP18QQuickParticleData',
        self._addressOf(d),
    )

  def performPendingCommits(self) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::performPendingCommits()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#performPendingCommits
    """
    #  void QQuickParticlePainter::performPendingCommits()
    self.uglySide.call(
        'ritual_ZN21QQuickParticlePainter21performPendingCommitsEv',
    )

  @overload(QQuickItem.ItemChange, QQuickItem.ItemChangeData)
  def itemChange(
      self,
      change: QQuickItem.ItemChange,
      data: QQuickItem.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::itemChange(ItemChange a0, const
    ItemChangeData &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#itemChange

    Parameters
    ----------

    change : QQuickItem.ItemChange
      Passed on as its number.

    data : QQuickItem.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuickItem::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuickParticlePainter::itemChange(ItemChange a0, const
    #      ItemChangeData &a1)
    ritual = (
        'ritual_ZN21QQuickParticlePainter10itemChangeEN10QQuickItem10ItemCh'
        'angeERKNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickParticlePainter10itemChangeEN10QQuickItem10'
          'ItemChangeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(data))

  def countChanged(self) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::countChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#countChanged
    """
    #  void QQuickParticlePainter::countChanged()
    self.uglySide.call('ritual_ZN21QQuickParticlePainter12countChangedEv')

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def systemChanged(self, arg: Optional[QQuickParticleSystem]) -> None:
    """
    Calls Qt's 'void
    QQuickParticlePainter::systemChanged(QQuickParticleSystem *arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#systemChanged

    Parameters
    ----------

    arg : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticlePainter::systemChanged(QQuickParticleSystem *arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticlePainter13systemChangedEP20QQuickParticleS'
        'ystem',
        self._addressOf(arg),
    )

  @overload(QStringList)
  def groupsChanged(self, arg: QStringList) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::groupsChanged(const QStringList
    &arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#groupsChanged

    Parameters
    ----------

    arg : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickParticlePainter::groupsChanged(const QStringList &arg)
    self.uglySide.call(
        'ritual_ZN21QQuickParticlePainter13groupsChangedERK5QListI7QStringE',
        self._valueOf(arg),
    )

  @overload()
  @overload(bool)
  def calcSystemOffset(self, resetPending: bool = False) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::calcSystemOffset(bool
    resetPending)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#calcSystemOffset

    Parameters
    ----------

    resetPending : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickParticlePainter::calcSystemOffset(bool resetPending)
    self.uglySide.call(
        'ritual_ZN21QQuickParticlePainter16calcSystemOffsetEb', resetPending,
    )

  def sceneGraphInvalidated(self) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::sceneGraphInvalidated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#sceneGraphInvalidated
    """
    #  void QQuickParticlePainter::sceneGraphInvalidated()
    ritual = 'ritual_ZN21QQuickParticlePainter21sceneGraphInvalidatedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickParticlePainter21sceneGraphInvalidatedEv')
    self.uglySide.call(ritual)

  def reset(self) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticlepainter.html#reset
    """
    #  void QQuickParticlePainter::reset()
    ritual = 'ritual_ZN21QQuickParticlePainter5resetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickParticlePainter5resetEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#componentComplete
    """
    #  void QQuickParticlePainter::componentComplete()
    ritual = 'ritual_ZN21QQuickParticlePainter17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickParticlePainter17componentCompleteEv'
    self.uglySide.call(ritual)

  @overload(int, int)
  def initialize(self, gIdx: int, pIdx: int) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::initialize(int gIdx, int pIdx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#initialize

    Parameters
    ----------

    gIdx : int
      Passed on as it is.

    pIdx : int
      Passed on as it is.
    """
    #  void QQuickParticlePainter::initialize(int gIdx, int pIdx)
    ritual = 'ritual_ZN21QQuickParticlePainter10initializeEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickParticlePainter10initializeEii'
    self.uglySide.call(ritual, gIdx, pIdx)

  @overload(int, int)
  def commit(self, gIdx: int, pIdx: int) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::commit(int gIdx, int pIdx)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticlepainter.html#commit

    Parameters
    ----------

    gIdx : int
      Passed on as it is.

    pIdx : int
      Passed on as it is.
    """
    #  void QQuickParticlePainter::commit(int gIdx, int pIdx)
    ritual = 'ritual_ZN21QQuickParticlePainter6commitEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickParticlePainter6commitEii'
    self.uglySide.call(ritual, gIdx, pIdx)

  def recalculateGroupIds(self) -> None:
    """
    Calls Qt's 'void QQuickParticlePainter::recalculateGroupIds() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticlepainter.html#recalculateGroupIds
    """
    #  void QQuickParticlePainter::recalculateGroupIds() const
    self.uglySide.call(
        'ritual_ZNK21QQuickParticlePainter19recalculateGroupIdsEv',
    )

  @staticmethod
  def groupIds(*__, **_) -> Never:
    """
    Qt's 'const GroupIDs &QQuickParticlePainter::groupIds() const': gives
    'QQuickParticleVarLengthArray<int, 4>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQuickParticlePainter.groupIds' has no cute function yet. Qt's "
        "'const GroupIDs &QQuickParticlePainter::groupIds() const': gives "
        "'QQuickParticleVarLengthArray<int, 4>', which has no cute class "
        "yet.")
