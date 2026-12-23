"""
Qt3DCore::QAspectJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/qaspectjob.h, Qt 6.12.0. Changes made here are lost, save
#  '_cuteAspectJob', '_letGoOfAspectJob', '_shareAspectJob', 'dependencies',
#  written by hand on 2026-12-06, and '_shareAnew', '_refuseCircle',
#  'addDependency', 'removeDependency', written by hand on 2026-12-22, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.waitaminute import TypeException
from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from .. import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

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
  Python can call so far, 6 names in all: 'addDependency',
  'removeDependency', 'dependencies', 'run', 'postFrame', 'isRequired'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QAspectJob::~QAspectJob()': the destructor: Python never
    removes a C++ Qt3DCore::QAspectJob.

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
  - 'addDependency' and 'removeDependency' take a job Python made too: Qt
    keeps a weak pointer of it, which points at nothing once the program
    lets go of the job; see '_shareAnew'.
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

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
      Passed on as a QSharedPointer<Qt3DCore::QAspectJob> of the job: the one
      a job of Qt holds, or the one a job Python made holds of itself; see
      '_shareAnew'. Qt keeps a weak pointer: the program holds the job for
      as long as another is to wait for it. None is passed on as no object.

    Raises
    ------

    ValueError
      The other job waits for this one already, or for one that does, or is
      this one: in one frame Qt would start neither, and wait for both
      without a look.
    """
    #  void Qt3DCore::QAspectJob::addDependency(QWeakPointer<QAspectJob>
    #      dependency)
    self._refuseCircle(dependency)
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
      Passed on as a QSharedPointer<Qt3DCore::QAspectJob> of the job: the one
      a job of Qt holds, or the one a job Python made holds of itself; see
      '_shareAnew'. Qt keeps a weak pointer: the program holds the job for
      as long as another is to wait for it. None is passed on as no object.
    """
    #  void Qt3DCore::QAspectJob::removeDependency(QWeakPointer<QAspectJob>
    #      dependency)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore10QAspectJob16removeDependencyE12QWeakPointerIS0'
        '_E',
        self._sharedOf(dependency, 'Qt3DCore',
        'Qt3DCore_QAspectJob__qsp_Qt3DCore_QAspectJob'),
    )

  @AbstractCute
  def run(self) -> None:
    """
    Qt's 'void Qt3DCore::QAspectJob::run()', an abstract method: a class
    built on QAspectJob writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qaspectjob.html#run

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QAspectJob, as
      'super().run()': Qt has no 'run' of its own to run.
    """
    #  void Qt3DCore::QAspectJob::run()
    if self.uglySide.isOurs():
      infoSpec = """Qt's Qt3DCore::QAspectJob has no 'run' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN8Qt3DCore10QAspectJob3runEv')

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

  def _refuseCircle(self, dependency: Optional[QAspectJob]) -> None:
    """
    Looks whether a job this one shall wait for waits for this one itself:
    Qt starts neither where both are in one frame, and the frame never ends.
    Written by hand on 2026-12-22 (the ledger's P208).

    Parameters
    ----------

    dependency : Optional[QAspectJob]
      The job this one shall wait for. None waits for nothing.

    Raises
    ------

    ValueError
      It is this job, or one that waits for it, straight or by others.
    """
    if dependency is not self and self.uglySide.isOurs() and (
        not self.__smart_holds__):
      #  No other job was ever handed this one to wait for: it holds no
      #  pointer of itself; see '_shareAnew'. So a chain of jobs, each made
      #  to wait for the one before, is not gone through for each of them.
      return
    here, seen, left = self.uglySide.getAddress(), set(), [dependency]
    while left:
      job = left.pop()
      if job is None:
        continue
      address = job.uglySide.getAddress()
      if address == here:
        infoSpec = """This %s cannot wait for that %s, which waits for it
        already, or is the same: in one frame Qt would start neither, and
        wait for both for good."""
        info = infoSpec % (type(self).__name__, type(dependency).__name__)
        raise ValueError(' '.join(info.split()))
      if address not in seen:
        seen.add(address)
        left.extend(QAspectJob.dependencies(job))

  def _shareAnew(self, partName: str, tag: str) -> Optional[int]:
    """
    Gives the QSharedPointer<QAspectJob> a job Python made holds of itself,
    made at the first call, for a function of Qt that takes a weak pointer
    of the job, as 'addDependency'. None for a job Qt made, which holds one
    Qt gave; see 'CuteMixin._sharedOf'. Written by hand on 2026-12-22 (the
    ledger's P208).

    There is one of it for each job, as Qt tells two weak pointers apart by
    the pointer each was made of: so 'removeDependency' finds what
    'addDependency' put in. It removes nothing, and it goes with the cute
    job: a job that waits for it then waits for none, as in C++ once the
    last QSharedPointer of a job is gone. The pointers '_shareAspectJob'
    makes are others, which hold the cute job.

    Parameters
    ----------

    partName : str
      The part whose ritual file has the rituals of the pointer.

    tag : str
      The tag of those rituals.
    """
    if not self.uglySide.isOurs():
      return None
    holds = self.__smart_holds__ or dict()
    if tag in holds:
      return holds[tag]
    held = Rituals.callFrom(
        'Qt3DCore', 'ritual_cute_share_aspect_job',
        self.uglySide.getAddress(), None)
    return self._holdShared(partName, tag, held)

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
    if not job.uglySide.isOurs():
      #  A pointer of Qt the job holds, by any tag naming the same pointer.
      for key, pointer in (job.__smart_holds__ or dict()).items():
        if key.endswith('__qsp_Qt3DCore_QAspectJob'):
          return Rituals.callFrom(
              'Qt3DCore', 'ritual_cute_copy_aspect_job_pointer', pointer)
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
