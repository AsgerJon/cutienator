"""
Qt3DCore::QAspectJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/qaspectjob.h, Qt 6.12.0. Changes made here are lost.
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
  Python can call so far, 6 names in all: 'addDependency',
  'removeDependency', 'run', 'postFrame', 'isRequired', 'd_func'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DCore::QAspectJob that Python can read are attributes, 1 in all:
  'd_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QAspectJob::~QAspectJob()': the destructor: Python never
    removes a C++ Qt3DCore::QAspectJob.
  - Qt's 'const std::vector<QWeakPointer<QAspectJob>>
    &Qt3DCore::QAspectJob::dependencies() const': gives
    'std::vector<QWeakPointer<Qt3DCore::QAspectJob>>', which has no cute
    class yet.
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
  - Each name of Qt's Qt3DCore::QAspectJob that has no cute function yet,
    'dependencies', holds a function that raises 'NotImplementedError', and
    its docstring says why.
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

  @staticmethod
  def dependencies(*__, **_) -> Never:
    """
    Qt's 'const std::vector<QWeakPointer<QAspectJob>>
    &Qt3DCore::QAspectJob::dependencies() const': gives
    'std::vector<QWeakPointer<Qt3DCore::QAspectJob>>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'Qt3DCore.QAspectJob.dependencies' has no cute function yet. Qt's "
        "'const std::vector<QWeakPointer<QAspectJob>> "
        "&Qt3DCore::QAspectJob::dependencies() const': gives "
        "'std::vector<QWeakPointer<Qt3DCore::QAspectJob>>', which has no "
        "cute class yet.")
