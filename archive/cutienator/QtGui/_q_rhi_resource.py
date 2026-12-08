"""
QRhiResource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
  from . import QRhi, QRhiImplementation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QRhiImplementation = WAIT['QRhiImplementation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiResource(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiResource: a plain Python object standing in front
  of one C++ QRhiResource.

  What exists
  -----------

  Every function of Qt's QRhiResource that has a ritual and that Python can
  call so far, 7 names in all: 'resourceType', 'destroy', 'deleteLater',
  'name', 'setName', 'globalResourceId', 'rhi'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QRhiResource that Python
  can read are attributes, 3 in all: 'm_rhi', 'm_id', 'm_objectName'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiResource::~QRhiResource()': the destructor: Python never
    removes a C++ QRhiResource.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QRhiResource is created at the first use, not by
    'QRhiResource(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRhiResource.
  """

  #  The enums Qt writes inside QRhiResource, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QRhiResource::Type' of Qt, with the 13 names Qt gives in it.
    """

    Buffer = Kee[int](0)
    Texture = Kee[int](1)
    Sampler = Kee[int](2)
    RenderBuffer = Kee[int](3)
    RenderPassDescriptor = Kee[int](4)
    SwapChainRenderTarget = Kee[int](5)
    TextureRenderTarget = Kee[int](6)
    ShaderResourceBindings = Kee[int](7)
    GraphicsPipeline = Kee[int](8)
    SwapChain = Kee[int](9)
    ComputePipeline = Kee[int](10)
    CommandBuffer = Kee[int](11)
    ShadingRateMap = Kee[int](12)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiResource'

  #  What C++ makes a QRhiResource of, unasked, where a QRhiResource is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QRhiResource is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhiImplementation',)

  #  A C++ QRhiResource Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRhiResource'

  #  The functions Qt calls itself that QRhiResource is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'resourceType': (
          ('_ZNK12QRhiResource12resourceTypeEv',
           ('int', 'enum', 'QtGui:QRhiResource.Type'),
           ()),
      ),
      'destroy': (
          ('_ZN12QRhiResource7destroyEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiResource, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_rhi = Field()
  m_id = Field()
  m_objectName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhiImplementation]:
    """
    Reads Qt's data member 'QRhiImplementation * QRhiResource::m_rhi'.
    """
    #  reads the data member QRhiImplementation * QRhiResource::m_rhi
    address = self.uglySide.call('ritual_get_12QRhiResource5m_rhi')
    from . import QRhiImplementation
    return QRhiImplementation._cuteAt(address)

  @m_id.GET
  def _getM_id(self) -> int:
    """
    Reads Qt's data member 'quint64 QRhiResource::m_id'.
    """
    #  reads the data member quint64 QRhiResource::m_id
    return self.uglySide.call('ritual_get_12QRhiResource4m_id')

  @m_objectName.GET
  def _getM_objectName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QRhiResource::m_objectName' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QRhiResource. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QRhiResource::m_objectName
    address = self.uglySide.call('ritual_get_12QRhiResource12m_objectName')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @abstract
  def resourceType(self) -> Type:
    """
    Qt's 'Type QRhiResource::resourceType() const', an abstract method: a
    class built on QRhiResource writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiresource.html#resourceType

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QRhiResource::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhiresource.html#name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QRhiResource::name() const
    address = self.uglySide.call('ritual_ZNK12QRhiResource4nameEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def globalResourceId(self) -> int:
    """
    Calls Qt's 'quint64 QRhiResource::globalResourceId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhiresource.html#globalResourceId
    """
    #  quint64 QRhiResource::globalResourceId() const
    return self.uglySide.call('ritual_ZNK12QRhiResource16globalResourceIdEv')

  def rhi(self) -> Optional[QRhi]:
    """
    Calls Qt's 'QRhi *QRhiResource::rhi() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhiresource.html#rhi

    Returns
    -------

    Optional[QRhi]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhi *QRhiResource::rhi() const
    address = self.uglySide.call('ritual_ZNK12QRhiResource3rhiEv')
    from . import QRhi
    return QRhi._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rhi.SET
  def _setM_rhi(self, value: QRhiImplementation) -> None:
    """
    Writes Qt's data member 'QRhiImplementation * QRhiResource::m_rhi'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRhiImplementation
    if not isinstance(value, (QRhiImplementation, NoneType)):
      raise TypeException('m_rhi', value, QRhiImplementation, NoneType)
    #  writes the data member QRhiImplementation * QRhiResource::m_rhi
    self.uglySide.call(
        'ritual_set_12QRhiResource5m_rhi', self._addressOf(value),
    )

  @m_id.SET
  def _setM_id(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QRhiResource::m_id'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_id', value, int)
    #  writes the data member quint64 QRhiResource::m_id
    self.uglySide.call('ritual_set_12QRhiResource4m_id', value)

  @m_objectName.SET
  def _setM_objectName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QRhiResource::m_objectName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_objectName', value, QByteArray)
    #  writes the data member QByteArray QRhiResource::m_objectName
    self.uglySide.call(
        'ritual_set_12QRhiResource12m_objectName', self._valueOf(value),
    )

  @overload(QByteArray)
  def setName(self, name: QByteArray) -> None:
    """
    Calls Qt's 'void QRhiResource::setName(const QByteArray &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhiresource.html#setName

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QRhiResource::setName(const QByteArray &name)
    self.uglySide.call(
        'ritual_ZN12QRhiResource7setNameERK10QByteArray',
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

  @overload(QRhiImplementation)
  @overload(NoneType)
  def __init__(self, rhi: Optional[QRhiImplementation]) -> None:
    """
    Notes what was given, for Qt's
    'QRhiResource::QRhiResource(QRhiImplementation *rhi)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrhiresource.html#QRhiResource

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRhiResource::QRhiResource(QRhiImplementation *rhi)
    self._noteCreation(QRhiResource, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QRhiResourceC1EP18QRhiImplementation',
        self._addressOf(rhi),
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
  def destroy(self) -> None:
    """
    Qt's 'void QRhiResource::destroy()', an abstract method: a class built on
    QRhiResource writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhiresource.html#destroy
    """

  def deleteLater(self) -> None:
    """
    Calls Qt's 'void QRhiResource::deleteLater()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhiresource.html#deleteLater
    """
    #  void QRhiResource::deleteLater()
    self.uglySide.call('ritual_ZN12QRhiResource11deleteLaterEv')


#  Qt's 'QSet<QRhiResource *>': the set of QRhiResource, which
#  'QSet[QRhiResource]' gives. It is made here, so that there is one as soon
#  as there can be a QRhiResource.
QSet.createSpecialization(
    QRhiResource, 'address',
    make='ritual_qset_make_QRhiResource_ptr',
    add='ritual_qset_add_QRhiResource_ptr',
    size='ritual_qset_size_QRhiResource_ptr',
    at='ritual_qset_at_QRhiResource_ptr',
    drop='ritual_qset_drop_QRhiResource_ptr',
)


#  Qt's 'QList<QRhiResource *>': the list of QRhiResource, which
#  'QList[QRhiResource]' gives. It is made here, so that there is one as soon
#  as there can be a QRhiResource.
QList.createSpecialization(
    QRhiResource, 'address',
    make='ritual_list_make_QRhiResource_ptr',
    add='ritual_list_add_QRhiResource_ptr',
    size='ritual_list_size_QRhiResource_ptr',
    at='ritual_list_at_QRhiResource_ptr',
    drop='ritual_list_drop_QRhiResource_ptr',
)


#  Qt's 'QHash<QRhiResource *, bool>', which 'QHash[QRhiResource, 'bool']'
#  gives. It is completed here, in the file of the class whose rituals it
#  has.
QHash.createSpecialization(
    QRhiResource, 'bool', 'number',
    keyCrossing='address',
    make='ritual_map_make_QHash_QRhiResource_ptr_bool',
    put='ritual_map_put_QHash_QRhiResource_ptr_bool',
    size='ritual_map_size_QHash_QRhiResource_ptr_bool',
    key='ritual_map_key_QHash_QRhiResource_ptr_bool',
    value='ritual_map_value_QHash_QRhiResource_ptr_bool',
    has='ritual_map_has_QHash_QRhiResource_ptr_bool',
    get='ritual_map_get_QHash_QRhiResource_ptr_bool',
    drop='ritual_map_drop_QHash_QRhiResource_ptr_bool',
)
