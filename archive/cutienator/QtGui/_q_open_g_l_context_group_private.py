"""
QOpenGLContextGroupPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qopenglcontext_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QOpenGLContextGroupPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QOpenGLContext, QOpenGLContextGroup
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLContextGroupPrivate(QObjectPrivate):
  """
  The cute side of Qt's QOpenGLContextGroupPrivate: a plain Python object
  standing in front of one C++ QOpenGLContextGroupPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QOpenGLContextGroupPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGLContextGroupPrivate that has a ritual and
  that Python can call so far, 5 names in all: 'q_func', 'addContext',
  'removeContext', 'cleanup', 'deletePendingResources'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QOpenGLContextGroupPrivate that Python can read are attributes, 6 in all:
  'm_context', 'm_shares', 'm_resources', 'm_refs', 'm_sharedResources',
  'm_pendingDeletion'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOpenGLContextGroup *QOpenGLContextGroupPrivate::q_func()
    const': takes in Python what 'QOpenGLContextGroup
    *QOpenGLContextGroupPrivate::q_func()' takes.
  - Qt's 'QOpenGLContextGroupPrivate::~QOpenGLContextGroupPrivate()': the
    destructor: Python never removes a C++ QOpenGLContextGroupPrivate.

  What to expect
  --------------

  - The C++ QOpenGLContextGroupPrivate is created at the first use, not by
    'QOpenGLContextGroupPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLContextGroupPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLContextGroupPrivate'

  #  A C++ QOpenGLContextGroupPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLContextGroupPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLContextGroupPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_context = Field()
  m_shares = Field()
  m_resources = Field()
  m_refs = Field()
  m_sharedResources = Field()
  m_pendingDeletion = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.GET
  def _getM_context(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext *
    QOpenGLContextGroupPrivate::m_context'.
    """
    #  reads the data member QOpenGLContext *
    #      QOpenGLContextGroupPrivate::m_context
    address = self.uglySide.call(
        'ritual_get_26QOpenGLContextGroupPrivate9m_context',
    )
    from . import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @m_shares.GET
  def _getM_shares(self) -> QList[QOpenGLContext]:
    """
    Reads Qt's data member 'QList<QOpenGLContext *>
    QOpenGLContextGroupPrivate::m_shares' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QOpenGLContextGroupPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QOpenGLContext *>
    #      QOpenGLContextGroupPrivate::m_shares
    address = self.uglySide.call(
        'ritual_get_26QOpenGLContextGroupPrivate8m_shares',
    )
    from . import QOpenGLContext
    return QList[QOpenGLContext]._cuteInside(address, self)

  @m_resources.GET
  def _getM_resources(
      self,
  ) -> QHash[QOpenGLMultiGroupSharedResource, QOpenGLSharedResource]:
    """
    Reads Qt's data member 'QHash<QOpenGLMultiGroupSharedResource *,
    QOpenGLSharedResource *> QOpenGLContextGroupPrivate::m_resources' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QOpenGLContextGroupPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QHash<QOpenGLMultiGroupSharedResource *,
    #      QOpenGLSharedResource *> QOpenGLContextGroupPrivate::m_resources
    address = self.uglySide.call(
        'ritual_get_26QOpenGLContextGroupPrivate11m_resources',
    )
    from . import QOpenGLSharedResource
    return QHash[QOpenGLMultiGroupSharedResource, QOpenGLSharedResource]._cuteInside(address, self)

  @m_refs.GET
  def _getM_refs(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QOpenGLContextGroupPrivate::m_refs' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QOpenGLContextGroupPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAtomicInt QOpenGLContextGroupPrivate::m_refs
    address = self.uglySide.call(
        'ritual_get_26QOpenGLContextGroupPrivate6m_refs',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @m_sharedResources.GET
  def _getM_sharedResources(self) -> QList[QOpenGLSharedResource]:
    """
    Reads Qt's data member 'QList<QOpenGLSharedResource *>
    QOpenGLContextGroupPrivate::m_sharedResources' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpenGLContextGroupPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QOpenGLSharedResource *>
    #      QOpenGLContextGroupPrivate::m_sharedResources
    address = self.uglySide.call(
        'ritual_get_26QOpenGLContextGroupPrivate17m_sharedResources',
    )
    from . import QOpenGLSharedResource
    return QList[QOpenGLSharedResource]._cuteInside(address, self)

  @m_pendingDeletion.GET
  def _getM_pendingDeletion(self) -> QList[QOpenGLSharedResource]:
    """
    Reads Qt's data member 'QList<QOpenGLSharedResource *>
    QOpenGLContextGroupPrivate::m_pendingDeletion' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpenGLContextGroupPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QOpenGLSharedResource *>
    #      QOpenGLContextGroupPrivate::m_pendingDeletion
    address = self.uglySide.call(
        'ritual_get_26QOpenGLContextGroupPrivate17m_pendingDeletion',
    )
    from . import QOpenGLSharedResource
    return QList[QOpenGLSharedResource]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.SET
  def _setM_context(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext *
    QOpenGLContextGroupPrivate::m_context'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException('m_context', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext *
    #      QOpenGLContextGroupPrivate::m_context
    self.uglySide.call(
        'ritual_set_26QOpenGLContextGroupPrivate9m_context',
        self._addressOf(value),
    )

  @m_shares.SET
  def _setM_shares(self, value: QList[QOpenGLContext]) -> None:
    """
    Writes Qt's data member 'QList<QOpenGLContext *>
    QOpenGLContextGroupPrivate::m_shares'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QOpenGLContext
    if isinstance(value, (list, tuple)):
      value = QList[QOpenGLContext](value)
    if not isinstance(value, QList[QOpenGLContext]):
      raise TypeException('m_shares', value, QList[QOpenGLContext])
    #  writes the data member QList<QOpenGLContext *>
    #      QOpenGLContextGroupPrivate::m_shares
    self.uglySide.call(
        'ritual_set_26QOpenGLContextGroupPrivate8m_shares',
        self._valueOf(value),
    )

  @m_resources.SET
  def _setM_resources(
      self,
      value: QHash[QOpenGLMultiGroupSharedResource, QOpenGLSharedResource],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QOpenGLMultiGroupSharedResource *,
    QOpenGLSharedResource *> QOpenGLContextGroupPrivate::m_resources'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLSharedResource
    if isinstance(value, (list, tuple)):
      value = QHash[QOpenGLMultiGroupSharedResource, QOpenGLSharedResource](value)
    if not isinstance(value, QHash[QOpenGLMultiGroupSharedResource, QOpenGLSharedResource]):
      raise TypeException(
          'm_resources', value, QHash[QOpenGLMultiGroupSharedResource, QOpenGLSharedResource])
    #  writes the data member QHash<QOpenGLMultiGroupSharedResource *,
    #      QOpenGLSharedResource *> QOpenGLContextGroupPrivate::m_resources
    self.uglySide.call(
        'ritual_set_26QOpenGLContextGroupPrivate11m_resources',
        self._valueOf(value),
    )

  @m_refs.SET
  def _setM_refs(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QOpenGLContextGroupPrivate::m_refs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('m_refs', value, QAtomicInt)
    #  writes the data member QAtomicInt QOpenGLContextGroupPrivate::m_refs
    self.uglySide.call(
        'ritual_set_26QOpenGLContextGroupPrivate6m_refs',
        self._valueOf(value),
    )

  @m_sharedResources.SET
  def _setM_sharedResources(
      self,
      value: QList[QOpenGLSharedResource],
  ) -> None:
    """
    Writes Qt's data member 'QList<QOpenGLSharedResource *>
    QOpenGLContextGroupPrivate::m_sharedResources'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLSharedResource
    if isinstance(value, (list, tuple)):
      value = QList[QOpenGLSharedResource](value)
    if not isinstance(value, QList[QOpenGLSharedResource]):
      raise TypeException(
          'm_sharedResources', value, QList[QOpenGLSharedResource])
    #  writes the data member QList<QOpenGLSharedResource *>
    #      QOpenGLContextGroupPrivate::m_sharedResources
    self.uglySide.call(
        'ritual_set_26QOpenGLContextGroupPrivate17m_sharedResources',
        self._valueOf(value),
    )

  @m_pendingDeletion.SET
  def _setM_pendingDeletion(
      self,
      value: QList[QOpenGLSharedResource],
  ) -> None:
    """
    Writes Qt's data member 'QList<QOpenGLSharedResource *>
    QOpenGLContextGroupPrivate::m_pendingDeletion'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLSharedResource
    if isinstance(value, (list, tuple)):
      value = QList[QOpenGLSharedResource](value)
    if not isinstance(value, QList[QOpenGLSharedResource]):
      raise TypeException(
          'm_pendingDeletion', value, QList[QOpenGLSharedResource])
    #  writes the data member QList<QOpenGLSharedResource *>
    #      QOpenGLContextGroupPrivate::m_pendingDeletion
    self.uglySide.call(
        'ritual_set_26QOpenGLContextGroupPrivate17m_pendingDeletion',
        self._valueOf(value),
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
    'QOpenGLContextGroupPrivate::QOpenGLContextGroupPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextgroupprivate.html
    """
    #  QOpenGLContextGroupPrivate::QOpenGLContextGroupPrivate()
    self._noteCreation(QOpenGLContextGroupPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN26QOpenGLContextGroupPrivateC1Ev',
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

  def q_func(self) -> Optional[QOpenGLContextGroup]:
    """
    Calls Qt's 'QOpenGLContextGroup *QOpenGLContextGroupPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextgroupprivate.html#q_func

    Returns
    -------

    Optional[QOpenGLContextGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContextGroup *QOpenGLContextGroupPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QOpenGLContextGroupPrivate6q_funcEv',
    )
    from . import QOpenGLContextGroup
    return QOpenGLContextGroup._cuteAt(address)

  @overload(QOpenGLContext)
  @overload(NoneType)
  def addContext(self, ctx: Optional[QOpenGLContext]) -> None:
    """
    Calls Qt's 'void QOpenGLContextGroupPrivate::addContext(QOpenGLContext
    *ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextgroupprivate.html#addContext

    Parameters
    ----------

    ctx : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLContextGroupPrivate::addContext(QOpenGLContext *ctx)
    self.uglySide.call(
        'ritual_ZN26QOpenGLContextGroupPrivate10addContextEP14QOpenGLContex'
        't',
        self._addressOf(ctx),
    )

  @overload(QOpenGLContext)
  @overload(NoneType)
  def removeContext(self, ctx: Optional[QOpenGLContext]) -> None:
    """
    Calls Qt's 'void QOpenGLContextGroupPrivate::removeContext(QOpenGLContext
    *ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextgroupprivate.html#removeContext

    Parameters
    ----------

    ctx : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLContextGroupPrivate::removeContext(QOpenGLContext *ctx)
    self.uglySide.call(
        'ritual_ZN26QOpenGLContextGroupPrivate13removeContextEP14QOpenGLCon'
        'text',
        self._addressOf(ctx),
    )

  def cleanup(self) -> None:
    """
    Calls Qt's 'void QOpenGLContextGroupPrivate::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextgroupprivate.html#cleanup
    """
    #  void QOpenGLContextGroupPrivate::cleanup()
    self.uglySide.call('ritual_ZN26QOpenGLContextGroupPrivate7cleanupEv')

  @overload(QOpenGLContext)
  @overload(NoneType)
  def deletePendingResources(self, ctx: Optional[QOpenGLContext]) -> None:
    """
    Calls Qt's 'void
    QOpenGLContextGroupPrivate::deletePendingResources(QOpenGLContext *ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextgroupprivate.html

    Parameters
    ----------

    ctx : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLContextGroupPrivate::deletePendingResources(QOpenGLContext
    #      *ctx)
    self.uglySide.call(
        'ritual_ZN26QOpenGLContextGroupPrivate22deletePendingResourcesEP14Q'
        'OpenGLContext',
        self._addressOf(ctx),
    )
