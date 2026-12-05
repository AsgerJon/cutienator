"""
QRhiRenderPassDescriptor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QRhiResource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QRhiImplementation, QRhiNativeHandles
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiImplementation = WAIT['QRhiImplementation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiRenderPassDescriptor(QRhiResource):
  """
  The cute side of Qt's QRhiRenderPassDescriptor: a plain Python object
  standing in front of one C++ QRhiRenderPassDescriptor.

  It is built on the cute 'QRhiResource', as Qt's QRhiRenderPassDescriptor is
  built on Qt's QRhiResource, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRhiRenderPassDescriptor that has a ritual and that
  Python can call so far, 5 names in all: 'resourceType', 'isCompatible',
  'nativeHandles', 'newCompatibleRenderPassDescriptor', 'serializedFormat'.
  It can be made from Python, in 1 way; see '__init__'.

  What to expect
  --------------

  - The C++ QRhiRenderPassDescriptor is created at the first use, not by
    'QRhiRenderPassDescriptor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRhiRenderPassDescriptor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiRenderPassDescriptor'

  #  What C++ makes a QRhiRenderPassDescriptor of, unasked, where a
  #  QRhiRenderPassDescriptor is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QRhiRenderPassDescriptor is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhiImplementation',)

  #  A C++ QRhiRenderPassDescriptor Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRhiRenderPassDescriptor'

  #  The functions Qt calls itself that QRhiRenderPassDescriptor is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'isCompatible': (
          ('_ZNK24QRhiRenderPassDescriptor12isCompatibleEPKS_',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QRhiRenderPassDescriptor'),
           )),
      ),
      'nativeHandles': (
          ('_ZN24QRhiRenderPassDescriptor13nativeHandlesEv',
           ('address', 'address', 'QtGui:QRhiNativeHandles'),
           ()),
      ),
      'newCompatibleRenderPassDescriptor': (
          ('_ZNK24QRhiRenderPassDescriptor33newCompatibleRenderPassDescript'
           'orEv',
           ('address', 'address', 'QtGui:QRhiRenderPassDescriptor'),
           ()),
      ),
      'serializedFormat': (
          ('_ZNK24QRhiRenderPassDescriptor16serializedFormatEv',
           ('address', 'list', 'QList|number:quint32'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def resourceType(self) -> QRhiResource.Type:
    """
    Calls Qt's 'QRhiResource::Type QRhiRenderPassDescriptor::resourceType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhirenderpassdescriptor.html#resourceType

    Returns
    -------

    QRhiResource.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhiResource.Type(number)' gives.
    """
    #  QRhiResource::Type QRhiRenderPassDescriptor::resourceType() const
    ritual = 'ritual_ZNK24QRhiRenderPassDescriptor12resourceTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK24QRhiRenderPassDescriptor12resourceTypeEv'
    return QRhiResource.Type(self.uglySide.call(ritual))

  @overload(THIS)
  @overload(NoneType)
  @abstract
  def isCompatible(self, other: Optional[QRhiRenderPassDescriptor]) -> bool:
    """
    Qt's 'bool QRhiRenderPassDescriptor::isCompatible(const
    QRhiRenderPassDescriptor *other) const', an abstract method: a class
    built on QRhiRenderPassDescriptor writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhirenderpassdescriptor.html#isCompatible

    Parameters
    ----------

    other : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @abstract
  def newCompatibleRenderPassDescriptor(
      self,
  ) -> Optional[QRhiRenderPassDescriptor]:
    """
    Qt's 'QRhiRenderPassDescriptor
    *QRhiRenderPassDescriptor::newCompatibleRenderPassDescriptor() const', an
    abstract method: a class built on QRhiRenderPassDescriptor writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhirenderpassdescriptor.html

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def serializedFormat(self) -> QList['quint32']:
    """
    Qt's 'QVector<quint32> QRhiRenderPassDescriptor::serializedFormat()
    const', an abstract method: a class built on QRhiRenderPassDescriptor
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhirenderpassdescriptor.html#serializedFormat

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """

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

  @overload(QRhiImplementation)
  @overload(NoneType)
  def __init__(self, rhi: Optional[QRhiImplementation]) -> None:
    """
    Notes what was given, for Qt's
    'QRhiRenderPassDescriptor::QRhiRenderPassDescriptor(QRhiImplementation
    *rhi)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhirenderpassdescriptor.html

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRhiRenderPassDescriptor::QRhiRenderPassDescriptor(QRhiImplementation
    #      *rhi)
    self._noteCreation(QRhiRenderPassDescriptor, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN24QRhiRenderPassDescriptorC1EP18QRhiImplementation',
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

  def nativeHandles(self) -> Optional[QRhiNativeHandles]:
    """
    Calls Qt's 'const QRhiNativeHandles
    *QRhiRenderPassDescriptor::nativeHandles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhirenderpassdescriptor.html#nativeHandles

    Returns
    -------

    Optional[QRhiNativeHandles]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiNativeHandles *QRhiRenderPassDescriptor::nativeHandles()
    ritual = 'ritual_ZN24QRhiRenderPassDescriptor13nativeHandlesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QRhiRenderPassDescriptor13nativeHandlesEv'
    address = self.uglySide.call(ritual)
    from . import QRhiNativeHandles
    return QRhiNativeHandles._cuteAt(address)


#  Qt's 'QList<QRhiRenderPassDescriptor *>': the list of
#  QRhiRenderPassDescriptor, which 'QList[QRhiRenderPassDescriptor]' gives.
#  It is made here, so that there is one as soon as there can be a
#  QRhiRenderPassDescriptor.
QList.createSpecialization(
    QRhiRenderPassDescriptor, 'address',
    make='ritual_list_make_QRhiRenderPassDescriptor_ptr',
    add='ritual_list_add_QRhiRenderPassDescriptor_ptr',
    size='ritual_list_size_QRhiRenderPassDescriptor_ptr',
    at='ritual_list_at_QRhiRenderPassDescriptor_ptr',
    drop='ritual_list_drop_QRhiRenderPassDescriptor_ptr',
)
