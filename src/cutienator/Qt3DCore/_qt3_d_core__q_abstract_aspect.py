"""
Qt3DCore::QAbstractAspect binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/qabstractaspect.h, Qt 6.12.0. Changes made here are lost, save
#  '_letGoOfBackendNodeMapper', '_shareBackendNodeMapper', 'jobsToExecute',
#  'registerBackendType', 'scheduleSingleShotJob', written by hand on
#  2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject, QStringList
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from ..QtCore import QMetaObject, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaObject = WAIT['QMetaObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractAspect(QObject):
  """
  The cute side of Qt's Qt3DCore::QAbstractAspect: a plain Python object
  standing in front of one C++ Qt3DCore::QAbstractAspect.

  It is built on the cute 'QObject', as Qt's Qt3DCore::QAbstractAspect is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QAbstractAspect that has a ritual and that
  Python can call so far, 16 names in all: 'metaObject', 'tr',
  'scheduleSingleShotJob', 'dependencies', 'rootEntityId',
  'registerBackendType', 'unregisterBackendType', 'executeCommand',
  'jobsToExecute', 'onRegistered', 'onUnregistered', 'onEngineStartup',
  'onEngineShutdown', 'jobsDone', 'frameDone', 'd_func'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DCore::QAbstractAspect::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int Qt3DCore::QAbstractAspect::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DCore::QAbstractAspect::~QAbstractAspect()': the destructor:
    Python never removes a C++ Qt3DCore::QAbstractAspect.
  - Qt's 'const QAbstractAspectPrivate *Qt3DCore::QAbstractAspect::d_func()
    const': takes in Python what 'QAbstractAspectPrivate
    *Qt3DCore::QAbstractAspect::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 26 functions Qt declares: 2 not a gap; 2 a template.

  What to expect
  --------------

  - The C++ Qt3DCore::QAbstractAspect is created at the first use, not by
    'Qt3DCore::QAbstractAspect(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QAbstractAspect.
  - Qt tells when it has removed the C++ Qt3DCore::QAbstractAspect. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'registerBackendType' is written by hand, Qt's function and its
    template choosing a type at the call: the type is an argument after
    the mapper, as 'registerBackendType<Qt3DCore::QTransform>(functor)' is
    'registerBackendType(functor, Qt3DCore.QTransform)', and the template
    calls the function with 'QMetaObject.staticMetaObject(cls)', as Qt's.
    The mapper, Qt's 'QBackendNodeMapperPtr', is one Python made, of a
    class of the program: a hand ritual makes the QSharedPointer of it,
    and Python holds the mapper for as long as Qt holds that pointer.
  - 'scheduleSingleShotJob' and 'jobsToExecute' are written by hand:
    Qt's QAspectJobPtr is the cute job itself, as
    'scheduleSingleShotJob(job)', and the std::vector of them that
    'jobsToExecute(time)' gives is a list of cute jobs. A job Python
    made is held by Python for as long as Qt holds it.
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
    Calls Qt's 'QString Qt3DCore::QAbstractAspect::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#tr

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
    #  QString Qt3DCore::QAbstractAspect::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore15QAbstractAspect2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QAbstractAspect'

  #  A C++ Qt3DCore::QAbstractAspect Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QAbstractAspect'

  #  The functions Qt calls itself that Qt3DCore::QAbstractAspect is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'jobsToExecute': (
          'std::vector<QAspectJobPtr> '
          'Qt3DCore::QAbstractAspect::jobsToExecute(qint64)',
      ),
  }

  #  The functions Qt calls itself that Qt3DCore::QAbstractAspect is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'dependencies': (
          ('_ZNK8Qt3DCore15QAbstractAspect12dependenciesEv',
           ('address', 'list', 'QList|text'),
           ()),
      ),
      'executeCommand': (
          ('_ZN8Qt3DCore15QAbstractAspect14executeCommandERK5QListI7QString'
           'E',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'list', 'QList|text'),
           )),
      ),
      'onRegistered': (
          ('_ZN8Qt3DCore15QAbstractAspect12onRegisteredEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'onUnregistered': (
          ('_ZN8Qt3DCore15QAbstractAspect14onUnregisteredEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'onEngineStartup': (
          ('_ZN8Qt3DCore15QAbstractAspect15onEngineStartupEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'onEngineShutdown': (
          ('_ZN8Qt3DCore15QAbstractAspect16onEngineShutdownEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'jobsDone': (
          ('_ZN8Qt3DCore15QAbstractAspect8jobsDoneEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'frameDone': (
          ('_ZN8Qt3DCore15QAbstractAspect9frameDoneEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DCore::QAbstractAspect::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DCore::QAbstractAspect::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore15QAbstractAspect10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def dependencies(self) -> QStringList:
    """
    Calls Qt's 'QStringList Qt3DCore::QAbstractAspect::dependencies() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#dependencies

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList Qt3DCore::QAbstractAspect::dependencies() const
    ritual = 'ritual_ZNK8Qt3DCore15QAbstractAspect12dependenciesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK8Qt3DCore15QAbstractAspect12dependenciesEv'
    address = self.uglySide.call(ritual)
    return QStringList._cuteOwning(address)

  def rootEntityId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'QNodeId Qt3DCore::QAbstractAspect::rootEntityId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#rootEntityId

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  QNodeId Qt3DCore::QAbstractAspect::rootEntityId() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore15QAbstractAspect12rootEntityIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    'Qt3DCore::QAbstractAspect::QAbstractAspect(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#QAbstractAspect

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DCore::QAbstractAspect::QAbstractAspect(QObject *parent)
    self._noteCreation(QAbstractAspect, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore15QAbstractAspectC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(WAIT['Qt3DCore.QAbstractAspectPrivate'])
  @overload(WAIT['Qt3DCore.QAbstractAspectPrivate'], QObject)
  @overload(WAIT['Qt3DCore.QAbstractAspectPrivate'], NoneType)
  def __init__(
      self,
      dd: Qt3DCore.QAbstractAspectPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QAbstractAspect::QAbstractAspect(QAbstractAspectPrivate &dd,
    QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#QAbstractAspect

    Parameters
    ----------

    dd : Qt3DCore.QAbstractAspectPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DCore::QAbstractAspect::QAbstractAspect(QAbstractAspectPrivate &dd,
    #      QObject *parent)
    self._noteCreation(QAbstractAspect, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore15QAbstractAspectC1ERNS_22QAbstractAspectPrivate'
        'EP7QObject',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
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

  @overload(QMetaObject)
  def unregisterBackendType(self, obj: QMetaObject) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAbstractAspect::unregisterBackendType(const
    QMetaObject &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html

    Parameters
    ----------

    obj : QMetaObject
      Passed on as a value: Qt reads the C++ QMetaObject, which stays
      Python's own.
    """
    #  void Qt3DCore::QAbstractAspect::unregisterBackendType(const
    #      QMetaObject &a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore15QAbstractAspect21unregisterBackendTypeERK11QMe'
        'taObject',
        self._valueOf(obj, 'QMetaObject'),
    )

  @overload(QStringList)
  def executeCommand(self, args: QStringList) -> QVariant:
    """
    Calls Qt's 'QVariant Qt3DCore::QAbstractAspect::executeCommand(const
    QStringList &args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#executeCommand

    Parameters
    ----------

    args : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant Qt3DCore::QAbstractAspect::executeCommand(const QStringList
    #      &args)
    ritual = (
        'ritual_ZN8Qt3DCore15QAbstractAspect14executeCommandERK5QListI7QStr'
        'ingE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN8Qt3DCore15QAbstractAspect14executeCommandERK5QList'
          'I7QStringE')
    address = self.uglySide.call(ritual, self._valueOf(args))
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def onRegistered(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAbstractAspect::onRegistered()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#onRegistered
    """
    #  void Qt3DCore::QAbstractAspect::onRegistered()
    ritual = 'ritual_ZN8Qt3DCore15QAbstractAspect12onRegisteredEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore15QAbstractAspect12onRegisteredEv'
    self.uglySide.call(ritual)

  def onUnregistered(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAbstractAspect::onUnregistered()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#onUnregistered
    """
    #  void Qt3DCore::QAbstractAspect::onUnregistered()
    ritual = 'ritual_ZN8Qt3DCore15QAbstractAspect14onUnregisteredEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore15QAbstractAspect14onUnregisteredEv'
    self.uglySide.call(ritual)

  def onEngineStartup(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAbstractAspect::onEngineStartup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#onEngineStartup
    """
    #  void Qt3DCore::QAbstractAspect::onEngineStartup()
    ritual = 'ritual_ZN8Qt3DCore15QAbstractAspect15onEngineStartupEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore15QAbstractAspect15onEngineStartupEv'
    self.uglySide.call(ritual)

  def onEngineShutdown(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAbstractAspect::onEngineShutdown()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#onEngineShutdown
    """
    #  void Qt3DCore::QAbstractAspect::onEngineShutdown()
    ritual = 'ritual_ZN8Qt3DCore15QAbstractAspect16onEngineShutdownEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore15QAbstractAspect16onEngineShutdownEv'
    self.uglySide.call(ritual)

  def jobsDone(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAbstractAspect::jobsDone()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#jobsDone
    """
    #  void Qt3DCore::QAbstractAspect::jobsDone()
    ritual = 'ritual_ZN8Qt3DCore15QAbstractAspect8jobsDoneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore15QAbstractAspect8jobsDoneEv'
    self.uglySide.call(ritual)

  def frameDone(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAbstractAspect::frameDone()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#frameDone
    """
    #  void Qt3DCore::QAbstractAspect::frameDone()
    ritual = 'ritual_ZN8Qt3DCore15QAbstractAspect9frameDoneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore15QAbstractAspect9frameDoneEv'
    self.uglySide.call(ritual)

  def d_func(self) -> Optional[Qt3DCore.QAbstractAspectPrivate]:
    """
    Calls Qt's 'QAbstractAspectPrivate *Qt3DCore::QAbstractAspect::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#d_func

    Returns
    -------

    Optional[Qt3DCore.QAbstractAspectPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAspectPrivate *Qt3DCore::QAbstractAspect::d_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore15QAbstractAspect6d_funcEv',
    )
    return Qt3DCore.QAbstractAspectPrivate._cuteAt(address)

  @overload(int)
  def jobsToExecute(self, time: int) -> list:
    """
    Gives the jobs the aspect has for the frame at a time, Qt's
    'std::vector<QAspectJobPtr>
    Qt3DCore::QAbstractAspect::jobsToExecute(qint64 time)'. Written by
    hand: the std::vector of C++ is a Python list, and each QAspectJobPtr
    of it the cute job it points at, or None where it points at none.

    Qt calls it itself, for each frame, on the thread of its aspects; a
    class of a program cannot write it anew yet (see
    '__virtual_left_out__'). Qt's own gives no jobs; the aspects of Qt
    give theirs, and may read the scene of the engine they are
    registered with, as Qt3DCore.QCoreAspect does.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#jobsToExecute

    Parameters
    ----------

    time : int
      The time of the frame, in nanoseconds of the clock of Qt's aspect
      engine, passed on as a qint64.

    Returns
    -------

    list
      A list of Qt3DCore.QAspectJob and None, in Qt's order. A job of Qt
      in it holds a QSharedPointer of its own, so the job lives as long as
      Python holds it.

    Raises
    ------

    OverflowError
      'time' does not fit in a qint64. Nothing reaches C++ then.
    """
    if not -2 ** 63 <= time < 2 ** 63:
      infoSpec = """Qt's 'Qt3DCore::QAbstractAspect::jobsToExecute' takes
      the time as a qint64, from -2**63 to 2**63 - 1, and %d is beyond
      that."""
      raise OverflowError(' '.join((infoSpec % time).split()))
    #  std::vector<QAspectJobPtr>
    #      Qt3DCore::QAbstractAspect::jobsToExecute(qint64 time)
    jobs = self.uglySide.call(
        'ritual_ZN8Qt3DCore15QAbstractAspect13jobsToExecuteEx', time)
    try:
      count = Rituals.callFrom(
          'Qt3DCore', 'ritual_cute_aspect_job_vector_size', jobs)
      found = []
      for index in range(count):
        held = Rituals.callFrom(
            'Qt3DCore', 'ritual_cute_aspect_job_vector_at', jobs, index)
        found.append(Qt3DCore.QAspectJob._cuteAspectJob(held))
    finally:
      Rituals.callFrom(
          'Qt3DCore',
          'ritual_drop_Qt3DCore_QAbstractAspect__std_vector_Qt3DCore_QAspec'
          'tJobPtr', jobs)
    return found

  @overload(WAIT['Qt3DCore.QBackendNodeMapper'], type)
  @overload(NoneType, type)
  def registerBackendType(
      self,
      functor: Optional[Qt3DCore.QBackendNodeMapper],
      cls: type,
  ) -> None:
    """
    Has the aspect make its backend nodes for the nodes of a class by a
    mapper, as Qt's template 'void
    Qt3DCore::QAbstractAspect::registerBackendType<Frontend>(const
    QBackendNodeMapperPtr &functor)': 'registerBackendType<
    Qt3DCore::QTransform>(functor)' is 'registerBackendType(functor,
    Qt3DCore.QTransform)'. Written by hand, in Python, as Qt's:
    'registerBackendType(Frontend::staticMetaObject, functor)' is
    'registerBackendType(QMetaObject.staticMetaObject(cls), functor)';
    see the one taking the meta-object.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#registerBackendType

    Parameters
    ----------

    functor : Optional[Qt3DCore.QBackendNodeMapper]
      The mapper, as for the one taking the meta-object.

    cls : type
      The class of the nodes, the 'Frontend' of Qt: a class Qt has a
      meta-object of, as Qt3DCore.QTransform, or a class of a program
      built on one.

    Raises
    ------

    TypeError
      Qt has no meta-object of 'cls', which the C++ compiler refuses
      ('QMetaObject.staticMetaObject' says why), or as the one taking the
      meta-object raises.
    """
    from ..QtCore import QMetaObject
    #  registerBackendType(Frontend::staticMetaObject, functor);
    self.registerBackendType(QMetaObject.staticMetaObject(cls), functor)

  @overload(QMetaObject, WAIT['Qt3DCore.QBackendNodeMapper'])
  @overload(QMetaObject, NoneType)
  def registerBackendType(
      self,
      obj: QMetaObject,
      functor: Optional[Qt3DCore.QBackendNodeMapper],
  ) -> None:
    """
    Has the aspect make its backend nodes for the nodes of a meta-object
    by a mapper, Qt's 'void
    Qt3DCore::QAbstractAspect::registerBackendType(const QMetaObject &obj,
    const QBackendNodeMapperPtr &functor)'. Written by hand: Qt takes the
    mapper as a QSharedPointer, which a hand ritual makes of it.

    Qt keeps the mapper under the address of the meta-object, so 'obj' is
    one Qt has, as 'QMetaObject.staticMetaObject' gives, and calls the
    'create', 'get' and 'destroy' the mapper's class writes for each node
    whose meta-object is 'obj' or built on it. Python holds the mapper for
    as long as Qt holds it: until the class is registered anew or
    unregistered, or the aspect is removed. Then Python lets go of it.
    Python never removes the C++ mapper, as with any QBackendNodeMapper,
    so one mapper may serve several aspects.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html#registerBackendType

    Parameters
    ----------

    obj : QMetaObject
      The meta-object of the class of the nodes.

    functor : Optional[Qt3DCore.QBackendNodeMapper]
      The mapper: an object Python made of a class of the program built on
      Qt3DCore.QBackendNodeMapper. None is a pointer to no mapper, which
      Qt passes over as if the class had none.

    Raises
    ------

    TypeError
      The mapper is not one Python made: it is Qt's, and Qt removes it
      itself. Or its class leaves 'create', 'get' or 'destroy' unwritten
      ('MissingImplementation'), which the C++ compiler refuses.
    """
    held = QAbstractAspect._shareBackendNodeMapper(functor)
    try:
      #  void Qt3DCore::QAbstractAspect::registerBackendType(const
      #      QMetaObject &obj, const QBackendNodeMapperPtr &functor)
      self.uglySide.call(
          'ritual_ZN8Qt3DCore15QAbstractAspect19registerBackendTypeERK11QMe'
          'taObjectRK14QSharedPointerINS_18QBackendNodeMapperEE',
          self._valueOf(obj, 'QMetaObject'), held)
    finally:
      #  Qt holds its own copy now, or none where the call raised.
      Rituals.callFrom(
          'Qt3DCore', 'ritual_cute_drop_backend_node_mapper', held)

  @staticmethod
  def _shareBackendNodeMapper(functor: Optional[Any]) -> int:
    """
    Gives the address of a new QBackendNodeMapperPtr made of a mapper, for
    'registerBackendType', which removes it once Qt has its own copy.
    Written by hand, on the hand ritual
    'ritual_cute_share_backend_node_mapper'.

    Python holds the cute mapper, on QAbstractAspect, for as long as one
    copy of such a pointer lives: Qt calls the functions its class writes
    until then. When the last copy goes, the pointer's deleter calls
    '_letGoOfBackendNodeMapper', which lets go of it. Each pointer made of
    one mapper is counted.

    Raises
    ------

    TypeError
      The mapper is not one Python made, of a class of the program: a
      second pointer to one Qt holds by its own would remove it twice.
      Or its class leaves an abstract method unwritten
      ('MissingImplementation').
    """
    import ctypes
    if functor is None:
      return Rituals.callFrom(
          'Qt3DCore', 'ritual_cute_share_backend_node_mapper', None, None)
    if not functor.uglySide.isOurs():
      infoSpec = """Qt's 'Qt3DCore::QAbstractAspect::registerBackendType'
      is given here only a mapper Python made, of a class of the program
      built on Qt3DCore.QBackendNodeMapper: '%s' was made by Qt, which
      removes it itself."""
      info = infoSpec % type(functor).__name__
      raise TypeError(' '.join(info.split()))
    #  Qt's three abstract methods of QBackendNodeMapper: the C++ compiler
    #  makes no mapper of a class that leaves one unwritten.
    from worktoy.waitaminute.meta import MissingImplementation
    written = functor._findWritten()[0]
    unwritten = [name for name in ('create', 'get', 'destroy') if not any(
        CuteMixin._wroteItself(one, name) for one in written)]
    if unwritten:
      raise MissingImplementation(type(functor), *unwritten)
    held = vars(QAbstractAspect).get('__backend_node_mappers__', None)
    if held is None:
      held = dict()
      shape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      letGo = shape(QAbstractAspect._letGoOfBackendNodeMapper)
      #  C++ keeps the address of the function alone, so it is held here
      #  as long as the program runs.
      type.__setattr__(
          QAbstractAspect, '__backend_node_mapper_let_go__', letGo)
      type.__setattr__(QAbstractAspect, '__backend_node_mappers__', held)
    letGo = vars(QAbstractAspect)['__backend_node_mapper_let_go__']
    address = CuteMixin._addressOf(functor)
    shared = Rituals.callFrom(
        'Qt3DCore', 'ritual_cute_share_backend_node_mapper', address,
        ctypes.cast(letGo, ctypes.c_void_p).value)
    entry = held.setdefault(address, [functor, 0])
    entry[1] += 1
    return shared

  @staticmethod
  def _letGoOfBackendNodeMapper(address: Optional[int]) -> None:
    """Called by the deleter of a QBackendNodeMapperPtr that
    '_shareBackendNodeMapper' made, when its last copy goes: counts the
    pointer off, and lets go of the cute mapper when it was the last made
    of it. What is raised here is raised where Python was, by
    'Rituals.keepException'. Written by hand."""
    try:
      held = vars(QAbstractAspect).get('__backend_node_mappers__', None)
      entry = None if held is None else held.get(address, None)
      if entry is None:
        return
      entry[1] -= 1
      if entry[1] < 1:
        del held[address]
    except BaseException as exception:
      Rituals.keepException(exception)

  @overload(WAIT['Qt3DCore.QAspectJob'])
  @overload(NoneType)
  def scheduleSingleShotJob(
      self,
      job: Optional[Qt3DCore.QAspectJob],
  ) -> None:
    """
    Has the aspect run a job once, with the jobs of its next frame, Qt's
    'void Qt3DCore::QAbstractAspect::scheduleSingleShotJob(const
    Qt3DCore::QAspectJobPtr &job)'. Written by hand: Qt's QAspectJobPtr,
    a QSharedPointer<QAspectJob>, is the cute job itself.

    A job Python made, of a class of the program built on
    Qt3DCore.QAspectJob, is held by Python for as long as Qt holds it:
    Qt calls its 'run' on a thread of its own, and 'postFrame' after, and
    lets go of it once the frame is done; then Python lets go of it as
    well. So the program need not hold the job itself. Python never
    removes the C++ job, as with any QAspectJob Python made. A job Qt
    gave, as Qt3DCore.QCoreAspect's 'calculateBoundingVolumeJob' gives,
    is handed over by the shared pointer it holds. See
    'QAspectJob._shareAspectJob'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractaspect.html

    Parameters
    ----------

    job : Optional[Qt3DCore.QAspectJob]
      The job. None is passed on as a pointer to none, as C++ may pass
      one. Qt takes it, and its scheduler calls the job without asking
      whether there is one, so the program ends at the next frame, as it
      does in C++.

    Raises
    ------

    TypeError
      The job is one Qt made and handed out by its address alone, which
      Qt removes itself.
    """
    held = Qt3DCore.QAspectJob._shareAspectJob(job)
    try:
      #  void Qt3DCore::QAbstractAspect::scheduleSingleShotJob(const
      #      Qt3DCore::QAspectJobPtr &job)
      self.uglySide.call(
          'ritual_ZN8Qt3DCore15QAbstractAspect21scheduleSingleShotJobERK14Q'
          'SharedPointerINS_10QAspectJobEE',
          held)
    finally:
      #  Qt holds its own copy now, or none where the call raised.
      Rituals.callFrom(
          'Qt3DCore',
          'ritual_drop_Qt3DCore_QAspectJob__qsp_Qt3DCore_QAspectJob', held)


#  Qt's 'QList<Qt3DCore::QAbstractAspect *>': the list of
#  Qt3DCore::QAbstractAspect, which 'QList[QAbstractAspect]' gives. It is
#  made here, so that there is one as soon as there can be a
#  Qt3DCore::QAbstractAspect.
QList.createSpecialization(
    QAbstractAspect, 'address',
    make='ritual_list_make_Qt3DCore__QAbstractAspect_ptr',
    add='ritual_list_add_Qt3DCore__QAbstractAspect_ptr',
    size='ritual_list_size_Qt3DCore__QAbstractAspect_ptr',
    at='ritual_list_at_Qt3DCore__QAbstractAspect_ptr',
    drop='ritual_list_drop_Qt3DCore__QAbstractAspect_ptr',
)
