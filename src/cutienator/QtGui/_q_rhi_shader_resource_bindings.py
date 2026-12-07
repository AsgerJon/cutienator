"""
QRhiShaderResourceBindings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost,
#  save 'setBindings', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from collections.abc import Iterable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QRhiResource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QRhiImplementation, QRhiShaderResourceBinding
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiImplementation = WAIT['QRhiImplementation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiShaderResourceBindings(QRhiResource):
  """
  The cute side of Qt's QRhiShaderResourceBindings: a plain Python object
  standing in front of one C++ QRhiShaderResourceBindings.

  It is built on the cute 'QRhiResource', as Qt's QRhiShaderResourceBindings
  is built on Qt's QRhiResource, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRhiShaderResourceBindings that has a ritual and
  that Python can call so far, 10 names in all: 'resourceType',
  'setBindings', 'cbeginBindings', 'cendBindings', 'bindingAt',
  'bindingCount', 'isLayoutCompatible', 'serializedLayoutDescription',
  'create', 'updateResources'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QRhiShaderResourceBindings that Python
  can read are attributes, 2 in all: 'm_layoutDescHash', 'm_layoutDesc'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QRhiShaderResourceBindings::setBindings(std::
    initializer_list<QRhiShaderResourceBinding> list)': its ritual is not
    called: 'setBindings' takes one iterable of Python for this form too,
    by the ritual written by hand.
  - Qt's 'QDebug operator<<(QDebug a0, const QRhiShaderResourceBindings
    &a1)': an operator between other classes, written inside this one.

  What has no ritual
  ------------------

  None of the 13 functions Qt declares: its 1 template, 'setBindings', has
  a ritual written by hand.

  What to expect
  --------------

  - The C++ QRhiShaderResourceBindings is created at the first use, not by
    'QRhiShaderResourceBindings(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRhiShaderResourceBindings.
  - Qt's template taking a pair of iterators, 'setBindings', is written by
    hand: the pair is one iterable of Python, as 'setBindings(first, last)'
    is 'setBindings([a, b])', and the list in braces of C++ is called the
    same way. What is no iterable, or holds anything but objects of the
    class Qt takes, is refused with 'TypeException' and never reaches C++.
  """

  #  The enums Qt writes inside QRhiShaderResourceBindings, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class UpdateFlag(CuteFlags):
    """
    The flags enum 'QRhiShaderResourceBindings::UpdateFlag' of Qt, with the 1
    names Qt gives in it. Qt names the type of its combinations
    'QRhiShaderResourceBindings::UpdateFlags'.
    """

    BindingsAreSorted = 0x1

  UpdateFlags = UpdateFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiShaderResourceBindings'

  #  What C++ makes a QRhiShaderResourceBindings of, unasked, where a
  #  QRhiShaderResourceBindings is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QRhiShaderResourceBindings is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QRhiImplementation',)

  #  A C++ QRhiShaderResourceBindings Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRhiShaderResourceBindings'

  #  The functions Qt calls itself that QRhiShaderResourceBindings is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'create': (
          ('_ZN26QRhiShaderResourceBindings6createEv',
           ('bool', 'number', ''),
           ()),
      ),
      'updateResources': (
          ('_ZN26QRhiShaderResourceBindings15updateResourcesE6QFlagsINS_10U'
           'pdateFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags',
                'QtGui:QRhiShaderResourceBindings.UpdateFlag'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiShaderResourceBindings, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_layoutDescHash = Field()
  m_layoutDesc = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layoutDescHash.GET
  def _getM_layoutDescHash(self) -> int:
    """
    Reads Qt's data member 'size_t
    QRhiShaderResourceBindings::m_layoutDescHash'.
    """
    #  reads the data member size_t
    #      QRhiShaderResourceBindings::m_layoutDescHash
    return self.uglySide.call(
        'ritual_get_26QRhiShaderResourceBindings16m_layoutDescHash',
    )

  @m_layoutDesc.GET
  def _getM_layoutDesc(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QVector<quint32>
    QRhiShaderResourceBindings::m_layoutDesc' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRhiShaderResourceBindings. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<quint32>
    #      QRhiShaderResourceBindings::m_layoutDesc
    address = self.uglySide.call(
        'ritual_get_26QRhiShaderResourceBindings12m_layoutDesc',
    )
    return QList['quint32']._cuteInside(address, self)

  def resourceType(self) -> QRhiResource.Type:
    """
    Calls Qt's 'QRhiResource::Type QRhiShaderResourceBindings::resourceType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebindings.html#resourceType

    Returns
    -------

    QRhiResource.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhiResource.Type(number)' gives.
    """
    #  QRhiResource::Type QRhiShaderResourceBindings::resourceType() const
    ritual = 'ritual_ZNK26QRhiShaderResourceBindings12resourceTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK26QRhiShaderResourceBindings12resourceTypeEv'
    return QRhiResource.Type(self.uglySide.call(ritual))

  def cbeginBindings(self) -> Optional[QRhiShaderResourceBinding]:
    """
    Calls Qt's 'const QRhiShaderResourceBinding
    *QRhiShaderResourceBindings::cbeginBindings() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebindings.html#cbeginBindings

    Returns
    -------

    Optional[QRhiShaderResourceBinding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiShaderResourceBinding
    #      *QRhiShaderResourceBindings::cbeginBindings() const
    address = self.uglySide.call(
        'ritual_ZNK26QRhiShaderResourceBindings14cbeginBindingsEv',
    )
    from . import QRhiShaderResourceBinding
    return QRhiShaderResourceBinding._cuteAt(address)

  def cendBindings(self) -> Optional[QRhiShaderResourceBinding]:
    """
    Calls Qt's 'const QRhiShaderResourceBinding
    *QRhiShaderResourceBindings::cendBindings() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebindings.html#cendBindings

    Returns
    -------

    Optional[QRhiShaderResourceBinding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiShaderResourceBinding
    #      *QRhiShaderResourceBindings::cendBindings() const
    address = self.uglySide.call(
        'ritual_ZNK26QRhiShaderResourceBindings12cendBindingsEv',
    )
    from . import QRhiShaderResourceBinding
    return QRhiShaderResourceBinding._cuteAt(address)

  @overload(int)
  def bindingAt(self, index: int) -> Optional[QRhiShaderResourceBinding]:
    """
    Calls Qt's 'const QRhiShaderResourceBinding
    *QRhiShaderResourceBindings::bindingAt(qsizetype index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebindings.html#bindingAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QRhiShaderResourceBinding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiShaderResourceBinding
    #      *QRhiShaderResourceBindings::bindingAt(qsizetype index) const
    address = self.uglySide.call(
        'ritual_ZNK26QRhiShaderResourceBindings9bindingAtEx', index,
    )
    from . import QRhiShaderResourceBinding
    return QRhiShaderResourceBinding._cuteAt(address)

  def bindingCount(self) -> int:
    """
    Calls Qt's 'qsizetype QRhiShaderResourceBindings::bindingCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebindings.html#bindingCount
    """
    #  qsizetype QRhiShaderResourceBindings::bindingCount() const
    return self.uglySide.call(
        'ritual_ZNK26QRhiShaderResourceBindings12bindingCountEv',
    )

  @overload(THIS)
  @overload(NoneType)
  def isLayoutCompatible(
      self,
      other: Optional[QRhiShaderResourceBindings],
  ) -> bool:
    """
    Calls Qt's 'bool QRhiShaderResourceBindings::isLayoutCompatible(const
    QRhiShaderResourceBindings *other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebindings.html#isLayoutCompatible

    Parameters
    ----------

    other : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QRhiShaderResourceBindings::isLayoutCompatible(const
    #      QRhiShaderResourceBindings *other) const
    return self.uglySide.call(
        'ritual_ZNK26QRhiShaderResourceBindings18isLayoutCompatibleEPKS_',
        self._addressOf(other),
    )

  def serializedLayoutDescription(self) -> QList['quint32']:
    """
    Calls Qt's 'QVector<quint32>
    QRhiShaderResourceBindings::serializedLayoutDescription() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebindings.html

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVector<quint32>
    #      QRhiShaderResourceBindings::serializedLayoutDescription() const
    address = self.uglySide.call(
        'ritual_ZNK26QRhiShaderResourceBindings27serializedLayoutDescriptio'
        'nEv',
    )
    return QList['quint32']._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layoutDescHash.SET
  def _setM_layoutDescHash(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t
    QRhiShaderResourceBindings::m_layoutDescHash'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_layoutDescHash', value, int)
    #  writes the data member size_t
    #      QRhiShaderResourceBindings::m_layoutDescHash
    self.uglySide.call(
        'ritual_set_26QRhiShaderResourceBindings16m_layoutDescHash', value,
    )

  @m_layoutDesc.SET
  def _setM_layoutDesc(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QVector<quint32>
    QRhiShaderResourceBindings::m_layoutDesc'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('m_layoutDesc', value, QList['quint32'])
    #  writes the data member QVector<quint32>
    #      QRhiShaderResourceBindings::m_layoutDesc
    self.uglySide.call(
        'ritual_set_26QRhiShaderResourceBindings12m_layoutDesc',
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

  @overload(QRhiImplementation)
  @overload(NoneType)
  def __init__(self, rhi: Optional[QRhiImplementation]) -> None:
    """
    Notes what was given, for Qt's
    'QRhiShaderResourceBindings::QRhiShaderResourceBindings(
    QRhiImplementation *rhi)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebindings.html

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRhiShaderResourceBindings::QRhiShaderResourceBindings(
    #      QRhiImplementation *rhi)
    self._noteCreation(QRhiShaderResourceBindings, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN26QRhiShaderResourceBindingsC1EP18QRhiImplementation',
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
  def create(self) -> bool:
    """
    Qt's 'bool QRhiShaderResourceBindings::create()', an abstract method: a
    class built on QRhiShaderResourceBindings writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebindings.html#create
    """

  @overload(UpdateFlags)
  @abstract
  def updateResources(self, flags: UpdateFlags) -> None:
    """
    Qt's 'void QRhiShaderResourceBindings::updateResources(UpdateFlags
    flags)', an abstract method: a class built on QRhiShaderResourceBindings
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebindings.html#updateResources

    Parameters
    ----------

    flags : UpdateFlags
      Passed on as its number.
    """

  def setBindings(self, list: Iterable[QRhiShaderResourceBinding]) -> None:
    """
    Sets the bindings of the object, as Qt's template 'void
    QRhiShaderResourceBindings::setBindings<InputIterator>(InputIterator
    first, InputIterator last)' and Qt's 'void
    QRhiShaderResourceBindings::setBindings(std::
    initializer_list<QRhiShaderResourceBinding> list)': the pair of
    iterators and the list in braces of C++ are one iterable of Python, as
    'setBindings([first, second])'. Written by hand: a ritual written by
    hand runs Qt's template over the objects, and Qt keeps a copy of each.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhishaderresourcebindings.html#setBindings

    Parameters
    ----------

    list : Iterable[QRhiShaderResourceBinding]
      A list, a tuple, a generator or any other iterable of Python, holding
      QRhiShaderResourceBinding objects and nothing else. An empty one leaves
      the object without bindings.

    Raises
    ------

    TypeException
      'list' is no iterable, or holds something that is no
      QRhiShaderResourceBinding. Nothing reaches C++ then, and the object
      keeps what it had.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in from worktoy.
    from worktoy.waitaminute import TypeException
    from . import QRhiShaderResourceBinding
    try:
      iterator = iter(list)
    except TypeError as typeError:
      raise TypeException('list', list, Iterable) from typeError
    items = [*iterator]
    for index, item in enumerate(items):
      if not isinstance(item, QRhiShaderResourceBinding):
        raise TypeException(
            'list[%d]' % index, item, QRhiShaderResourceBinding)
    #  The ritual takes the addresses of the objects, as an array, and
    #  their count. 'items' holds the objects until it has run.
    addresses = [self._valueOf(item) for item in items]
    array = (ctypes.c_void_p * len(items))(*addresses)
    self.uglySide.call(
        'ritual_cute_rhi_set_resource_bindings',
        ctypes.addressof(array), len(items),
    )
