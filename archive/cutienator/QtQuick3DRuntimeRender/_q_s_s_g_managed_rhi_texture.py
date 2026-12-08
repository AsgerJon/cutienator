"""
QSSGManagedRhiTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGManagedRhiTexture to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QRhiTexture
  from . import QSSGUserRenderPassManager
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiTexture = WAIT['QRhiTexture']
  QSSGUserRenderPassManager = WAIT['QSSGUserRenderPassManager']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGManagedRhiTexture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGManagedRhiTexture: a plain Python object standing
  in front of one C++ QSSGManagedRhiTexture.

  What exists
  -----------

  Every function of Qt's QSSGManagedRhiTexture that has a ritual and that
  Python can call so far, 3 names in all: 'texture', 'isValid', 'invalidate'.
  It can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's QSSGManagedRhiTexture that Python can read are attributes, 1 in all:
  'm_manager'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGManagedRhiTexture::~QSSGManagedRhiTexture()': the destructor:
    Python never removes a C++ QSSGManagedRhiTexture.
  - Qt's 'Ptr QSSGManagedRhiTexture::make_copy(const Ptr &other)': names
    'QSSGManagedRhiTexture::Ptr', which has no cute class yet.
  - Qt's 'writes the data member std::shared_ptr<QSSGUserRenderPassManager>
    QSSGManagedRhiTexture::m_manager': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGManagedRhiTexture is created at the first use, not by
    'QSSGManagedRhiTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGManagedRhiTexture.
  - Each name of Qt's QSSGManagedRhiTexture that has no cute function yet,
    'make_copy', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QSSGManagedRhiTexture, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Private(CuteNum, scoped=True):
    """
    The enum 'QSSGManagedRhiTexture::Private' of Qt, with the 1 names Qt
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
  __qt_class__ = 'QSSGManagedRhiTexture'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGManagedRhiTexture, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_manager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(self) -> Optional[QSSGUserRenderPassManager]:
    """
    Reads Qt's data member 'std::shared_ptr<QSSGUserRenderPassManager>
    QSSGManagedRhiTexture::m_manager'.
    """
    #  reads the data member std::shared_ptr<QSSGUserRenderPassManager>
    #      QSSGManagedRhiTexture::m_manager
    address = self.uglySide.call(
        'ritual_get_21QSSGManagedRhiTexture9m_manager',
    )
    from . import QSSGUserRenderPassManager
    return QSSGUserRenderPassManager._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGManagedRhiTexture__ssp_QSSGUserRenderPassManager')

  def texture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'const std::unique_ptr<QRhiTexture>
    &QSSGManagedRhiTexture::texture() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmanagedrhitexture.html#texture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  const std::unique_ptr<QRhiTexture> &QSSGManagedRhiTexture::texture()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QSSGManagedRhiTexture7textureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QSSGManagedRhiTexture::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmanagedrhitexture.html#isValid
    """
    #  bool QSSGManagedRhiTexture::isValid() const
    return self.uglySide.call('ritual_ZNK21QSSGManagedRhiTexture7isValidEv')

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
    Notes what was given, for Qt's
    'QSSGManagedRhiTexture::QSSGManagedRhiTexture()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmanagedrhitexture.html#QSSGManagedRhiTexture
    """
    #  QSSGManagedRhiTexture::QSSGManagedRhiTexture()
    self._noteCreation(QSSGManagedRhiTexture, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN21QSSGManagedRhiTextureC1Ev',
    ))

  @overload(QSSGUserRenderPassManager, QRhiTexture, Private)
  @overload(QSSGUserRenderPassManager, NoneType, Private)
  @overload(NoneType, QRhiTexture, Private)
  @overload(NoneType, NoneType, Private)
  def __init__(
      self,
      manager: Optional[QSSGUserRenderPassManager],
      texture: Optional[QRhiTexture],
      a2: Private,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGManagedRhiTexture::QSSGManagedRhiTexture(const
    std::shared_ptr<QSSGUserRenderPassManager> &manager, QRhiTexture
    *texture, Private a2)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmanagedrhitexture.html#QSSGManagedRhiTexture

    Parameters
    ----------

    manager : Optional[QSSGUserRenderPassManager]
      Passed on as a std::shared_ptr<QSSGUserRenderPassManager> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a2 : Private
      Passed on as its number.
    """
    #  QSSGManagedRhiTexture::QSSGManagedRhiTexture(const
    #      std::shared_ptr<QSSGUserRenderPassManager> &manager, QRhiTexture
    #      *texture, Private a2)
    self._noteCreation(QSSGManagedRhiTexture, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN21QSSGManagedRhiTextureC1ERKSt10shared_ptrI25QSSGUserRend'
        'erPassManagerEP11QRhiTextureNS_7PrivateE',
        self._sharedOf(manager, 'QtQuick3DRuntimeRender',
        'QSSGManagedRhiTexture__ssp_QSSGUserRenderPassManager'),
        self._addressOf(texture), a2.value,
    ))

  @overload(QSSGUserRenderPassManager, QRhiTexture)
  @overload(QSSGUserRenderPassManager, NoneType)
  @overload(NoneType, QRhiTexture)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      manager: Optional[QSSGUserRenderPassManager],
      texture: Optional[QRhiTexture],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGManagedRhiTexture::QSSGManagedRhiTexture(const
    std::shared_ptr<QSSGUserRenderPassManager> &manager,
    std::unique_ptr<QRhiTexture> texture)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmanagedrhitexture.html#QSSGManagedRhiTexture

    Parameters
    ----------

    manager : Optional[QSSGUserRenderPassManager]
      Passed on as a std::shared_ptr<QSSGUserRenderPassManager> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.

    texture : Optional[QRhiTexture]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QRhiTexture> of C++; Python must have owned it alone.
      None is passed on as no object.
    """
    #  QSSGManagedRhiTexture::QSSGManagedRhiTexture(const
    #      std::shared_ptr<QSSGUserRenderPassManager> &manager,
    #      std::unique_ptr<QRhiTexture> texture)
    self._noteCreation(QSSGManagedRhiTexture, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN21QSSGManagedRhiTextureC1ERKSt10shared_ptrI25QSSGUserRend'
        'erPassManagerESt10unique_ptrI11QRhiTextureSt14default_deleteIS6_EE',
        self._sharedOf(manager, 'QtQuick3DRuntimeRender',
        'QSSGManagedRhiTexture__ssp_QSSGUserRenderPassManager'),
        self._addressOf(texture),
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

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QSSGManagedRhiTexture::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmanagedrhitexture.html#invalidate
    """
    #  void QSSGManagedRhiTexture::invalidate()
    self.uglySide.call('ritual_ZN21QSSGManagedRhiTexture10invalidateEv')

  @staticmethod
  def make_copy(*__, **_) -> Never:
    """
    Qt's 'Ptr QSSGManagedRhiTexture::make_copy(const Ptr &other)': names
    'QSSGManagedRhiTexture::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGManagedRhiTexture.make_copy' has no cute function yet. Qt's "
        "'Ptr QSSGManagedRhiTexture::make_copy(const Ptr &other)': names "
        "'QSSGManagedRhiTexture::Ptr', which has no cute class yet.")
