"""
Qt3DRender::RayCasting::QRayCastingServicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qraycastingservice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::RayCasting::QRayCastingServicePrivate to be private:
#  it declares the class in a header it calls private. cutienator does not
#  care. Qt hands objects of the class out all the same, and a class we are
#  handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QRayCastingServicePrivate(Qt3DRender.RayCasting.QAbstractCollisionQueryServicePrivate):
  """
  The cute side of Qt's Qt3DRender::RayCasting::QRayCastingServicePrivate: a
  plain Python object standing in front of one C++
  Qt3DRender::RayCasting::QRayCastingServicePrivate.

  It is built on the cute
  'Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate', as Qt's
  Qt3DRender::RayCasting::QRayCastingServicePrivate is built on Qt's
  Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::RayCasting::QRayCastingServicePrivate
  that has a ritual and that Python can call so far, 1 name in all: 'q_func'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's Qt3DRender::RayCasting::QRayCastingServicePrivate that Python can read
  are attributes, 1 in all: 'm_handlesCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QRayCastingService
    *Qt3DRender::RayCasting::QRayCastingServicePrivate::q_func() const':
    takes in Python what 'QRayCastingService
    *Qt3DRender::RayCasting::QRayCastingServicePrivate::q_func()' takes.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ Qt3DRender::RayCasting::QRayCastingServicePrivate is created at
    the first use, not by
    'Qt3DRender::RayCasting::QRayCastingServicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DRender::RayCasting::QRayCastingServicePrivate.
  - Each name of Qt's Qt3DRender::RayCasting::QRayCastingServicePrivate that
    has no cute function yet, 'collides', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside
  #  Qt3DRender::RayCasting::QRayCastingServicePrivate, each a class in here
  #  as in C++.

  class Query(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    Qt3DRender::RayCasting::QRayCastingServicePrivate::Query: a plain Python
    object standing in front of one C++
    Qt3DRender::RayCasting::QRayCastingServicePrivate::Query.

    C++ hands a Qt3DRender::RayCasting::QRayCastingServicePrivate::Query
    around as a copy, so every C++
    Qt3DRender::RayCasting::QRayCastingServicePrivate::Query behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    Qt3DRender::RayCasting::QRayCastingServicePrivate::Query yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    Qt3DRender::RayCasting::QRayCastingServicePrivate::Query that Python can
    read are attributes, 2 in all: 'handle', 'ray'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::~Query()':
      the destructor: Python removes its C++
      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ Qt3DRender::RayCasting::QRayCastingServicePrivate::Query is
      created at the first use, not by
      'Qt3DRender::RayCasting::QRayCastingServicePrivate::Query(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query back gives a
      copy the ritual made for Python, in a new cute
      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::RayCasting::QRayCastingServicePrivate::Query'

    #  Qt's '~Qt3DRender::RayCasting::QRayCastingServicePrivate::Query()'.
    #  Naming it makes this a value class: Python owns every C++
    #  Qt3DRender::RayCasting::QRayCastingServicePrivate::Query behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DRender10RayCasting25QRayCastingServicePrivate5QueryD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DRender::RayCasting::QRayCastingServicePrivate::Query, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    handle = Field()
    ray = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @handle.GET
    def _getHandle(self) -> int:
      """
      Reads Qt's data member 'Qt3DRender::RayCasting::QQueryHandle
      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::handle'.
      """
      #  reads the data member QQueryHandle
      #      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::handle
      return self.uglySide.call(
          'ritual_get_10Qt3DRender10RayCasting25QRayCastingServicePrivate5Q'
          'uery6handle',
      )

    @ray.GET
    def _getRay(self) -> Qt3DRender.RayCasting.QRay3D:
      """
      Reads Qt's data member 'Qt3DRender::RayCasting::QRay3D
      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::ray' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRay3D
      #      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::ray
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender10RayCasting25QRayCastingServicePrivate5Q'
          'uery3ray',
      )
      return Qt3DRender.RayCasting.QRay3D._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @handle.SET
    def _setHandle(self, value: int) -> None:
      """
      Writes Qt's data member 'Qt3DRender::RayCasting::QQueryHandle
      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::handle'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('handle', value, int)
      #  writes the data member QQueryHandle
      #      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::handle
      self.uglySide.call(
          'ritual_set_10Qt3DRender10RayCasting25QRayCastingServicePrivate5Q'
          'uery6handle',
          value,
      )

    @ray.SET
    def _setRay(self, value: Qt3DRender.RayCasting.QRay3D) -> None:
      """
      Writes Qt's data member 'Qt3DRender::RayCasting::QRay3D
      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::ray'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.RayCasting.QRay3D):
        raise TypeException('ray', value, Qt3DRender.RayCasting.QRay3D)
      #  writes the data member QRay3D
      #      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::ray
      self.uglySide.call(
          'ritual_set_10Qt3DRender10RayCasting25QRayCastingServicePrivate5Q'
          'uery3ray',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Query:
      """
      Gives a new Qt3DRender::RayCasting::QRayCastingServicePrivate::Query
      made by Qt's copy constructor: a C++
      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query of its own,
      which Python owns, holding what this one holds.
      """
      return QRayCastingServicePrivate.Query(self)

    def __deepcopy__(self, memo: dict) -> Query:
      """As '__copy__': C++ copies a Qt3DRender::RayCasting::QRayCastingServicePrivate::Query whole."""
      return QRayCastingServicePrivate.Query(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::Query()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-raycasting-qraycastingserviceprivate-query.html
      """
      #  Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::Query()
      self._noteCreation(
          QRayCastingServicePrivate.Query, lambda: Rituals.call(
              'ritual_ZN10Qt3DRender10RayCasting25QRayCastingServicePrivate'
              '5QueryC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRayCastingServicePrivate.Query) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::Query(const
      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-raycasting-qraycastingserviceprivate-query.html

      Parameters
      ----------

      other : QRayCastingServicePrivate.Query
        Passed on as a value: Qt reads the C++
        Qt3DRender::RayCasting::QRayCastingServicePrivate::Query, which stays
        Python's own.
      """
      #  Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::Query(
      #      const Qt3DRender::RayCasting::QRayCastingServicePrivate::Query
      #      &other)
      self._noteCreation(
          QRayCastingServicePrivate.Query, lambda: Rituals.call(
              'ritual_ZN10Qt3DRender10RayCasting25QRayCastingServicePrivate'
              '5QueryC1ERKS2_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::RayCasting::QRayCastingServicePrivate'

  #  What C++ makes a Qt3DRender::RayCasting::QRayCastingServicePrivate of,
  #  unasked, where a Qt3DRender::RayCasting::QRayCastingServicePrivate is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a
  #  Qt3DRender::RayCasting::QRayCastingServicePrivate is taken makes one of
  #  it; see 'CuteSpace'.
  __implicit_from__ = ('str',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DRender::RayCasting::QRayCastingServicePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_handlesCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_handlesCount.GET
  def _getM_handlesCount(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt
    Qt3DRender::RayCasting::QRayCastingServicePrivate::m_handlesCount' in
    place: what it gives stands for the member itself, and a change made
    through it changes this
    Qt3DRender::RayCasting::QRayCastingServicePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAtomicInt
    #      Qt3DRender::RayCasting::QRayCastingServicePrivate::m_handlesCount
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender10RayCasting25QRayCastingServicePrivate14m_'
        'handlesCount',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_handlesCount.SET
  def _setM_handlesCount(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt
    Qt3DRender::RayCasting::QRayCastingServicePrivate::m_handlesCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('m_handlesCount', value, QAtomicInt)
    #  writes the data member QAtomicInt
    #      Qt3DRender::RayCasting::QRayCastingServicePrivate::m_handlesCount
    self.uglySide.call(
        'ritual_set_10Qt3DRender10RayCasting25QRayCastingServicePrivate14m_'
        'handlesCount',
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

  @overload(str)
  def __init__(self, description: str) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::RayCasting::QRayCastingServicePrivate::
    QRayCastingServicePrivate(const QString &description)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qraycastingserviceprivate.html

    Parameters
    ----------

    description : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  Qt3DRender::RayCasting::QRayCastingServicePrivate::
    #      QRayCastingServicePrivate(const QString &description)
    self._noteCreation(QRayCastingServicePrivate, lambda: Rituals.call(
        'ritual_ZN10Qt3DRender10RayCasting25QRayCastingServicePrivateC1ERK7'
        'QString',
        description,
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

  def q_func(self) -> Optional[Qt3DRender.RayCasting.QRayCastingService]:
    """
    Calls Qt's 'QRayCastingService
    *Qt3DRender::RayCasting::QRayCastingServicePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qraycastingserviceprivate.html

    Returns
    -------

    Optional[Qt3DRender.RayCasting.QRayCastingService]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRayCastingService
    #      *Qt3DRender::RayCasting::QRayCastingServicePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender10RayCasting25QRayCastingServicePrivate6q_fun'
        'cEv',
    )
    return Qt3DRender.RayCasting.QRayCastingService._cuteAt(address)

  @staticmethod
  def collides(*__, **_) -> Never:
    """
    - Qt's 'QCollisionQueryResult
      Qt3DRender::RayCasting::QRayCastingServicePrivate::collides(const
      QRay3D &ray, QBoundingVolumeProvider *provider,
      QAbstractCollisionQueryService::QueryMode mode, const QQueryHandle
      &handle)': Qt's library has no name for it, and its code in Qt's source
      does not compile apart from its file: no member named 'intersects' in
      'Qt3DRender::RayCasting::QCollisionQueryResult::Hit'.
    - Qt's 'QCollisionQueryResult::Hit
      Qt3DRender::RayCasting::QRayCastingServicePrivate::collides(const
      QRay3D &ray, const QBoundingVolume *volume)': Qt's library has no name
      for it, and its code in Qt's source does not compile apart from its
      file: unknown type name 'Hit'; did you mean
      'QCollisionQueryResult::Hit'?.
    """
    raise NotImplementedError(
        "'Qt3DRender.RayCasting.QRayCastingServicePrivate.collides' has no "
        "cute function yet. Qt's 'QCollisionQueryResult "
        "Qt3DRender::RayCasting::QRayCastingServicePrivate::collides(const "
        "QRay3D &ray, QBoundingVolumeProvider *provider, "
        "QAbstractCollisionQueryService::QueryMode mode, const QQueryHandle "
        "&handle)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: no member named "
        "'intersects' in "
        "'Qt3DRender::RayCasting::QCollisionQueryResult::Hit'. Qt's "
        "'QCollisionQueryResult::Hit "
        "Qt3DRender::RayCasting::QRayCastingServicePrivate::collides(const "
        "QRay3D &ray, const QBoundingVolume *volume)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: unknown type name 'Hit'; did you mean "
        "'QCollisionQueryResult::Hit'?.")
