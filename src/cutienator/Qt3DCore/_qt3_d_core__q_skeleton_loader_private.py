"""
Qt3DCore::QSkeletonLoaderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qskeletonloader_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DCore::QSkeletonLoaderPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSkeletonLoaderPrivate(Qt3DCore.QAbstractSkeletonPrivate):
  """
  The cute side of Qt's Qt3DCore::QSkeletonLoaderPrivate: a plain Python
  object standing in front of one C++ Qt3DCore::QSkeletonLoaderPrivate.

  It is built on the cute 'Qt3DCore::QAbstractSkeletonPrivate', as Qt's
  Qt3DCore::QSkeletonLoaderPrivate is built on Qt's
  Qt3DCore::QAbstractSkeletonPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QSkeletonLoaderPrivate that has a ritual
  and that Python can call so far, 3 names in all: 'setStatus',
  'setRootJoint', 'q_func'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Qt3DCore::QSkeletonLoaderPrivate that
  Python can read are attributes, 4 in all: 'm_source', 'm_createJoints',
  'm_status', 'm_rootJoint'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSkeletonLoader *Qt3DCore::QSkeletonLoaderPrivate::q_func()
    const': takes in Python what 'QSkeletonLoader
    *Qt3DCore::QSkeletonLoaderPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DCore::QSkeletonLoaderPrivate is created at the first use, not
    by 'Qt3DCore::QSkeletonLoaderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QSkeletonLoaderPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QSkeletonLoaderPrivate'

  #  A C++ Qt3DCore::QSkeletonLoaderPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QSkeletonLoaderPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QSkeletonLoaderPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_source = Field()
  m_createJoints = Field()
  m_status = Field()
  m_rootJoint = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl Qt3DCore::QSkeletonLoaderPrivate::m_source'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QSkeletonLoaderPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl Qt3DCore::QSkeletonLoaderPrivate::m_source
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore22QSkeletonLoaderPrivate8m_source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_createJoints.GET
  def _getM_createJoints(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DCore::QSkeletonLoaderPrivate::m_createJoints'.
    """
    #  reads the data member bool
    #      Qt3DCore::QSkeletonLoaderPrivate::m_createJoints
    return self.uglySide.call(
        'ritual_get_8Qt3DCore22QSkeletonLoaderPrivate14m_createJoints',
    )

  @m_status.GET
  def _getM_status(self) -> Qt3DCore.QSkeletonLoader.Status:
    """
    Reads Qt's data member 'Qt3DCore::QSkeletonLoader::Status
    Qt3DCore::QSkeletonLoaderPrivate::m_status'.
    """
    #  reads the data member QSkeletonLoader::Status
    #      Qt3DCore::QSkeletonLoaderPrivate::m_status
    return Qt3DCore.QSkeletonLoader.Status(self.uglySide.call(
        'ritual_get_8Qt3DCore22QSkeletonLoaderPrivate8m_status',
    ))

  @m_rootJoint.GET
  def _getM_rootJoint(self) -> Optional[Qt3DCore.QJoint]:
    """
    Reads Qt's data member 'Qt3DCore::QJoint *
    Qt3DCore::QSkeletonLoaderPrivate::m_rootJoint'.
    """
    #  reads the data member Qt3DCore::QJoint *
    #      Qt3DCore::QSkeletonLoaderPrivate::m_rootJoint
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore22QSkeletonLoaderPrivate11m_rootJoint',
    )
    return Qt3DCore.QJoint._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DCore::QSkeletonLoaderPrivate::m_source'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl Qt3DCore::QSkeletonLoaderPrivate::m_source
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QSkeletonLoaderPrivate8m_source',
        self._valueOf(value),
    )

  @m_createJoints.SET
  def _setM_createJoints(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DCore::QSkeletonLoaderPrivate::m_createJoints'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_createJoints', value, bool)
    #  writes the data member bool
    #      Qt3DCore::QSkeletonLoaderPrivate::m_createJoints
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QSkeletonLoaderPrivate14m_createJoints',
        value,
    )

  @m_status.SET
  def _setM_status(self, value: Qt3DCore.QSkeletonLoader.Status) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QSkeletonLoader::Status
    Qt3DCore::QSkeletonLoaderPrivate::m_status'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QSkeletonLoader.Status):
      raise TypeException('m_status', value, Qt3DCore.QSkeletonLoader.Status)
    #  writes the data member QSkeletonLoader::Status
    #      Qt3DCore::QSkeletonLoaderPrivate::m_status
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QSkeletonLoaderPrivate8m_status', value.value,
    )

  @m_rootJoint.SET
  def _setM_rootJoint(self, value: Qt3DCore.QJoint) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QJoint *
    Qt3DCore::QSkeletonLoaderPrivate::m_rootJoint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QJoint, NoneType)):
      raise TypeException('m_rootJoint', value, Qt3DCore.QJoint, NoneType)
    #  writes the data member Qt3DCore::QJoint *
    #      Qt3DCore::QSkeletonLoaderPrivate::m_rootJoint
    self.uglySide.call(
        'ritual_set_8Qt3DCore22QSkeletonLoaderPrivate11m_rootJoint',
        self._addressOf(value),
    )

  @overload(Qt3DCore.QSkeletonLoader.Status)
  def setStatus(self, status: Qt3DCore.QSkeletonLoader.Status) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QSkeletonLoaderPrivate::setStatus(QSkeletonLoader::Status
    status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qskeletonloaderprivate.html#setStatus

    Parameters
    ----------

    status : Qt3DCore.QSkeletonLoader.Status
      Passed on as its number.
    """
    #  void Qt3DCore::QSkeletonLoaderPrivate::setStatus(QSkeletonLoader::
    #      Status status)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore22QSkeletonLoaderPrivate9setStatusENS_15QSkeleto'
        'nLoader6StatusE',
        status.value,
    )

  @overload(WAIT['Qt3DCore.QJoint'])
  @overload(NoneType)
  def setRootJoint(self, rootJoint: Optional[Qt3DCore.QJoint]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QSkeletonLoaderPrivate::setRootJoint(QJoint
    *rootJoint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qskeletonloaderprivate.html#setRootJoint

    Parameters
    ----------

    rootJoint : Optional[Qt3DCore.QJoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QSkeletonLoaderPrivate::setRootJoint(QJoint *rootJoint)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore22QSkeletonLoaderPrivate12setRootJointEPNS_6QJoi'
        'ntE',
        self._addressOf(rootJoint),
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
    Notes what was given, for Qt's
    'Qt3DCore::QSkeletonLoaderPrivate::QSkeletonLoaderPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qskeletonloaderprivate.html
    """
    #  Qt3DCore::QSkeletonLoaderPrivate::QSkeletonLoaderPrivate()
    self._noteCreation(QSkeletonLoaderPrivate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore22QSkeletonLoaderPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DCore.QSkeletonLoader]:
    """
    Calls Qt's 'QSkeletonLoader *Qt3DCore::QSkeletonLoaderPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qskeletonloaderprivate.html#q_func

    Returns
    -------

    Optional[Qt3DCore.QSkeletonLoader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSkeletonLoader *Qt3DCore::QSkeletonLoaderPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore22QSkeletonLoaderPrivate6q_funcEv',
    )
    return Qt3DCore.QSkeletonLoader._cuteAt(address)
