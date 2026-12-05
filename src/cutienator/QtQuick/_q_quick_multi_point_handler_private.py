"""
QQuickMultiPointHandlerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickmultipointhandler_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickMultiPointHandlerPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuickPointerDeviceHandlerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaProperty
  from . import QQuickMultiPointHandler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickMultiPointHandler = WAIT['QQuickMultiPointHandler']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickMultiPointHandlerPrivate(QQuickPointerDeviceHandlerPrivate):
  """
  The cute side of Qt's QQuickMultiPointHandlerPrivate: a plain Python object
  standing in front of one C++ QQuickMultiPointHandlerPrivate.

  It is built on the cute 'QQuickPointerDeviceHandlerPrivate', as Qt's
  QQuickMultiPointHandlerPrivate is built on Qt's
  QQuickPointerDeviceHandlerPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickMultiPointHandlerPrivate that has a ritual and
  that Python can call so far, 4 names in all: 'q_func', 'get',
  'xMetaProperty', 'yMetaProperty'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickMultiPointHandlerPrivate that
  Python can read are attributes, 6 in all: 'currentPoints', 'centroid',
  'minimumPointCount', 'maximumPointCount', 'xProperty', 'yProperty'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickMultiPointHandler
    *QQuickMultiPointHandlerPrivate::q_func() const': takes in Python what
    'QQuickMultiPointHandler *QQuickMultiPointHandlerPrivate::q_func()'
    takes.
  - Qt's 'const QQuickMultiPointHandlerPrivate
    *QQuickMultiPointHandlerPrivate::get(const QQuickMultiPointHandler *q)':
    takes in Python what 'QQuickMultiPointHandlerPrivate
    *QQuickMultiPointHandlerPrivate::get(QQuickMultiPointHandler *q)' takes.

  What to expect
  --------------

  - The C++ QQuickMultiPointHandlerPrivate is created at the first use, not
    by 'QQuickMultiPointHandlerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickMultiPointHandlerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickMultiPointHandler)
  @overload(NoneType)
  def get(
      q: Optional[QQuickMultiPointHandler],
  ) -> Optional[QQuickMultiPointHandlerPrivate]:
    """
    Calls Qt's 'QQuickMultiPointHandlerPrivate
    *QQuickMultiPointHandlerPrivate::get(QQuickMultiPointHandler *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointhandlerprivate.html#get

    Parameters
    ----------

    q : Optional[QQuickMultiPointHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickMultiPointHandlerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickMultiPointHandlerPrivate
    #      *QQuickMultiPointHandlerPrivate::get(QQuickMultiPointHandler *q)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN30QQuickMultiPointHandlerPrivate3getEP23QQuickMultiPointH'
        'andler',
        CuteMixin._addressOf(q),
    )
    return QQuickMultiPointHandlerPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickMultiPointHandlerPrivate'

  #  A C++ QQuickMultiPointHandlerPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickMultiPointHandlerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickMultiPointHandlerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  currentPoints = Field()
  centroid = Field()
  minimumPointCount = Field()
  maximumPointCount = Field()
  xProperty = Field()
  yProperty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentPoints.GET
  def _getCurrentPoints(self) -> QList[QQuickHandlerPoint]:
    """
    Reads Qt's data member 'QList<QQuickHandlerPoint>
    QQuickMultiPointHandlerPrivate::currentPoints' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickMultiPointHandlerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QQuickHandlerPoint>
    #      QQuickMultiPointHandlerPrivate::currentPoints
    address = self.uglySide.call(
        'ritual_get_30QQuickMultiPointHandlerPrivate13currentPoints',
    )
    from . import QQuickHandlerPoint
    return QList[QQuickHandlerPoint]._cuteInside(address, self)

  @centroid.GET
  def _getCentroid(self) -> QQuickHandlerPoint:
    """
    Reads Qt's data member 'QQuickHandlerPoint
    QQuickMultiPointHandlerPrivate::centroid' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickMultiPointHandlerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QQuickHandlerPoint
    #      QQuickMultiPointHandlerPrivate::centroid
    address = self.uglySide.call(
        'ritual_get_30QQuickMultiPointHandlerPrivate8centroid',
    )
    from . import QQuickHandlerPoint
    return QQuickHandlerPoint._cuteInside(address, self)

  @minimumPointCount.GET
  def _getMinimumPointCount(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickMultiPointHandlerPrivate::minimumPointCount'.
    """
    #  reads the data member int
    #      QQuickMultiPointHandlerPrivate::minimumPointCount
    return self.uglySide.call(
        'ritual_get_30QQuickMultiPointHandlerPrivate17minimumPointCount',
    )

  @maximumPointCount.GET
  def _getMaximumPointCount(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickMultiPointHandlerPrivate::maximumPointCount'.
    """
    #  reads the data member int
    #      QQuickMultiPointHandlerPrivate::maximumPointCount
    return self.uglySide.call(
        'ritual_get_30QQuickMultiPointHandlerPrivate17maximumPointCount',
    )

  @xProperty.GET
  def _getXProperty(self) -> QMetaProperty:
    """
    Reads Qt's data member 'QMetaProperty
    QQuickMultiPointHandlerPrivate::xProperty' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickMultiPointHandlerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMetaProperty
    #      QQuickMultiPointHandlerPrivate::xProperty
    address = self.uglySide.call(
        'ritual_get_30QQuickMultiPointHandlerPrivate9xProperty',
    )
    from ..QtCore import QMetaProperty
    return QMetaProperty._cuteInside(address, self)

  @yProperty.GET
  def _getYProperty(self) -> QMetaProperty:
    """
    Reads Qt's data member 'QMetaProperty
    QQuickMultiPointHandlerPrivate::yProperty' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickMultiPointHandlerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMetaProperty
    #      QQuickMultiPointHandlerPrivate::yProperty
    address = self.uglySide.call(
        'ritual_get_30QQuickMultiPointHandlerPrivate9yProperty',
    )
    from ..QtCore import QMetaProperty
    return QMetaProperty._cuteInside(address, self)

  def xMetaProperty(self) -> Optional[QMetaProperty]:
    """
    Calls Qt's 'QMetaProperty
    &QQuickMultiPointHandlerPrivate::xMetaProperty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointhandlerprivate.html#xMetaProperty

    Returns
    -------

    Optional[QMetaProperty]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QMetaProperty &QQuickMultiPointHandlerPrivate::xMetaProperty() const
    address = self.uglySide.call(
        'ritual_ZNK30QQuickMultiPointHandlerPrivate13xMetaPropertyEv',
    )
    from ..QtCore import QMetaProperty
    return QMetaProperty._cuteAt(address)

  def yMetaProperty(self) -> Optional[QMetaProperty]:
    """
    Calls Qt's 'QMetaProperty
    &QQuickMultiPointHandlerPrivate::yMetaProperty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointhandlerprivate.html#yMetaProperty

    Returns
    -------

    Optional[QMetaProperty]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QMetaProperty &QQuickMultiPointHandlerPrivate::yMetaProperty() const
    address = self.uglySide.call(
        'ritual_ZNK30QQuickMultiPointHandlerPrivate13yMetaPropertyEv',
    )
    from ..QtCore import QMetaProperty
    return QMetaProperty._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentPoints.SET
  def _setCurrentPoints(self, value: QList[QQuickHandlerPoint]) -> None:
    """
    Writes Qt's data member 'QList<QQuickHandlerPoint>
    QQuickMultiPointHandlerPrivate::currentPoints'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQuickHandlerPoint
    if isinstance(value, (list, tuple)):
      value = QList[QQuickHandlerPoint](value)
    if not isinstance(value, QList[QQuickHandlerPoint]):
      raise TypeException('currentPoints', value, QList[QQuickHandlerPoint])
    #  writes the data member QList<QQuickHandlerPoint>
    #      QQuickMultiPointHandlerPrivate::currentPoints
    self.uglySide.call(
        'ritual_set_30QQuickMultiPointHandlerPrivate13currentPoints',
        self._valueOf(value),
    )

  @centroid.SET
  def _setCentroid(self, value: QQuickHandlerPoint) -> None:
    """
    Writes Qt's data member 'QQuickHandlerPoint
    QQuickMultiPointHandlerPrivate::centroid'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickHandlerPoint
    if not isinstance(value, QQuickHandlerPoint):
      raise TypeException('centroid', value, QQuickHandlerPoint)
    #  writes the data member QQuickHandlerPoint
    #      QQuickMultiPointHandlerPrivate::centroid
    self.uglySide.call(
        'ritual_set_30QQuickMultiPointHandlerPrivate8centroid',
        self._valueOf(value),
    )

  @minimumPointCount.SET
  def _setMinimumPointCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickMultiPointHandlerPrivate::minimumPointCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minimumPointCount', value, int)
    #  writes the data member int
    #      QQuickMultiPointHandlerPrivate::minimumPointCount
    self.uglySide.call(
        'ritual_set_30QQuickMultiPointHandlerPrivate17minimumPointCount',
        value,
    )

  @maximumPointCount.SET
  def _setMaximumPointCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickMultiPointHandlerPrivate::maximumPointCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumPointCount', value, int)
    #  writes the data member int
    #      QQuickMultiPointHandlerPrivate::maximumPointCount
    self.uglySide.call(
        'ritual_set_30QQuickMultiPointHandlerPrivate17maximumPointCount',
        value,
    )

  @xProperty.SET
  def _setXProperty(self, value: QMetaProperty) -> None:
    """
    Writes Qt's data member 'QMetaProperty
    QQuickMultiPointHandlerPrivate::xProperty'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaProperty
    if not isinstance(value, QMetaProperty):
      raise TypeException('xProperty', value, QMetaProperty)
    #  writes the data member QMetaProperty
    #      QQuickMultiPointHandlerPrivate::xProperty
    self.uglySide.call(
        'ritual_set_30QQuickMultiPointHandlerPrivate9xProperty',
        self._valueOf(value),
    )

  @yProperty.SET
  def _setYProperty(self, value: QMetaProperty) -> None:
    """
    Writes Qt's data member 'QMetaProperty
    QQuickMultiPointHandlerPrivate::yProperty'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaProperty
    if not isinstance(value, QMetaProperty):
      raise TypeException('yProperty', value, QMetaProperty)
    #  writes the data member QMetaProperty
    #      QQuickMultiPointHandlerPrivate::yProperty
    self.uglySide.call(
        'ritual_set_30QQuickMultiPointHandlerPrivate9yProperty',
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

  @overload(int, int)
  def __init__(self, minPointCount: int, maxPointCount: int) -> None:
    """
    Notes what was given, for Qt's
    'QQuickMultiPointHandlerPrivate::QQuickMultiPointHandlerPrivate(int
    minPointCount, int maxPointCount)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointhandlerprivate.html

    Parameters
    ----------

    minPointCount : int
      Passed on as it is.

    maxPointCount : int
      Passed on as it is.
    """
    #  QQuickMultiPointHandlerPrivate::QQuickMultiPointHandlerPrivate(int
    #      minPointCount, int maxPointCount)
    self._noteCreation(
        QQuickMultiPointHandlerPrivate, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN30QQuickMultiPointHandlerPrivateC1Eii',
            minPointCount, maxPointCount,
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

  def q_func(self) -> Optional[QQuickMultiPointHandler]:
    """
    Calls Qt's 'QQuickMultiPointHandler
    *QQuickMultiPointHandlerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmultipointhandlerprivate.html#q_func

    Returns
    -------

    Optional[QQuickMultiPointHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickMultiPointHandler *QQuickMultiPointHandlerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN30QQuickMultiPointHandlerPrivate6q_funcEv',
    )
    from . import QQuickMultiPointHandler
    return QQuickMultiPointHandler._cuteAt(address)
