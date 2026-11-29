"""
Qt3DRender::RayCasting::QBoundingVolumeProvider binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qboundingvolumeprovider_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::RayCasting::QBoundingVolumeProvider to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute, WAIT
from ..QtCore import QList
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QBoundingVolumeProvider(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::RayCasting::QBoundingVolumeProvider: a
  plain Python object standing in front of one C++
  Qt3DRender::RayCasting::QBoundingVolumeProvider.

  What exists
  -----------

  Every function of Qt's Qt3DRender::RayCasting::QBoundingVolumeProvider that
  has a ritual and that Python can call so far, 1 name in all:
  'boundingVolumes'. None can be made from Python: one comes out of a
  function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::RayCasting::QBoundingVolumeProvider::
    ~QBoundingVolumeProvider()': the destructor: Python never removes a C++
    Qt3DRender::RayCasting::QBoundingVolumeProvider.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the C++ class of ours does not fill in every function it
  leaves open.

  What to expect
  --------------

  - The C++ Qt3DRender::RayCasting::QBoundingVolumeProvider is created at the
    first use, not by 'Qt3DRender::RayCasting::QBoundingVolumeProvider(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DRender::RayCasting::QBoundingVolumeProvider.
  - Each name of Qt's Qt3DRender::RayCasting::QBoundingVolumeProvider that
    has no cute function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::RayCasting::QBoundingVolumeProvider'

  #  The functions Qt calls itself that
  #  Qt3DRender::RayCasting::QBoundingVolumeProvider is the first to declare
  #  and that cannot be handed to Python yet, each as Qt declares it. A class
  #  of a program that writes one of them anew is refused, since Qt would
  #  never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'boundingVolumes': (
          'QList<QBoundingVolume *> '
          'Qt3DRender::RayCasting::QBoundingVolumeProvider::boundingVolumes'
          '() const',
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def boundingVolumes(self) -> QList[Qt3DRender.RayCasting.QBoundingVolume]:
    """
    Calls Qt's 'QList<QBoundingVolume *>
    Qt3DRender::RayCasting::QBoundingVolumeProvider::boundingVolumes()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qboundingvolumeprovider.html

    Returns
    -------

    QList[Qt3DRender.RayCasting.QBoundingVolume]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QBoundingVolume *>
    #      Qt3DRender::RayCasting::QBoundingVolumeProvider::boundingVolumes()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender10RayCasting23QBoundingVolumeProvider15bound'
        'ingVolumesEv',
    )
    return QList[Qt3DRender.RayCasting.QBoundingVolume]._cuteOwning(address)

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::RayCasting::QBoundingVolumeProvider::
    QBoundingVolumeProvider()': the class is abstract, so C++ cannot make
    one, and the C++ class of ours does not fill in every function it leaves
    open.
    """
    raise NotImplementedError(
        "'Qt3DRender.RayCasting.QBoundingVolumeProvider.__init__' has no "
        "cute function yet. Qt's "
        "'Qt3DRender::RayCasting::QBoundingVolumeProvider::QBoundingVolumePr"
        "ovider()': the class is abstract, so C++ cannot make one, and the "
        "C++ class of ours does not fill in every function it leaves open.")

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
