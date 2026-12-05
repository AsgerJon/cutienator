"""
QRhiTextureRenderTarget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet
from . import QRhiRenderTarget, QRhiResource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QRhiImplementation, QRhiRenderPassDescriptor
  from . import QRhiTextureRenderTargetDescription
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiImplementation = WAIT['QRhiImplementation']
  QRhiTextureRenderTargetDescription = WAIT['QRhiTextureRenderTargetDescription']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiTextureRenderTarget(QRhiRenderTarget):
  """
  The cute side of Qt's QRhiTextureRenderTarget: a plain Python object
  standing in front of one C++ QRhiTextureRenderTarget.

  It is built on the cute 'QRhiRenderTarget', as Qt's QRhiTextureRenderTarget
  is built on Qt's QRhiRenderTarget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRhiTextureRenderTarget that has a ritual and that
  Python can call so far, 7 names in all: 'resourceType', 'description',
  'setDescription', 'flags', 'setFlags', 'newCompatibleRenderPassDescriptor',
  'create'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QRhiTextureRenderTarget that Python can read are
  attributes, 2 in all: 'm_desc', 'm_flags'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QRhiTextureRenderTarget is created at the first use, not by
    'QRhiTextureRenderTarget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRhiTextureRenderTarget.
  """

  #  The enums Qt writes inside QRhiTextureRenderTarget, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Flag(CuteFlags):
    """
    The flags enum 'QRhiTextureRenderTarget::Flag' of Qt, with the 3 names Qt
    gives in it. Qt names the type of its combinations
    'QRhiTextureRenderTarget::Flags'.
    """

    PreserveColorContents = 0x1
    PreserveDepthStencilContents = 0x2
    DoNotStoreDepthStencilContents = 0x4

  Flags = Flag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiTextureRenderTarget'

  #  A C++ QRhiTextureRenderTarget Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRhiTextureRenderTarget'

  #  The functions Qt calls itself that QRhiTextureRenderTarget is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'newCompatibleRenderPassDescriptor': (
          ('_ZN23QRhiTextureRenderTarget33newCompatibleRenderPassDescriptor'
           'Ev',
           ('address', 'address', 'QtGui:QRhiRenderPassDescriptor'),
           ()),
      ),
      'create': (
          ('_ZN23QRhiTextureRenderTarget6createEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiTextureRenderTarget, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_desc = Field()
  m_flags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_desc.GET
  def _getM_desc(self) -> QRhiTextureRenderTargetDescription:
    """
    Reads Qt's data member 'QRhiTextureRenderTargetDescription
    QRhiTextureRenderTarget::m_desc' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QRhiTextureRenderTarget. It keeps this object alive while it is held.
    """
    #  reads the data member QRhiTextureRenderTargetDescription
    #      QRhiTextureRenderTarget::m_desc
    address = self.uglySide.call(
        'ritual_get_23QRhiTextureRenderTarget6m_desc',
    )
    from . import QRhiTextureRenderTargetDescription
    return QRhiTextureRenderTargetDescription._cuteInside(address, self)

  @m_flags.GET
  def _getM_flags(self) -> Flags:
    """
    Reads Qt's data member 'QRhiTextureRenderTarget::Flags
    QRhiTextureRenderTarget::m_flags'.
    """
    #  reads the data member Flags QRhiTextureRenderTarget::m_flags
    return QRhiTextureRenderTarget.Flags(self.uglySide.call(
        'ritual_get_23QRhiTextureRenderTarget7m_flags',
    ))

  def resourceType(self) -> QRhiResource.Type:
    """
    Calls Qt's 'QRhiResource::Type QRhiTextureRenderTarget::resourceType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertarget.html#resourceType

    Returns
    -------

    QRhiResource.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhiResource.Type(number)' gives.
    """
    #  QRhiResource::Type QRhiTextureRenderTarget::resourceType() const
    ritual = 'ritual_ZNK23QRhiTextureRenderTarget12resourceTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QRhiTextureRenderTarget12resourceTypeEv'
    return QRhiResource.Type(self.uglySide.call(ritual))

  def description(self) -> QRhiTextureRenderTargetDescription:
    """
    Calls Qt's 'QRhiTextureRenderTargetDescription
    QRhiTextureRenderTarget::description() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertarget.html#description

    Returns
    -------

    QRhiTextureRenderTargetDescription
      A new cute QRhiTextureRenderTargetDescription around the copy Qt gave
      back. Python owns it.
    """
    #  QRhiTextureRenderTargetDescription
    #      QRhiTextureRenderTarget::description() const
    address = self.uglySide.call(
        'ritual_ZNK23QRhiTextureRenderTarget11descriptionEv',
    )
    from . import QRhiTextureRenderTargetDescription
    return QRhiTextureRenderTargetDescription._cuteOwning(address)

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QRhiTextureRenderTarget::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhitexturerendertarget.html#flags

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QRhiTextureRenderTarget::flags() const
    return QRhiTextureRenderTarget.Flags(self.uglySide.call(
        'ritual_ZNK23QRhiTextureRenderTarget5flagsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_desc.SET
  def _setM_desc(self, value: QRhiTextureRenderTargetDescription) -> None:
    """
    Writes Qt's data member 'QRhiTextureRenderTargetDescription
    QRhiTextureRenderTarget::m_desc'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QRhiTextureRenderTargetDescription
    if not isinstance(value, QRhiTextureRenderTargetDescription):
      raise TypeException(
          'm_desc', value, QRhiTextureRenderTargetDescription)
    #  writes the data member QRhiTextureRenderTargetDescription
    #      QRhiTextureRenderTarget::m_desc
    self.uglySide.call(
        'ritual_set_23QRhiTextureRenderTarget6m_desc', self._valueOf(value),
    )

  @m_flags.SET
  def _setM_flags(self, value: Flags) -> None:
    """
    Writes Qt's data member 'QRhiTextureRenderTarget::Flags
    QRhiTextureRenderTarget::m_flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhiTextureRenderTarget.Flags):
      raise TypeException('m_flags', value, QRhiTextureRenderTarget.Flags)
    #  writes the data member Flags QRhiTextureRenderTarget::m_flags
    self.uglySide.call(
        'ritual_set_23QRhiTextureRenderTarget7m_flags', value.value,
    )

  @overload(QRhiTextureRenderTargetDescription)
  def setDescription(self, desc: QRhiTextureRenderTargetDescription) -> None:
    """
    Calls Qt's 'void QRhiTextureRenderTarget::setDescription(const
    QRhiTextureRenderTargetDescription &desc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertarget.html#setDescription

    Parameters
    ----------

    desc : QRhiTextureRenderTargetDescription
      Passed on as a value: Qt reads the C++
      QRhiTextureRenderTargetDescription, which stays Python's own.
    """
    #  void QRhiTextureRenderTarget::setDescription(const
    #      QRhiTextureRenderTargetDescription &desc)
    self.uglySide.call(
        'ritual_ZN23QRhiTextureRenderTarget14setDescriptionERK34QRhiTexture'
        'RenderTargetDescription',
        self._valueOf(desc),
    )

  @overload(Flags)
  def setFlags(self, f: Flags) -> None:
    """
    Calls Qt's 'void QRhiTextureRenderTarget::setFlags(Flags f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertarget.html#setFlags

    Parameters
    ----------

    f : Flags
      Passed on as its number.
    """
    #  void QRhiTextureRenderTarget::setFlags(Flags f)
    self.uglySide.call(
        'ritual_ZN23QRhiTextureRenderTarget8setFlagsE6QFlagsINS_4FlagEE',
        f.value,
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

  @overload(QRhiImplementation, QRhiTextureRenderTargetDescription, Flags)
  @overload(NoneType, QRhiTextureRenderTargetDescription, Flags)
  def __init__(
      self,
      rhi: Optional[QRhiImplementation],
      desc_: QRhiTextureRenderTargetDescription,
      flags_: Flags,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QRhiTextureRenderTarget::QRhiTextureRenderTarget(QRhiImplementation
    *rhi, const QRhiTextureRenderTargetDescription &desc_, Flags flags_)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertarget.html

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    desc_ : QRhiTextureRenderTargetDescription
      Passed on as a value: Qt reads the C++
      QRhiTextureRenderTargetDescription, which stays Python's own.

    flags_ : Flags
      Passed on as its number.
    """
    #  QRhiTextureRenderTarget::QRhiTextureRenderTarget(QRhiImplementation
    #      *rhi, const QRhiTextureRenderTargetDescription &desc_, Flags
    #      flags_)
    self._noteCreation(QRhiTextureRenderTarget, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN23QRhiTextureRenderTargetC1EP18QRhiImplementationRK34QRhi'
        'TextureRenderTargetDescription6QFlagsINS_4FlagEE',
        self._addressOf(rhi), self._valueOf(desc_), flags_.value,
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

  @abstract
  def newCompatibleRenderPassDescriptor(
      self,
  ) -> Optional[QRhiRenderPassDescriptor]:
    """
    Qt's 'QRhiRenderPassDescriptor
    *QRhiTextureRenderTarget::newCompatibleRenderPassDescriptor()', an
    abstract method: a class built on QRhiTextureRenderTarget writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertarget.html

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def create(self) -> bool:
    """
    Qt's 'bool QRhiTextureRenderTarget::create()', an abstract method: a
    class built on QRhiTextureRenderTarget writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhitexturerendertarget.html#create
    """


#  Qt's 'QList<QRhiTextureRenderTarget *>': the list of
#  QRhiTextureRenderTarget, which 'QList[QRhiTextureRenderTarget]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QRhiTextureRenderTarget.
QList.createSpecialization(
    QRhiTextureRenderTarget, 'address',
    make='ritual_list_make_QRhiTextureRenderTarget_ptr',
    add='ritual_list_add_QRhiTextureRenderTarget_ptr',
    size='ritual_list_size_QRhiTextureRenderTarget_ptr',
    at='ritual_list_at_QRhiTextureRenderTarget_ptr',
    drop='ritual_list_drop_QRhiTextureRenderTarget_ptr',
)


#  Qt's 'QSet<QRhiTextureRenderTarget *>': the set of
#  QRhiTextureRenderTarget, which 'QSet[QRhiTextureRenderTarget]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QRhiTextureRenderTarget.
QSet.createSpecialization(
    QRhiTextureRenderTarget, 'address',
    make='ritual_qset_make_QRhiTextureRenderTarget_ptr',
    add='ritual_qset_add_QRhiTextureRenderTarget_ptr',
    size='ritual_qset_size_QRhiTextureRenderTarget_ptr',
    at='ritual_qset_at_QRhiTextureRenderTarget_ptr',
    drop='ritual_qset_drop_QRhiTextureRenderTarget_ptr',
)
