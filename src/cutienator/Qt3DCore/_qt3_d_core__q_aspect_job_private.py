"""
Qt3DCore::QAspectJobPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qaspectjob_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DCore::QAspectJobPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAspectJobPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QAspectJobPrivate: a plain Python object
  standing in front of one C++ Qt3DCore::QAspectJobPrivate.

  C++ hands a Qt3DCore::QAspectJobPrivate around as a copy, so every C++
  Qt3DCore::QAspectJobPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QAspectJobPrivate that has a ritual and
  that Python can call so far, 4 names in all: 'get', 'isRequired',
  'postFrame', 'clearDependencies'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's Qt3DCore::QAspectJobPrivate that
  Python can read are attributes, 2 in all: 'm_jobId', 'm_jobName'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QAspectJobPrivate::~QAspectJobPrivate()': the destructor:
    Python removes its C++ Qt3DCore::QAspectJobPrivate by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::QAspectJobPrivate is created at the first use, not by
    'Qt3DCore::QAspectJobPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::QAspectJobPrivate back gives a copy the
    ritual made for Python, in a new cute Qt3DCore::QAspectJobPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DCore.QAspectJob'])
  @overload(NoneType)
  def get(job: Optional[Qt3DCore.QAspectJob]) -> Optional[QAspectJobPrivate]:
    """
    Calls Qt's 'QAspectJobPrivate
    *Qt3DCore::QAspectJobPrivate::get(QAspectJob *job)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectjobprivate.html#get

    Parameters
    ----------

    job : Optional[Qt3DCore.QAspectJob]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QAspectJobPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAspectJobPrivate *Qt3DCore::QAspectJobPrivate::get(QAspectJob *job)
    address = Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore17QAspectJobPrivate3getEPNS_10QAspectJobE',
        CuteMixin._addressOf(job),
    )
    return QAspectJobPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QAspectJobPrivate'

  #  A C++ Qt3DCore::QAspectJobPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QAspectJobPrivate'

  #  The functions Qt calls itself that Qt3DCore::QAspectJobPrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'isRequired': (
          ('_ZNK8Qt3DCore17QAspectJobPrivate10isRequiredEv',
           ('bool', 'number', ''),
           ()),
      ),
      'postFrame': (
          ('_ZN8Qt3DCore17QAspectJobPrivate9postFrameEPNS_14QAspectManagerE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'Qt3DCore:Qt3DCore.QAspectManager'),
           )),
      ),
  }

  #  Qt's '~Qt3DCore::QAspectJobPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DCore::QAspectJobPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore17QAspectJobPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QAspectJobPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_jobId = Field()
  m_jobName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_jobId.GET
  def _getM_jobId(self) -> Qt3DCore.JobId:
    """
    Reads Qt's data member 'Qt3DCore::JobId
    Qt3DCore::QAspectJobPrivate::m_jobId' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Qt3DCore::QAspectJobPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member JobId Qt3DCore::QAspectJobPrivate::m_jobId
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore17QAspectJobPrivate7m_jobId',
    )
    return Qt3DCore.JobId._cuteInside(address, self)

  @m_jobName.GET
  def _getM_jobName(self) -> str:
    """
    Reads Qt's data member 'QString Qt3DCore::QAspectJobPrivate::m_jobName'.
    """
    #  reads the data member QString Qt3DCore::QAspectJobPrivate::m_jobName
    return self.uglySide.call(
        'ritual_get_8Qt3DCore17QAspectJobPrivate9m_jobName',
    )

  def isRequired(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::QAspectJobPrivate::isRequired() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectjobprivate.html#isRequired
    """
    #  bool Qt3DCore::QAspectJobPrivate::isRequired() const
    ritual = 'ritual_ZNK8Qt3DCore17QAspectJobPrivate10isRequiredEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK8Qt3DCore17QAspectJobPrivate10isRequiredEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_jobId.SET
  def _setM_jobId(self, value: Qt3DCore.JobId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::JobId
    Qt3DCore::QAspectJobPrivate::m_jobId'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.JobId):
      raise TypeException('m_jobId', value, Qt3DCore.JobId)
    #  writes the data member JobId Qt3DCore::QAspectJobPrivate::m_jobId
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QAspectJobPrivate7m_jobId',
        self._valueOf(value),
    )

  @m_jobName.SET
  def _setM_jobName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString Qt3DCore::QAspectJobPrivate::m_jobName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_jobName', value, str)
    #  writes the data member QString Qt3DCore::QAspectJobPrivate::m_jobName
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QAspectJobPrivate9m_jobName', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAspectJobPrivate:
    """
    Gives a new Qt3DCore::QAspectJobPrivate made by Qt's copy constructor: a
    C++ Qt3DCore::QAspectJobPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QAspectJobPrivate(self)

  def __deepcopy__(self, memo: dict) -> QAspectJobPrivate:
    """As '__copy__': C++ copies a Qt3DCore::QAspectJobPrivate whole."""
    return QAspectJobPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QAspectJobPrivate::QAspectJobPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectjobprivate.html#QAspectJobPrivate
    """
    #  Qt3DCore::QAspectJobPrivate::QAspectJobPrivate()
    self._noteCreation(QAspectJobPrivate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore17QAspectJobPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAspectJobPrivate) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QAspectJobPrivate::QAspectJobPrivate(const
    Qt3DCore::QAspectJobPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectjobprivate.html#QAspectJobPrivate

    Parameters
    ----------

    other : QAspectJobPrivate
      Passed on as a value: Qt reads the C++ Qt3DCore::QAspectJobPrivate,
      which stays Python's own.
    """
    #  Qt3DCore::QAspectJobPrivate::QAspectJobPrivate(const
    #      Qt3DCore::QAspectJobPrivate &other)
    self._noteCreation(QAspectJobPrivate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore17QAspectJobPrivateC1ERKS0_',
        self._valueOf(other),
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

  @overload(WAIT['Qt3DCore.QAspectManager'])
  @overload(NoneType)
  def postFrame(
      self,
      aspectManager: Optional[Qt3DCore.QAspectManager],
  ) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectJobPrivate::postFrame(QAspectManager
    *aspectManager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectjobprivate.html#postFrame

    Parameters
    ----------

    aspectManager : Optional[Qt3DCore.QAspectManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QAspectJobPrivate::postFrame(QAspectManager
    #      *aspectManager)
    ritual = (
        'ritual_ZN8Qt3DCore17QAspectJobPrivate9postFrameEPNS_14QAspectManag'
        'erE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN8Qt3DCore17QAspectJobPrivate9postFrameEPNS_14QAspec'
          'tManagerE')
    self.uglySide.call(ritual, self._addressOf(aspectManager))

  def clearDependencies(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectJobPrivate::clearDependencies()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectjobprivate.html#clearDependencies
    """
    #  void Qt3DCore::QAspectJobPrivate::clearDependencies()
    self.uglySide.call(
        'ritual_ZN8Qt3DCore17QAspectJobPrivate17clearDependenciesEv',
    )
