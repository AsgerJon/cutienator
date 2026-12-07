"""
Qt3DRender::RayCasting::QBoundingVolume binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qboundingvolume_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::RayCasting::QBoundingVolume to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBoundingVolume(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::RayCasting::QBoundingVolume: a plain
  Python object standing in front of one C++
  Qt3DRender::RayCasting::QBoundingVolume.

  What exists
  -----------

  Every function of Qt's Qt3DRender::RayCasting::QBoundingVolume that has a
  ritual and that Python can call so far, 3 names in all: 'id', 'intersects',
  'type'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::RayCasting::QBoundingVolume::~QBoundingVolume()': the
    destructor: Python never removes a C++
    Qt3DRender::RayCasting::QBoundingVolume.

  What to expect
  --------------

  - The C++ Qt3DRender::RayCasting::QBoundingVolume is created at the first
    use, not by 'Qt3DRender::RayCasting::QBoundingVolume(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::RayCasting::QBoundingVolume.
  - A class of a program built on Qt3DRender::RayCasting::QBoundingVolume
    writes a function of '__virtual_functions__' in the shape of the cute
    function of its name. Where Qt hands text as C has it, it is handed a
    'str'; where Qt hands memory, an address as a whole number, bytes as
    'bytes', or memory to fill as a memoryview for the call alone; a number
    Qt takes back through its address it gives back after its result. See
    'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside Qt3DRender::RayCasting::QBoundingVolume, each
  #  a class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class Type(CuteNum):
    """
    The enum 'Qt3DRender::RayCasting::QBoundingVolume::Type' of Qt, with the
    2 names Qt gives in it.
    """

    Sphere = Kee[int](0)
    Triangle = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::RayCasting::QBoundingVolume'

  #  A C++ Qt3DRender::RayCasting::QBoundingVolume Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_RayCasting_QBoundingVolume'

  #  The functions Qt calls itself that
  #  Qt3DRender::RayCasting::QBoundingVolume is the first to declare. A class
  #  of a program built on it can write one anew, and Qt then calls that. For
  #  each name: the key C++ knows the function by, what it gives, and what it
  #  takes.
  __virtual_functions__ = {
      'id': (
          ('_ZNK10Qt3DRender10RayCasting15QBoundingVolume2idEv',
           ('address', 'value', 'Qt3DCore:Qt3DCore.QNodeId'),
           ()),
      ),
      'intersects': (
          ('_ZNK10Qt3DRender10RayCasting15QBoundingVolume10intersectsERKNS0'
           '_6QRay3DEP9QVector3DS6_',
           ('bool', 'number', ''),
           (
               ('address', 'value',
                'Qt3DRender:Qt3DRender.RayCasting.QRay3D'),
               ('address', 'memory', ''),
               ('address', 'memory', ''),
           )),
      ),
      'type': (
          ('_ZNK10Qt3DRender10RayCasting15QBoundingVolume4typeEv',
           ('int', 'enum',
            'Qt3DRender:Qt3DRender.RayCasting.QBoundingVolume.Type'),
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

  @abstract
  def id(self) -> Qt3DCore.QNodeId:
    """
    Qt's 'Qt3DCore::QNodeId Qt3DRender::RayCasting::QBoundingVolume::id()
    const', an abstract method: a class built on QBoundingVolume writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qboundingvolume.html#id

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """

  @overload(WAIT['Qt3DRender.RayCasting.QRay3D'], int, int)
  @overload(WAIT['Qt3DRender.RayCasting.QRay3D'], int, NoneType)
  @overload(WAIT['Qt3DRender.RayCasting.QRay3D'], NoneType, int)
  @overload(WAIT['Qt3DRender.RayCasting.QRay3D'], NoneType, NoneType)
  @abstract
  def intersects(
      self,
      ray: Qt3DRender.RayCasting.QRay3D,
      q: Optional[int],
      uvw: Optional[int],
  ) -> bool:
    """
    Qt's 'bool Qt3DRender::RayCasting::QBoundingVolume::intersects(const
    QRay3D &ray, Vector3D *q, Vector3D *uvw) const', an abstract method: a
    class built on QBoundingVolume writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qboundingvolume.html

    Parameters
    ----------

    ray : Qt3DRender.RayCasting.QRay3D
      Passed on as a value: Qt reads the C++ Qt3DRender::RayCasting::QRay3D,
      which stays Python's own.

    q : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.

    uvw : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.
    """

  @abstract
  def type(self) -> Type:
    """
    Qt's 'Type Qt3DRender::RayCasting::QBoundingVolume::type() const', an
    abstract method: a class built on QBoundingVolume writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qboundingvolume.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::RayCasting::QBoundingVolume::QBoundingVolume()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qboundingvolume.html
    """
    #  Qt3DRender::RayCasting::QBoundingVolume::QBoundingVolume()
    self._noteCreation(QBoundingVolume, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender10RayCasting15QBoundingVolumeC1Ev',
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


#  Qt's 'QList<Qt3DRender::RayCasting::QBoundingVolume *>': the list of
#  Qt3DRender::RayCasting::QBoundingVolume, which 'QList[QBoundingVolume]'
#  gives. It is made here, so that there is one as soon as there can be a
#  Qt3DRender::RayCasting::QBoundingVolume.
QList.createSpecialization(
    QBoundingVolume, 'address',
    make='ritual_list_make_Qt3DRender__RayCasting__QBoundingVolume_ptr',
    add='ritual_list_add_Qt3DRender__RayCasting__QBoundingVolume_ptr',
    size='ritual_list_size_Qt3DRender__RayCasting__QBoundingVolume_ptr',
    at='ritual_list_at_Qt3DRender__RayCasting__QBoundingVolume_ptr',
    drop='ritual_list_drop_Qt3DRender__RayCasting__QBoundingVolume_ptr',
)
