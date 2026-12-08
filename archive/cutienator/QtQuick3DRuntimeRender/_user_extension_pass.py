"""
UserExtensionPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means UserExtensionPass to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QSSGLayerRenderData, QSSGRenderer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGLayerRenderData = WAIT['QSSGLayerRenderData']
  QSSGRenderer = WAIT['QSSGRenderer']


class UserExtensionPass(QSSGRenderPass):
  """
  The cute side of Qt's UserExtensionPass: a plain Python object standing in
  front of one C++ UserExtensionPass.

  It is built on the cute 'QSSGRenderPass', as Qt's UserExtensionPass is
  built on Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a UserExtensionPass around as a copy, so every C++
  UserExtensionPass behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's UserExtensionPass that has a ritual and that Python
  can call so far, 5 names in all: 'renderPrep', 'renderPass', 'passType',
  'resetForFrame', 'hasData'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's UserExtensionPass that Python can read
  are attributes, 1 in all: 'extensions'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'UserExtensionPass::~UserExtensionPass()': the destructor: Python
    removes its C++ UserExtensionPass by it, and has no other use for it.

  What to expect
  --------------

  - The C++ UserExtensionPass is created at the first use, not by
    'UserExtensionPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a UserExtensionPass back gives a copy the ritual made
    for Python, in a new cute UserExtensionPass.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'UserExtensionPass'

  #  Qt's '~UserExtensionPass()'. Naming it makes this a value class: Python
  #  owns every C++ UserExtensionPass behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17UserExtensionPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's UserExtensionPass, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  extensions = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @extensions.GET
  def _getExtensions(self) -> QList[QSSGRenderExtension]:
    """
    Reads Qt's data member 'QList<QSSGRenderExtension *>
    UserExtensionPass::extensions' in place: what it gives stands for the
    member itself, and a change made through it changes this
    UserExtensionPass. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSSGRenderExtension *>
    #      UserExtensionPass::extensions
    address = self.uglySide.call(
        'ritual_get_17UserExtensionPass10extensions',
    )
    from . import QSSGRenderExtension
    return QList[QSSGRenderExtension]._cuteInside(address, self)

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type UserExtensionPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/userextensionpass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type UserExtensionPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK17UserExtensionPass8passTypeEv',
    ))

  def hasData(self) -> bool:
    """
    Calls Qt's 'bool UserExtensionPass::hasData() const'.

    Qt's own words: https://doc.qt.io/qt-6/userextensionpass.html#hasData
    """
    #  bool UserExtensionPass::hasData() const
    return self.uglySide.call('ritual_ZNK17UserExtensionPass7hasDataEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @extensions.SET
  def _setExtensions(self, value: QList[QSSGRenderExtension]) -> None:
    """
    Writes Qt's data member 'QList<QSSGRenderExtension *>
    UserExtensionPass::extensions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderExtension
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderExtension](value)
    if not isinstance(value, QList[QSSGRenderExtension]):
      raise TypeException('extensions', value, QList[QSSGRenderExtension])
    #  writes the data member QList<QSSGRenderExtension *>
    #      UserExtensionPass::extensions
    self.uglySide.call(
        'ritual_set_17UserExtensionPass10extensions', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> UserExtensionPass:
    """
    Gives a new UserExtensionPass made by Qt's copy constructor: a C++
    UserExtensionPass of its own, which Python owns, holding what this one
    holds.
    """
    return UserExtensionPass(self)

  def __deepcopy__(self, memo: dict) -> UserExtensionPass:
    """As '__copy__': C++ copies a UserExtensionPass whole."""
    return UserExtensionPass(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'UserExtensionPass::UserExtensionPass()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/userextensionpass.html#UserExtensionPass
    """
    #  UserExtensionPass::UserExtensionPass()
    self._noteCreation(UserExtensionPass, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN17UserExtensionPassC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: UserExtensionPass) -> None:
    """
    Notes what was given, for Qt's
    'UserExtensionPass::UserExtensionPass(const UserExtensionPass &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/userextensionpass.html#UserExtensionPass

    Parameters
    ----------

    other : UserExtensionPass
      Passed on as a value: Qt reads the C++ UserExtensionPass, which stays
      Python's own.
    """
    #  UserExtensionPass::UserExtensionPass(const UserExtensionPass &other)
    self._noteCreation(UserExtensionPass, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN17UserExtensionPassC1ERKS_',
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

  @overload(QSSGRenderer, QSSGLayerRenderData)
  def renderPrep(
      self,
      renderer: QSSGRenderer,
      data: QSSGLayerRenderData,
  ) -> None:
    """
    Calls Qt's 'void UserExtensionPass::renderPrep(QSSGRenderer &renderer,
    QSSGLayerRenderData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/userextensionpass.html#renderPrep

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void UserExtensionPass::renderPrep(QSSGRenderer &renderer,
    #      QSSGLayerRenderData &data)
    self.uglySide.call(
        'ritual_ZN17UserExtensionPass10renderPrepER12QSSGRendererR19QSSGLay'
        'erRenderData',
        self._addressOf(renderer), self._addressOf(data),
    )

  @overload(QSSGRenderer)
  def renderPass(self, renderer: QSSGRenderer) -> None:
    """
    Calls Qt's 'void UserExtensionPass::renderPass(QSSGRenderer &renderer)'.

    Qt's own words: https://doc.qt.io/qt-6/userextensionpass.html#renderPass

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void UserExtensionPass::renderPass(QSSGRenderer &renderer)
    self.uglySide.call(
        'ritual_ZN17UserExtensionPass10renderPassER12QSSGRenderer',
        self._addressOf(renderer),
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void UserExtensionPass::resetForFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/userextensionpass.html#resetForFrame
    """
    #  void UserExtensionPass::resetForFrame()
    self.uglySide.call('ritual_ZN17UserExtensionPass13resetForFrameEv')
