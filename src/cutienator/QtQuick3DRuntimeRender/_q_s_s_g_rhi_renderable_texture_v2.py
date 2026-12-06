"""
QSSGRhiRenderableTextureV2 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiRenderableTextureV2 to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtGui import QRhiTextureRenderTarget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
  from ..QtGui import QRhi, QRhiRenderBuffer, QRhiRenderPassDescriptor
  from ..QtGui import QRhiTextureRenderTargetDescription
  from . import QSSGUserRenderPassManager
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QRhi = WAIT['QRhi']
  QRhiTextureRenderTargetDescription = WAIT['QRhiTextureRenderTargetDescription']
  QSSGUserRenderPassManager = WAIT['QSSGUserRenderPassManager']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRhiRenderableTextureV2(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiRenderableTextureV2: a plain Python object
  standing in front of one C++ QSSGRhiRenderableTextureV2.

  What exists
  -----------

  Every function of Qt's QSSGRhiRenderableTextureV2 that has a ritual and
  that Python can call so far, 11 names in all: 'setDescription', 'setName',
  'getName', 'getDepthStencil', 'getRenderPassDescriptor', 'getRenderTarget',
  'colorAttachmentCount', 'isValid', 'resetRenderTarget', 'reset',
  'invalidate'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QSSGRhiRenderableTextureV2 that Python can read are
  attributes, 3 in all: 'm_manager', 'rtName', 'dirty'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiRenderableTextureV2::~QSSGRhiRenderableTextureV2()': the
    destructor: Python never removes a C++ QSSGRhiRenderableTextureV2.
  - Qt's 'const QSSGManagedRhiTexturePtr
    &QSSGRhiRenderableTextureV2::getDepthTexture() const': gives
    'std::unique_ptr<QSSGManagedRhiTexture>', which has no cute class yet.
  - Qt's 'const QSSGManagedRhiTexturePtr
    &QSSGRhiRenderableTextureV2::getColorTexture(int index) const': gives
    'std::unique_ptr<QSSGManagedRhiTexture>', which has no cute class yet.
  - Qt's 'writes the data member std::shared_ptr<QSSGUserRenderPassManager>
    QSSGRhiRenderableTextureV2::m_manager': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 16 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QSSGRhiRenderableTextureV2 is created at the first use, not by
    'QSSGRhiRenderableTextureV2(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRhiRenderableTextureV2.
  - Each name of Qt's QSSGRhiRenderableTextureV2 that has no cute function
    yet, 'finialize', 'getColorTexture', 'getDepthTexture', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSSGRhiRenderableTextureV2, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Dirty(CuteNum):
    """
    The enum 'QSSGRhiRenderableTextureV2::Dirty' of Qt, with the 3 names Qt
    gives in it.
    """

    ColorTextureDirty = Kee[int](1)
    DepthStencilDirty = Kee[int](2)
    DepthTextureDirty = Kee[int](4)

  class Private(CuteNum, scoped=True):
    """
    The enum 'QSSGRhiRenderableTextureV2::Private' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Initialize = Kee[int](0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiRenderableTextureV2'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiRenderableTextureV2, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_manager = Field()
  rtName = Field()
  dirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(self) -> Optional[QSSGUserRenderPassManager]:
    """
    Reads Qt's data member 'std::shared_ptr<QSSGUserRenderPassManager>
    QSSGRhiRenderableTextureV2::m_manager'.
    """
    #  reads the data member std::shared_ptr<QSSGUserRenderPassManager>
    #      QSSGRhiRenderableTextureV2::m_manager
    address = self.uglySide.call(
        'ritual_get_26QSSGRhiRenderableTextureV29m_manager',
    )
    from . import QSSGUserRenderPassManager
    return QSSGUserRenderPassManager._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRhiRenderableTextureV2__ssp_QSSGUserRenderPassManager')

  @rtName.GET
  def _getRtName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGRhiRenderableTextureV2::rtName' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRhiRenderableTextureV2. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSSGRhiRenderableTextureV2::rtName
    address = self.uglySide.call(
        'ritual_get_26QSSGRhiRenderableTextureV26rtName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @dirty.GET
  def _getDirty(self) -> int:
    """
    Reads Qt's data member 'QSSGRhiRenderableTextureV2::DirtyT
    QSSGRhiRenderableTextureV2::dirty'.
    """
    #  reads the data member DirtyT QSSGRhiRenderableTextureV2::dirty
    return self.uglySide.call(
        'ritual_get_26QSSGRhiRenderableTextureV25dirty',
    )

  def getName(self) -> QByteArray:
    """
    Calls Qt's 'const QByteArray &QSSGRhiRenderableTextureV2::getName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexturev2.html#getName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  const QByteArray &QSSGRhiRenderableTextureV2::getName() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRhiRenderableTextureV27getNameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def getDepthStencil(self) -> Optional[QRhiRenderBuffer]:
    """
    Calls Qt's 'const std::unique_ptr<QRhiRenderBuffer>
    &QSSGRhiRenderableTextureV2::getDepthStencil() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexturev2.html#getDepthStencil

    Returns
    -------

    Optional[QRhiRenderBuffer]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QRhiRenderBuffer>
    #      &QSSGRhiRenderableTextureV2::getDepthStencil() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRhiRenderableTextureV215getDepthStencilEv',
    )
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  def getRenderPassDescriptor(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Calls Qt's 'const std::unique_ptr<QRhiRenderPassDescriptor>
    &QSSGRhiRenderableTextureV2::getRenderPassDescriptor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexturev2.html

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QRhiRenderPassDescriptor>
    #      &QSSGRhiRenderableTextureV2::getRenderPassDescriptor() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRhiRenderableTextureV223getRenderPassDescriptorEv',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  def getRenderTarget(self) -> Optional[QRhiTextureRenderTarget]:
    """
    Calls Qt's 'const std::unique_ptr<QRhiTextureRenderTarget>
    &QSSGRhiRenderableTextureV2::getRenderTarget() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexturev2.html#getRenderTarget

    Returns
    -------

    Optional[QRhiTextureRenderTarget]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QRhiTextureRenderTarget>
    #      &QSSGRhiRenderableTextureV2::getRenderTarget() const
    address = self.uglySide.call(
        'ritual_ZNK26QSSGRhiRenderableTextureV215getRenderTargetEv',
    )
    return QRhiTextureRenderTarget._cuteAt(address)

  def colorAttachmentCount(self) -> int:
    """
    Calls Qt's 'size_t QSSGRhiRenderableTextureV2::colorAttachmentCount()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexturev2.html
    """
    #  size_t QSSGRhiRenderableTextureV2::colorAttachmentCount() const
    return self.uglySide.call(
        'ritual_ZNK26QSSGRhiRenderableTextureV220colorAttachmentCountEv',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QSSGRhiRenderableTextureV2::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexturev2.html#isValid
    """
    #  bool QSSGRhiRenderableTextureV2::isValid() const
    return self.uglySide.call(
        'ritual_ZNK26QSSGRhiRenderableTextureV27isValidEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rtName.SET
  def _setRtName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGRhiRenderableTextureV2::rtName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('rtName', value, QByteArray)
    #  writes the data member QByteArray QSSGRhiRenderableTextureV2::rtName
    self.uglySide.call(
        'ritual_set_26QSSGRhiRenderableTextureV26rtName',
        self._valueOf(value),
    )

  @dirty.SET
  def _setDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRhiRenderableTextureV2::DirtyT
    QSSGRhiRenderableTextureV2::dirty'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dirty', value, int)
    #  writes the data member DirtyT QSSGRhiRenderableTextureV2::dirty
    self.uglySide.call(
        'ritual_set_26QSSGRhiRenderableTextureV25dirty', value,
    )

  @overload(QRhi, QRhiTextureRenderTargetDescription)
  @overload(NoneType, QRhiTextureRenderTargetDescription)
  @overload(
      QRhi, QRhiTextureRenderTargetDescription,
      QRhiTextureRenderTarget.Flags,
  )
  @overload(
      NoneType, QRhiTextureRenderTargetDescription,
      QRhiTextureRenderTarget.Flags,
  )
  def setDescription(
      self,
      rhi: Optional[QRhi],
      rtDesc: QRhiTextureRenderTargetDescription,
      flags: QRhiTextureRenderTarget.Flags = QRhiTextureRenderTarget.Flags(),
  ) -> None:
    """
    Calls Qt's 'void QSSGRhiRenderableTextureV2::setDescription(QRhi *rhi,
    QRhiTextureRenderTargetDescription rtDesc, QRhiTextureRenderTarget::Flags
    a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexturev2.html#setDescription

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rtDesc : QRhiTextureRenderTargetDescription
      Passed on as a value: Qt reads the C++
      QRhiTextureRenderTargetDescription, which stays Python's own.

    flags : QRhiTextureRenderTarget.Flags
      Passed on as its number. May be left out, as in Qt: it is then
      QRhiTextureRenderTarget.Flags().
    """
    #  void QSSGRhiRenderableTextureV2::setDescription(QRhi *rhi,
    #      QRhiTextureRenderTargetDescription rtDesc,
    #      QRhiTextureRenderTarget::Flags a2)
    self.uglySide.call(
        'ritual_ZN26QSSGRhiRenderableTextureV214setDescriptionEP4QRhi34QRhi'
        'TextureRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4F'
        'lagEE',
        self._addressOf(rhi), self._valueOf(rtDesc), flags.value,
    )

  @overload(QByteArray)
  def setName(self, name: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGRhiRenderableTextureV2::setName(const QByteArray
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexturev2.html#setName

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGRhiRenderableTextureV2::setName(const QByteArray &name)
    self.uglySide.call(
        'ritual_ZN26QSSGRhiRenderableTextureV27setNameERK10QByteArray',
        self._valueOf(name),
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

  @overload(QSSGUserRenderPassManager, Private)
  @overload(NoneType, Private)
  def __init__(
      self,
      manager: Optional[QSSGUserRenderPassManager],
      a1: Private,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiRenderableTextureV2::QSSGRhiRenderableTextureV2(const
    std::shared_ptr<QSSGUserRenderPassManager> &manager, Private a1)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexturev2.html

    Parameters
    ----------

    manager : Optional[QSSGUserRenderPassManager]
      Passed on as a std::shared_ptr<QSSGUserRenderPassManager> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.

    a1 : Private
      Passed on as its number.
    """
    #  QSSGRhiRenderableTextureV2::QSSGRhiRenderableTextureV2(const
    #      std::shared_ptr<QSSGUserRenderPassManager> &manager, Private a1)
    self._noteCreation(QSSGRhiRenderableTextureV2, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGRhiRenderableTextureV2C1ERKSt10shared_ptrI25QSSGUse'
        'rRenderPassManagerENS_7PrivateE',
        self._sharedOf(manager, 'QtQuick3DRuntimeRender',
        'QSSGRhiRenderableTextureV2__ssp_QSSGUserRenderPassManager'),
        a1.value,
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

  def resetRenderTarget(self) -> None:
    """
    Calls Qt's 'void QSSGRhiRenderableTextureV2::resetRenderTarget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexturev2.html#resetRenderTarget
    """
    #  void QSSGRhiRenderableTextureV2::resetRenderTarget()
    self.uglySide.call(
        'ritual_ZN26QSSGRhiRenderableTextureV217resetRenderTargetEv',
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QSSGRhiRenderableTextureV2::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexturev2.html#reset
    """
    #  void QSSGRhiRenderableTextureV2::reset()
    self.uglySide.call('ritual_ZN26QSSGRhiRenderableTextureV25resetEv')

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QSSGRhiRenderableTextureV2::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhirenderabletexturev2.html#invalidate
    """
    #  void QSSGRhiRenderableTextureV2::invalidate()
    self.uglySide.call('ritual_ZN26QSSGRhiRenderableTextureV210invalidateEv')

  @staticmethod
  def finialize(*__, **_) -> Never:
    """
    Qt's 'void QSSGRhiRenderableTextureV2::finialize(QRhi *rhi)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QSSGRhiRenderableTextureV2.finialize' has no cute function yet. "
        "Qt's 'void QSSGRhiRenderableTextureV2::finialize(QRhi *rhi)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def getColorTexture(*__, **_) -> Never:
    """
    Qt's 'const QSSGManagedRhiTexturePtr
    &QSSGRhiRenderableTextureV2::getColorTexture(int index) const': gives
    'std::unique_ptr<QSSGManagedRhiTexture>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRhiRenderableTextureV2.getColorTexture' has no cute function "
        "yet. Qt's 'const QSSGManagedRhiTexturePtr "
        "&QSSGRhiRenderableTextureV2::getColorTexture(int index) const': "
        "gives 'std::unique_ptr<QSSGManagedRhiTexture>', which has no cute "
        "class yet.")

  @staticmethod
  def getDepthTexture(*__, **_) -> Never:
    """
    Qt's 'const QSSGManagedRhiTexturePtr
    &QSSGRhiRenderableTextureV2::getDepthTexture() const': gives
    'std::unique_ptr<QSSGManagedRhiTexture>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGRhiRenderableTextureV2.getDepthTexture' has no cute function "
        "yet. Qt's 'const QSSGManagedRhiTexturePtr "
        "&QSSGRhiRenderableTextureV2::getDepthTexture() const': gives "
        "'std::unique_ptr<QSSGManagedRhiTexture>', which has no cute class "
        "yet.")
