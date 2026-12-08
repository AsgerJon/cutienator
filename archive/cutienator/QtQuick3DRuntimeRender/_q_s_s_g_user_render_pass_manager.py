"""
QSSGUserRenderPassManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssguserrenderpassmanager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGUserRenderPassManager to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhiTexture
  from . import QSSGManagedRhiTexture, QSSGRenderUserPass
  from . import QSSGRhiRenderableTextureV2
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiTexture = WAIT['QRhiTexture']
  QSSGManagedRhiTexture = WAIT['QSSGManagedRhiTexture']
  QSSGRenderUserPass = WAIT['QSSGRenderUserPass']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGUserRenderPassManager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGUserRenderPassManager: a plain Python object
  standing in front of one C++ QSSGUserRenderPassManager.

  What exists
  -----------

  Every function of Qt's QSSGUserRenderPassManager that has a ritual and that
  Python can call so far, 15 names in all: 'create', 'scheduleUserPass',
  'unscheduleUserPass', 'getOrCreateRenderableTexture',
  'getUserPassTexureResult', 'updateUserPassOrder', 'scheduledUserPasses',
  'releaseAll', 'unregisterManagedTexture', 'registerManagedTexture',
  'maxUserPassSlots', 'acquireUserPassSlot', 'resetForFrame', 'derefTexture',
  'refTexture'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QSSGUserRenderPassManager that Python can read are
  attributes, 4 in all: 'm_scheduledUserPasses', 'm_deferredReleaseTextures',
  'm_userPassSlotsUsed', 'm_passlistDirty'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGUserRenderPassManager::~QSSGUserRenderPassManager()': the
    destructor: Python never removes a C++ QSSGUserRenderPassManager.
  - Qt's 'bool QSSGUserRenderPassManager::derefTexture(const
    std::unique_ptr<QRhiTexture> &texture)': takes in Python what 'bool
    QSSGUserRenderPassManager::derefTexture(QRhiTexture *texture)' takes.
  - Qt's 'void QSSGUserRenderPassManager::refTexture(const
    std::unique_ptr<QRhiTexture> &texture)': takes in Python what 'void
    QSSGUserRenderPassManager::refTexture(QRhiTexture *texture)' takes.

  What has no ritual
  ------------------

  4 of the 23 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QSSGUserRenderPassManager is created at the first use, not by
    'QSSGUserRenderPassManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGUserRenderPassManager.
  """

  #  The enums Qt writes inside QSSGUserRenderPassManager, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Private(CuteNum, scoped=True):
    """
    The enum 'QSSGUserRenderPassManager::Private' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Initialize = Kee[int](0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def create() -> Optional[QSSGUserRenderPassManager]:
    """
    Calls Qt's 'std::shared_ptr<QSSGUserRenderPassManager>
    QSSGUserRenderPassManager::create()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html#create

    Returns
    -------

    Optional[QSSGUserRenderPassManager]
      The cute object the std::shared_ptr<QSSGUserRenderPassManager> Qt gave
      back points at, which holds a copy of it, so the object lives as long
      as Python holds it; None when it points at none.
    """
    #  std::shared_ptr<QSSGUserRenderPassManager>
    #      QSSGUserRenderPassManager::create()
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGUserRenderPassManager6createEv',
    )
    return QSSGUserRenderPassManager._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGUserRenderPassManager__ssp_QSSGUserRenderPassManager')

  @staticmethod
  def maxUserPassSlots() -> int:
    """
    Calls Qt's 'size_t QSSGUserRenderPassManager::maxUserPassSlots()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html#maxUserPassSlots
    """
    #  size_t QSSGUserRenderPassManager::maxUserPassSlots()
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGUserRenderPassManager16maxUserPassSlotsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGUserRenderPassManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGUserRenderPassManager, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_scheduledUserPasses = Field()
  m_deferredReleaseTextures = Field()
  m_userPassSlotsUsed = Field()
  m_passlistDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scheduledUserPasses.GET
  def _getM_scheduledUserPasses(self) -> QList[QSSGRenderUserPass]:
    """
    Reads Qt's data member 'QSSGUserRenderPassManager::UserPassSet
    QSSGUserRenderPassManager::m_scheduledUserPasses' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGUserRenderPassManager. It keeps this object alive while it is held.
    """
    #  reads the data member UserPassSet
    #      QSSGUserRenderPassManager::m_scheduledUserPasses
    address = self.uglySide.call(
        'ritual_get_25QSSGUserRenderPassManager21m_scheduledUserPasses',
    )
    from . import QSSGRenderUserPass
    return QList[QSSGRenderUserPass]._cuteInside(address, self)

  @m_deferredReleaseTextures.GET
  def _getM_deferredReleaseTextures(self) -> QSet[QRhiTexture]:
    """
    Reads Qt's data member
    'QSSGUserRenderPassManager::DeferredReleaseTextures
    QSSGUserRenderPassManager::m_deferredReleaseTextures' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGUserRenderPassManager. It keeps this object alive while it is
    held.
    """
    #  reads the data member DeferredReleaseTextures
    #      QSSGUserRenderPassManager::m_deferredReleaseTextures
    address = self.uglySide.call(
        'ritual_get_25QSSGUserRenderPassManager25m_deferredReleaseTextures',
    )
    from ..QtGui import QRhiTexture
    return QSet[QRhiTexture]._cuteInside(address, self)

  @m_userPassSlotsUsed.GET
  def _getM_userPassSlotsUsed(self) -> int:
    """
    Reads Qt's data member 'size_t
    QSSGUserRenderPassManager::m_userPassSlotsUsed'.
    """
    #  reads the data member size_t
    #      QSSGUserRenderPassManager::m_userPassSlotsUsed
    return self.uglySide.call(
        'ritual_get_25QSSGUserRenderPassManager19m_userPassSlotsUsed',
    )

  @m_passlistDirty.GET
  def _getM_passlistDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGUserRenderPassManager::m_passlistDirty'.
    """
    #  reads the data member bool QSSGUserRenderPassManager::m_passlistDirty
    return self.uglySide.call(
        'ritual_get_25QSSGUserRenderPassManager15m_passlistDirty',
    )

  @overload(QSSGRenderUserPass)
  def getUserPassTexureResult(
      self,
      userPass: QSSGRenderUserPass,
  ) -> Optional[QSSGRhiRenderableTextureV2]:
    """
    Calls Qt's 'QSSGRhiRenderableTextureV2Ptr
    QSSGUserRenderPassManager::getUserPassTexureResult(const
    QSSGRenderUserPass &userPass) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html

    Parameters
    ----------

    userPass : QSSGRenderUserPass
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSSGRhiRenderableTextureV2]
      The cute object the std::shared_ptr<QSSGRhiRenderableTextureV2> Qt gave
      back points at, which holds a copy of it, so the object lives as long
      as Python holds it; None when it points at none.
    """
    #  QSSGRhiRenderableTextureV2Ptr
    #      QSSGUserRenderPassManager::getUserPassTexureResult(const
    #      QSSGRenderUserPass &userPass) const
    address = self.uglySide.call(
        'ritual_ZNK25QSSGUserRenderPassManager23getUserPassTexureResultERK1'
        '8QSSGRenderUserPass',
        self._addressOf(userPass),
    )
    from . import QSSGRhiRenderableTextureV2
    return QSSGRhiRenderableTextureV2._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGUserRenderPassManager__ssp_QSSGRhiRenderableTextureV2')

  def scheduledUserPasses(self) -> QList[QSSGRenderUserPass]:
    """
    Calls Qt's 'const UserPassSet
    &QSSGUserRenderPassManager::scheduledUserPasses() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html#scheduledUserPasses

    Returns
    -------

    QList[QSSGRenderUserPass]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const UserPassSet &QSSGUserRenderPassManager::scheduledUserPasses()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK25QSSGUserRenderPassManager19scheduledUserPassesEv',
    )
    from . import QSSGRenderUserPass
    return QList[QSSGRenderUserPass]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scheduledUserPasses.SET
  def _setM_scheduledUserPasses(
      self,
      value: QList[QSSGRenderUserPass],
  ) -> None:
    """
    Writes Qt's data member 'QSSGUserRenderPassManager::UserPassSet
    QSSGUserRenderPassManager::m_scheduledUserPasses'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderUserPass
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderUserPass](value)
    if not isinstance(value, QList[QSSGRenderUserPass]):
      raise TypeException(
          'm_scheduledUserPasses', value, QList[QSSGRenderUserPass])
    #  writes the data member UserPassSet
    #      QSSGUserRenderPassManager::m_scheduledUserPasses
    self.uglySide.call(
        'ritual_set_25QSSGUserRenderPassManager21m_scheduledUserPasses',
        self._valueOf(value),
    )

  @m_deferredReleaseTextures.SET
  def _setM_deferredReleaseTextures(self, value: QSet[QRhiTexture]) -> None:
    """
    Writes Qt's data member
    'QSSGUserRenderPassManager::DeferredReleaseTextures
    QSSGUserRenderPassManager::m_deferredReleaseTextures'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if isinstance(value, (list, tuple)):
      value = QSet[QRhiTexture](value)
    if not isinstance(value, QSet[QRhiTexture]):
      raise TypeException(
          'm_deferredReleaseTextures', value, QSet[QRhiTexture])
    #  writes the data member DeferredReleaseTextures
    #      QSSGUserRenderPassManager::m_deferredReleaseTextures
    self.uglySide.call(
        'ritual_set_25QSSGUserRenderPassManager25m_deferredReleaseTextures',
        self._valueOf(value),
    )

  @m_userPassSlotsUsed.SET
  def _setM_userPassSlotsUsed(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t
    QSSGUserRenderPassManager::m_userPassSlotsUsed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_userPassSlotsUsed', value, int)
    #  writes the data member size_t
    #      QSSGUserRenderPassManager::m_userPassSlotsUsed
    self.uglySide.call(
        'ritual_set_25QSSGUserRenderPassManager19m_userPassSlotsUsed', value,
    )

  @m_passlistDirty.SET
  def _setM_passlistDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGUserRenderPassManager::m_passlistDirty'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_passlistDirty', value, bool)
    #  writes the data member bool QSSGUserRenderPassManager::m_passlistDirty
    self.uglySide.call(
        'ritual_set_25QSSGUserRenderPassManager15m_passlistDirty', value,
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

  @overload(Private)
  def __init__(self, a0: Private) -> None:
    """
    Notes what was given, for Qt's
    'QSSGUserRenderPassManager::QSSGUserRenderPassManager(Private a0)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html

    Parameters
    ----------

    a0 : Private
      Passed on as its number.
    """
    #  QSSGUserRenderPassManager::QSSGUserRenderPassManager(Private a0)
    self._noteCreation(QSSGUserRenderPassManager, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGUserRenderPassManagerC1ENS_7PrivateE',
        a0.value,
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

  @overload(QSSGRenderUserPass)
  @overload(NoneType)
  def scheduleUserPass(
      self,
      userPasses: Optional[QSSGRenderUserPass],
  ) -> None:
    """
    Calls Qt's 'void
    QSSGUserRenderPassManager::scheduleUserPass(QSSGRenderUserPass
    *userPasses)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html#scheduleUserPass

    Parameters
    ----------

    userPasses : Optional[QSSGRenderUserPass]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGUserRenderPassManager::scheduleUserPass(QSSGRenderUserPass
    #      *userPasses)
    self.uglySide.call(
        'ritual_ZN25QSSGUserRenderPassManager16scheduleUserPassEP18QSSGRend'
        'erUserPass',
        self._addressOf(userPasses),
    )

  @overload(QSSGRenderUserPass)
  @overload(NoneType)
  def unscheduleUserPass(
      self,
      userPasses: Optional[QSSGRenderUserPass],
  ) -> None:
    """
    Calls Qt's 'void QSSGUserRenderPassManager::unscheduleUserPass(const
    QSSGRenderUserPass *userPasses)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html#unscheduleUserPass

    Parameters
    ----------

    userPasses : Optional[QSSGRenderUserPass]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGUserRenderPassManager::unscheduleUserPass(const
    #      QSSGRenderUserPass *userPasses)
    self.uglySide.call(
        'ritual_ZN25QSSGUserRenderPassManager18unscheduleUserPassEPK18QSSGR'
        'enderUserPass',
        self._addressOf(userPasses),
    )

  @overload(QSSGRenderUserPass)
  def getOrCreateRenderableTexture(
      self,
      userPass: QSSGRenderUserPass,
  ) -> Optional[QSSGRhiRenderableTextureV2]:
    """
    Calls Qt's 'QSSGRhiRenderableTextureV2Ptr
    QSSGUserRenderPassManager::getOrCreateRenderableTexture(const
    QSSGRenderUserPass &userPass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html

    Parameters
    ----------

    userPass : QSSGRenderUserPass
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSSGRhiRenderableTextureV2]
      The cute object the std::shared_ptr<QSSGRhiRenderableTextureV2> Qt gave
      back points at, which holds a copy of it, so the object lives as long
      as Python holds it; None when it points at none.
    """
    #  QSSGRhiRenderableTextureV2Ptr
    #      QSSGUserRenderPassManager::getOrCreateRenderableTexture(const
    #      QSSGRenderUserPass &userPass)
    address = self.uglySide.call(
        'ritual_ZN25QSSGUserRenderPassManager28getOrCreateRenderableTexture'
        'ERK18QSSGRenderUserPass',
        self._addressOf(userPass),
    )
    from . import QSSGRhiRenderableTextureV2
    return QSSGRhiRenderableTextureV2._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGUserRenderPassManager__ssp_QSSGRhiRenderableTextureV2')

  @overload()
  @overload(bool)
  def updateUserPassOrder(self, forceUpdate: bool = False) -> None:
    """
    Calls Qt's 'void QSSGUserRenderPassManager::updateUserPassOrder(bool
    forceUpdate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html#updateUserPassOrder

    Parameters
    ----------

    forceUpdate : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSSGUserRenderPassManager::updateUserPassOrder(bool forceUpdate)
    self.uglySide.call(
        'ritual_ZN25QSSGUserRenderPassManager19updateUserPassOrderEb',
        forceUpdate,
    )

  def releaseAll(self) -> None:
    """
    Calls Qt's 'void QSSGUserRenderPassManager::releaseAll()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html#releaseAll
    """
    #  void QSSGUserRenderPassManager::releaseAll()
    self.uglySide.call('ritual_ZN25QSSGUserRenderPassManager10releaseAllEv')

  @overload(QSSGManagedRhiTexture)
  @overload(NoneType)
  def unregisterManagedTexture(
      self,
      textureWrapper: Optional[QSSGManagedRhiTexture],
  ) -> None:
    """
    Calls Qt's 'void
    QSSGUserRenderPassManager::unregisterManagedTexture(QSSGManagedRhiTexture
    *textureWrapper)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html

    Parameters
    ----------

    textureWrapper : Optional[QSSGManagedRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGUserRenderPassManager::unregisterManagedTexture(
    #      QSSGManagedRhiTexture *textureWrapper)
    self.uglySide.call(
        'ritual_ZN25QSSGUserRenderPassManager24unregisterManagedTextureEP21'
        'QSSGManagedRhiTexture',
        self._addressOf(textureWrapper),
    )

  @overload(QSSGManagedRhiTexture)
  @overload(NoneType)
  def registerManagedTexture(
      self,
      textureWrapper: Optional[QSSGManagedRhiTexture],
  ) -> None:
    """
    Calls Qt's 'void
    QSSGUserRenderPassManager::registerManagedTexture(QSSGManagedRhiTexture
    *textureWrapper)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html

    Parameters
    ----------

    textureWrapper : Optional[QSSGManagedRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGUserRenderPassManager::registerManagedTexture(
    #      QSSGManagedRhiTexture *textureWrapper)
    self.uglySide.call(
        'ritual_ZN25QSSGUserRenderPassManager22registerManagedTextureEP21QS'
        'SGManagedRhiTexture',
        self._addressOf(textureWrapper),
    )

  def acquireUserPassSlot(self) -> int:
    """
    Calls Qt's 'qsizetype QSSGUserRenderPassManager::acquireUserPassSlot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html#acquireUserPassSlot
    """
    #  qsizetype QSSGUserRenderPassManager::acquireUserPassSlot()
    return self.uglySide.call(
        'ritual_ZN25QSSGUserRenderPassManager19acquireUserPassSlotEv',
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void QSSGUserRenderPassManager::resetForFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html#resetForFrame
    """
    #  void QSSGUserRenderPassManager::resetForFrame()
    self.uglySide.call(
        'ritual_ZN25QSSGUserRenderPassManager13resetForFrameEv',
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def derefTexture(self, texture: Optional[QRhiTexture]) -> bool:
    """
    Calls Qt's 'bool QSSGUserRenderPassManager::derefTexture(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html#derefTexture

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSSGUserRenderPassManager::derefTexture(QRhiTexture *texture)
    return self.uglySide.call(
        'ritual_ZN25QSSGUserRenderPassManager12derefTextureEP11QRhiTexture',
        self._addressOf(texture),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def refTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QSSGUserRenderPassManager::refTexture(QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssguserrenderpassmanager.html#refTexture

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGUserRenderPassManager::refTexture(QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN25QSSGUserRenderPassManager10refTextureEP11QRhiTexture',
        self._addressOf(texture),
    )
