"""
Qt3DRender::QPickTriangleEventPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qpicktriangleevent_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QPickTriangleEventPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPickTriangleEventPrivate(Qt3DRender.QPickEventPrivate):
  """
  The cute side of Qt's Qt3DRender::QPickTriangleEventPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QPickTriangleEventPrivate.

  It is built on the cute 'Qt3DRender::QPickEventPrivate', as Qt's
  Qt3DRender::QPickTriangleEventPrivate is built on Qt's
  Qt3DRender::QPickEventPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QPickTriangleEventPrivate that has a
  ritual and that Python can call so far, 2 names in all: 'get', 'clone'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QPickTriangleEventPrivate that Python can read are attributes,
  5 in all: 'm_triangleIndex', 'm_vertex1Index', 'm_vertex2Index',
  'm_vertex3Index', 'm_uvw'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::QPickTriangleEventPrivate is created at the first
    use, not by 'Qt3DRender::QPickTriangleEventPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QPickTriangleEventPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DRender.QPickTriangleEvent'])
  @overload(NoneType)
  def get(
      ev: Optional[Qt3DRender.QPickTriangleEvent],
  ) -> Optional[QPickTriangleEventPrivate]:
    """
    Calls Qt's 'const QPickTriangleEventPrivate
    *Qt3DRender::QPickTriangleEventPrivate::get(const QPickTriangleEvent
    *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpicktriangleeventprivate.html#get

    Parameters
    ----------

    ev : Optional[Qt3DRender.QPickTriangleEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPickTriangleEventPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QPickTriangleEventPrivate
    #      *Qt3DRender::QPickTriangleEventPrivate::get(const
    #      QPickTriangleEvent *ev)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender25QPickTriangleEventPrivate3getEPKNS_18QPickT'
        'riangleEventE',
        CuteMixin._addressOf(ev),
    )
    return QPickTriangleEventPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QPickTriangleEventPrivate'

  #  A C++ Qt3DRender::QPickTriangleEventPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QPickTriangleEventPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QPickTriangleEventPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_triangleIndex = Field()
  m_vertex1Index = Field()
  m_vertex2Index = Field()
  m_vertex3Index = Field()
  m_uvw = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_triangleIndex.GET
  def _getM_triangleIndex(self) -> int:
    """
    Reads Qt's data member 'uint
    Qt3DRender::QPickTriangleEventPrivate::m_triangleIndex'.
    """
    #  reads the data member uint
    #      Qt3DRender::QPickTriangleEventPrivate::m_triangleIndex
    return self.uglySide.call(
        'ritual_get_10Qt3DRender25QPickTriangleEventPrivate15m_triangleInde'
        'x',
    )

  @m_vertex1Index.GET
  def _getM_vertex1Index(self) -> int:
    """
    Reads Qt's data member 'uint
    Qt3DRender::QPickTriangleEventPrivate::m_vertex1Index'.
    """
    #  reads the data member uint
    #      Qt3DRender::QPickTriangleEventPrivate::m_vertex1Index
    return self.uglySide.call(
        'ritual_get_10Qt3DRender25QPickTriangleEventPrivate14m_vertex1Index',
    )

  @m_vertex2Index.GET
  def _getM_vertex2Index(self) -> int:
    """
    Reads Qt's data member 'uint
    Qt3DRender::QPickTriangleEventPrivate::m_vertex2Index'.
    """
    #  reads the data member uint
    #      Qt3DRender::QPickTriangleEventPrivate::m_vertex2Index
    return self.uglySide.call(
        'ritual_get_10Qt3DRender25QPickTriangleEventPrivate14m_vertex2Index',
    )

  @m_vertex3Index.GET
  def _getM_vertex3Index(self) -> int:
    """
    Reads Qt's data member 'uint
    Qt3DRender::QPickTriangleEventPrivate::m_vertex3Index'.
    """
    #  reads the data member uint
    #      Qt3DRender::QPickTriangleEventPrivate::m_vertex3Index
    return self.uglySide.call(
        'ritual_get_10Qt3DRender25QPickTriangleEventPrivate14m_vertex3Index',
    )

  @m_uvw.GET
  def _getM_uvw(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DRender::QPickTriangleEventPrivate::m_uvw' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QPickTriangleEventPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DRender::QPickTriangleEventPrivate::m_uvw
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender25QPickTriangleEventPrivate5m_uvw',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  def clone(self) -> Optional[Qt3DRender.QPickTriangleEvent]:
    """
    Calls Qt's 'QPickTriangleEvent
    *Qt3DRender::QPickTriangleEventPrivate::clone() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpicktriangleeventprivate.html#clone

    Returns
    -------

    Optional[Qt3DRender.QPickTriangleEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPickTriangleEvent *Qt3DRender::QPickTriangleEventPrivate::clone()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender25QPickTriangleEventPrivate5cloneEv',
    )
    return Qt3DRender.QPickTriangleEvent._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_triangleIndex.SET
  def _setM_triangleIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    Qt3DRender::QPickTriangleEventPrivate::m_triangleIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_triangleIndex', value, int)
    #  writes the data member uint
    #      Qt3DRender::QPickTriangleEventPrivate::m_triangleIndex
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QPickTriangleEventPrivate15m_triangleInde'
        'x',
        value,
    )

  @m_vertex1Index.SET
  def _setM_vertex1Index(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    Qt3DRender::QPickTriangleEventPrivate::m_vertex1Index'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertex1Index', value, int)
    #  writes the data member uint
    #      Qt3DRender::QPickTriangleEventPrivate::m_vertex1Index
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QPickTriangleEventPrivate14m_vertex1Index',
        value,
    )

  @m_vertex2Index.SET
  def _setM_vertex2Index(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    Qt3DRender::QPickTriangleEventPrivate::m_vertex2Index'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertex2Index', value, int)
    #  writes the data member uint
    #      Qt3DRender::QPickTriangleEventPrivate::m_vertex2Index
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QPickTriangleEventPrivate14m_vertex2Index',
        value,
    )

  @m_vertex3Index.SET
  def _setM_vertex3Index(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    Qt3DRender::QPickTriangleEventPrivate::m_vertex3Index'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertex3Index', value, int)
    #  writes the data member uint
    #      Qt3DRender::QPickTriangleEventPrivate::m_vertex3Index
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QPickTriangleEventPrivate14m_vertex3Index',
        value,
    )

  @m_uvw.SET
  def _setM_uvw(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::QPickTriangleEventPrivate::m_uvw'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_uvw', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::QPickTriangleEventPrivate::m_uvw
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QPickTriangleEventPrivate5m_uvw',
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QPickTriangleEventPrivate::QPickTriangleEventPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpicktriangleeventprivate.html
    """
    #  Qt3DRender::QPickTriangleEventPrivate::QPickTriangleEventPrivate()
    self._noteCreation(QPickTriangleEventPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender25QPickTriangleEventPrivateC1Ev',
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
