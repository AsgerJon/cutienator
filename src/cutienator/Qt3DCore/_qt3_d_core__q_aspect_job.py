"""
Qt3DCore::QAspectJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/qaspectjob.h, Qt 6.12.0. Changes made here are lost, save
#  '_cuteAspectJob', '_letGoOfAspectJob', '_shareAspectJob', 'dependencies',
#  written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAspectJob(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QAspectJob: a plain Python object standing
  in front of one C++ Qt3DCore::QAspectJob.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QAspectJob that has a ritual and that
  Python can call so far, 7 names in all: 'addDependency',
  'removeDependency', 'dependencies', 'run', 'postFrame', 'isRequired',
  'd_func'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's Qt3DCore::QAspectJob that Python can read are attributes,
  1 in all: 'd_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QAspectJob::~QAspectJob()': the destructor: Python never
    removes a C++ Qt3DCore::QAspectJob.
  - Qt's 'const QAspectJobPrivate *Qt3DCore::QAspectJob::d_func() const':
    takes in Python what 'QAspectJobPrivate *Qt3DCore::QAspectJob::d_func()'
    takes.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ Qt3DCore::QAspectJob is created at the first use, not by
    'Qt3DCore::QAspectJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QAspectJob.
  - 'dependencies' is written by hand: the std::vector of weak pointers
    Qt gives is a list of the cute jobs they point at, None for one that
    is gone, as 'dependencies()'.
  - A job Python made, of a class of the program, is handed to Qt's
    functions taking a QAspectJobPtr, as
    'QAbstractAspect.scheduleSingleShotJob', by a QSharedPointer a hand
    ritual makes of it, which removes nothing: Python holds the cute job
    for as long as Qt holds such a pointer; see '_shareAspectJob'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QAspectJob'

  #  A C++ Qt3DCore::QAspectJob Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QAspectJob'

  #  The functions Qt calls itself that Qt3DCore::QAspectJob is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'run': (
          ('_ZN8Qt3DCore10QAspectJob3runEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'postFrame': (
          ('_ZN8Qt3DCore10QAspectJob9postFrameEPNS_13QAspectEngineE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'Qt3DCore:Qt3DCore.QAspectEngine'),
           )),
      ),
      'isRequired': (
          ('_ZN8Qt3DCore10QAspectJob10isRequiredEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QAspectJob, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[Qt3DCore.QAspectJobPrivate]:
    """
    Reads Qt's data member 'Qt3DCore::QAspectJobPrivate *
    Qt3DCore::QAspectJob::d_ptr'.
    """
    #  reads the data member QAspectJobPrivate * Qt3DCore::QAspectJob::d_ptr
    address = self.uglySide.call('ritual_get_8Qt3DCore10QAspectJob5d_ptr')
    return Qt3DCore.QAspectJobPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: Qt3DCore.QAspectJobPrivate) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAspectJobPrivate *
    Qt3DCore::QAspectJob::d_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAspectJobPrivate, NoneType)):
      raise TypeException(
          'd_ptr', value, Qt3DCore.QAspectJobPrivate, NoneType)
    #  writes the data member QAspectJobPrivate * Qt3DCore::QAspectJob::d_ptr
    self.uglySide.call(
        'ritual_set_8Qt3DCore10QAspectJob5d_ptr', self._addressOf(value),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::QAspectJob::QAspectJob()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectjob.html#QAspectJob
    """
    #  Qt3DCore::QAspectJob::QAspectJob()
    self._noteCreation(QAspectJob, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore10QAspectJobC1Ev',
    ))

  @overload(WAIT['Qt3DCore.QAspectJobPrivate'])
  def __init__(self, dd: Qt3DCore.QAspectJobPrivate) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QAspectJob::QAspectJob(QAspectJobPrivate &dd)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectjob.html#QAspectJob

    Parameters
    ----------

    dd : Qt3DCore.QAspectJobPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  Qt3DCore::QAspectJob::QAspectJob(QAspectJobPrivate &dd)
    self._noteCreation(QAspectJob, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore10QAspectJobC1ERNS_17QAspectJobPrivateE',
        self._addressOf(dd),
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

  @overload(THIS)
  @overload(NoneType)
  def addDependency(self, dependency: Optional[QAspectJob]) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QAspectJob::addDependency(QWeakPointer<QAspectJob>
    dependency)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectjob.html#addDependency

    Parameters
    ----------

    dependency : Optional[QAspectJob]
      Passed on as a QSharedPointer<Qt3DCore::QAspectJob> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.
    """
    #  void Qt3DCore::QAspectJob::addDependency(QWeakPointer<QAspectJob>
    #      dependency)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore10QAspectJob13addDependencyE12QWeakPointerIS0_E',
        self._sharedOf(dependency, 'Qt3DCore',
        'Qt3DCore_QAspectJob__qsp_Qt3DCore_QAspectJob'),
    )

  @overload(THIS)
  @overload(NoneType)
  def removeDependency(self, dependency: Optional[QAspectJob]) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QAspectJob::removeDependency(QWeakPointer<QAspectJob>
    dependency)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectjob.html#removeDependency

    Parameters
    ----------

    dependency : Optional[QAspectJob]
      Passed on as a QSharedPointer<Qt3DCore::QAspectJob> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.
    """
    #  void Qt3DCore::QAspectJob::removeDependency(QWeakPointer<QAspectJob>
    #      dependency)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore10QAspectJob16removeDependencyE12QWeakPointerIS0'
        '_E',
        self._sharedOf(dependency, 'Qt3DCore',
        'Qt3DCore_QAspectJob__qsp_Qt3DCore_QAspectJob'),
    )

  @abstract
  def run(self) -> None:
    """
    Qt's 'void Qt3DCore::QAspectJob::run()', an abstract method: a class
    built on QAspectJob writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qaspectjob.html#run
    """

  @overload(WAIT['Qt3DCore.QAspectEngine'])
  @overload(NoneType)
  def postFrame(
      self,
      aspectEngine: Optional[Qt3DCore.QAspectEngine],
  ) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectJob::postFrame(QAspectEngine
    *aspectEngine)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qaspectjob.html#postFrame

    Parameters
    ----------

    aspectEngine : Optional[Qt3DCore.QAspectEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QAspectJob::postFrame(QAspectEngine *aspectEngine)
    ritual = 'ritual_ZN8Qt3DCore10QAspectJob9postFrameEPNS_13QAspectEngineE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN8Qt3DCore10QAspectJob9postFrameEPNS_13QAspectEngine'
          'E')
    self.uglySide.call(ritual, self._addressOf(aspectEngine))

  def isRequired(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::QAspectJob::isRequired()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectjob.html#isRequired
    """
    #  bool Qt3DCore::QAspectJob::isRequired()
    ritual = 'ritual_ZN8Qt3DCore10QAspectJob10isRequiredEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore10QAspectJob10isRequiredEv'
    return self.uglySide.call(ritual)

  def d_func(self) -> Optional[Qt3DCore.QAspectJobPrivate]:
    """
    Calls Qt's 'QAspectJobPrivate *Qt3DCore::QAspectJob::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qaspectjob.html#d_func

    Returns
    -------

    Optional[Qt3DCore.QAspectJobPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAspectJobPrivate *Qt3DCore::QAspectJob::d_func()
    address = self.uglySide.call('ritual_ZN8Qt3DCore10QAspectJob6d_funcEv')
    return Qt3DCore.QAspectJobPrivate._cuteAt(address)

  def dependencies(self) -> list:
    """
    Gives the jobs this job waits for, Qt's 'const
    std::vector<QWeakPointer<QAspectJob>>
    &Qt3DCore::QAspectJob::dependencies() const'. Written by hand: the
    std::vector of C++ is a Python list, made anew at each call, and each
    weak pointer of C++ the cute job it points at, or None where that job
    is gone already, as Qt's weak pointer then points at none.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectjob.html#dependencies

    Returns
    -------

    list
      A list of Qt3DCore.QAspectJob and None, in Qt's order. A job of Qt
      in it holds a QSharedPointer of its own, so the job lives as long as
      Python holds it; a job Python made is the very cute job that was
      handed to Qt.
    """
    count = self.uglySide.call('ritual_cute_aspect_job_dependency_count')
    found = []
    for index in range(count):
      held = self.uglySide.call(
          'ritual_cute_aspect_job_dependency_at', index)
      found.append(QAspectJob._cuteAspectJob(held))
    return found

  @staticmethod
  def _cuteAspectJob(held: Optional[int]) -> Optional[QAspectJob]:
    """
    Gives the cute job a new QSharedPointer<QAspectJob> a ritual just
    gave Python points at, or None where it points at none. Written by
    hand, for 'dependencies' and 'QAbstractAspect.jobsToExecute'.

    A job of Qt holds the pointer, so the C++ job lives as long as the
    cute job; see 'CuteMixin._cuteShared'. For a job Python made the
    pointer is removed at once: Qt removes no such job, and Python holds
    the cute job itself for as long as Qt holds a pointer to it; see
    '_shareAspectJob'. Holding the pointer there would hold the cute job
    for ever.
    """
    if held is None:
      return None
    tag = 'Qt3DCore_QAspectJob__qsp_Qt3DCore_QAspectJob'
    address = Rituals.callFrom('Qt3DCore', 'ritual_get_%s' % tag, held)
    if not address:
      Rituals.callFrom('Qt3DCore', 'ritual_drop_%s' % tag, held)
      return None
    job = QAspectJob._cuteAt(address)
    if job.uglySide.isOurs():
      Rituals.callFrom('Qt3DCore', 'ritual_drop_%s' % tag, held)
      return job
    job._holdShared('Qt3DCore', tag, held)
    return job

  @staticmethod
  def _shareAspectJob(job: Optional[QAspectJob]) -> int:
    """
    Gives the address of a new QSharedPointer<QAspectJob>, Qt's
    'QAspectJobPtr', to the job, for a call that hands it to Qt and then
    removes it, by the ritual 'ritual_drop_<tag>' of the tag
    'Qt3DCore_QAspectJob__qsp_Qt3DCore_QAspectJob', once Qt has its own
    copy. Written by hand, for
    'QAbstractAspect.scheduleSingleShotJob'.

    - None gives a pointer to none.
    - A job Qt gave as a shared pointer gives a copy of the one it holds.
    - A job Python made, of a class of the program, gives a pointer made
      by the hand ritual 'ritual_cute_share_aspect_job', whose deleter
      removes nothing: Python holds the cute job, on QAspectJob, for as
      long as one copy of such a pointer lives, since Qt calls the 'run'
      its class writes until then. When the last copy goes, the deleter
      calls '_letGoOfAspectJob', which lets go of it. The C++ job is never
      removed, as with any QAspectJob Python made.

    Raises
    ------

    TypeError
      The job is one Qt made and handed out by its address alone: Qt
      removes it itself, and a shared pointer would remove it twice.
    """
    import ctypes
    import threading
    if job is None:
      return Rituals.callFrom(
          'Qt3DCore', 'ritual_cute_share_aspect_job', None, None)
    #  A pointer of Qt the job holds, by any tag naming the same pointer.
    for key, pointer in (job.__smart_holds__ or dict()).items():
      if key.endswith('__qsp_Qt3DCore_QAspectJob'):
        return Rituals.callFrom(
            'Qt3DCore', 'ritual_cute_copy_aspect_job_pointer', pointer)
    if not job.uglySide.isOurs():
      infoSpec = """A QAspectJobPtr cannot be made to this %s: Qt made
      it and handed it out by its address, and removes it itself. Pass a
      job Qt gave as a shared pointer, or one Python made, of a class of
      the program built on Qt3DCore.QAspectJob."""
      raise TypeError(' '.join((infoSpec % type(job).__name__).split()))
    held = vars(QAspectJob).get('__aspect_jobs_held__', None)
    if held is None:
      held = dict()
      shape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      letGo = shape(QAspectJob._letGoOfAspectJob)
      #  C++ keeps the address of the function alone, so it is held here
      #  as long as the program runs.
      type.__setattr__(QAspectJob, '__aspect_job_let_go__', letGo)
      #  Qt lets go of a job on the thread of its pool that ran it, while
      #  this thread may count the same job up: the count is changed
      #  under this lock alone.
      type.__setattr__(
          QAspectJob, '__aspect_jobs_lock__', threading.Lock())
      type.__setattr__(QAspectJob, '__aspect_jobs_held__', held)
    letGo = vars(QAspectJob)['__aspect_job_let_go__']
    address = job.uglySide.getAddress()
    shared = Rituals.callFrom(
        'Qt3DCore', 'ritual_cute_share_aspect_job', address,
        ctypes.cast(letGo, ctypes.c_void_p).value)
    with vars(QAspectJob)['__aspect_jobs_lock__']:
      entry = held.setdefault(address, [job, 0])
      entry[1] += 1
    return shared

  @staticmethod
  def _letGoOfAspectJob(address: Optional[int]) -> None:
    """Called by the deleter of a QAspectJobPtr that '_shareAspectJob'
    made, when its last copy goes, on whatever thread Qt lets go of it:
    counts the pointer off, under the lock '_shareAspectJob' counts up
    under, and lets go of the cute job when it was the last made of it.
    What is raised here is raised where Python was, by
    'Rituals.keepException'. Written by hand."""
    try:
      held = vars(QAspectJob).get('__aspect_jobs_held__', None)
      if held is None:
        return
      gone = None
      with vars(QAspectJob)['__aspect_jobs_lock__']:
        entry = held.get(address, None)
        if entry is None:
          return
        entry[1] -= 1
        if entry[1] < 1:
          gone = held.pop(address)
      #  The cute job goes here, outside the lock, should it be the last
      #  name of it.
      del gone
    except BaseException as exception:
      Rituals.keepException(exception)
