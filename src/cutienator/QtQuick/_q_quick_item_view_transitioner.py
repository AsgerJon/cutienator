"""
QQuickItemViewTransitioner binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitemviewtransition_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickItemViewTransitioner to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QQuickItemViewTransitionChangeListener
  from . import QQuickItemViewTransitionableItem, QQuickTransition
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickItemViewTransitionChangeListener = WAIT['QQuickItemViewTransitionChangeListener']
  QQuickItemViewTransitionableItem = WAIT['QQuickItemViewTransitionableItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickItemViewTransitioner(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickItemViewTransitioner: a plain Python object
  standing in front of one C++ QQuickItemViewTransitioner.

  C++ hands a QQuickItemViewTransitioner around as a copy, so every C++
  QQuickItemViewTransitioner behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuickItemViewTransitioner that has a ritual and
  that Python can call so far, 11 names in all: 'canTransition',
  'transitionNextReposition', 'addToTargetLists', 'resetTargetLists',
  'transitionObject', 'targetIndexes', 'targetItems',
  'setPopulateTransitionEnabled', 'populateTransitionEnabled',
  'setChangeListener', 'finishedTransition'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQuickItemViewTransitioner
  that Python can read are attributes, 8 in all: 'addTransitionIndexes',
  'moveTransitionIndexes', 'removeTransitionIndexes', 'addTransitionTargets',
  'moveTransitionTargets', 'removeTransitionTargets', 'changeListener',
  'usePopulateTransition'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickItemViewTransitioner::~QQuickItemViewTransitioner()': the
    destructor: Python removes its C++ QQuickItemViewTransitioner by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuickItemViewTransitioner is created at the first use, not by
    'QQuickItemViewTransitioner(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickItemViewTransitioner back gives a copy the
    ritual made for Python, in a new cute QQuickItemViewTransitioner.
  """

  #  The enums Qt writes inside QQuickItemViewTransitioner, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class TransitionType(CuteNum):
    """
    The enum 'QQuickItemViewTransitioner::TransitionType' of Qt, with the 5
    names Qt gives in it.
    """

    NoTransition = Kee[int](0)
    PopulateTransition = Kee[int](1)
    AddTransition = Kee[int](2)
    MoveTransition = Kee[int](3)
    RemoveTransition = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickItemViewTransitioner'

  #  Qt's '~QQuickItemViewTransitioner()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickItemViewTransitioner behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QQuickItemViewTransitionerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickItemViewTransitioner, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  addTransitionIndexes = Field()
  moveTransitionIndexes = Field()
  removeTransitionIndexes = Field()
  addTransitionTargets = Field()
  moveTransitionTargets = Field()
  removeTransitionTargets = Field()
  changeListener = Field()
  usePopulateTransition = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @addTransitionIndexes.GET
  def _getAddTransitionIndexes(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QQuickItemViewTransitioner::addTransitionIndexes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickItemViewTransitioner. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int>
    #      QQuickItemViewTransitioner::addTransitionIndexes
    address = self.uglySide.call(
        'ritual_get_26QQuickItemViewTransitioner20addTransitionIndexes',
    )
    return QList[int]._cuteInside(address, self)

  @moveTransitionIndexes.GET
  def _getMoveTransitionIndexes(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QQuickItemViewTransitioner::moveTransitionIndexes' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickItemViewTransitioner. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<int>
    #      QQuickItemViewTransitioner::moveTransitionIndexes
    address = self.uglySide.call(
        'ritual_get_26QQuickItemViewTransitioner21moveTransitionIndexes',
    )
    return QList[int]._cuteInside(address, self)

  @removeTransitionIndexes.GET
  def _getRemoveTransitionIndexes(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QQuickItemViewTransitioner::removeTransitionIndexes' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickItemViewTransitioner. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<int>
    #      QQuickItemViewTransitioner::removeTransitionIndexes
    address = self.uglySide.call(
        'ritual_get_26QQuickItemViewTransitioner23removeTransitionIndexes',
    )
    return QList[int]._cuteInside(address, self)

  @addTransitionTargets.GET
  def _getAddTransitionTargets(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QQuickItemViewTransitioner::addTransitionTargets' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickItemViewTransitioner. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QObject *>
    #      QQuickItemViewTransitioner::addTransitionTargets
    address = self.uglySide.call(
        'ritual_get_26QQuickItemViewTransitioner20addTransitionTargets',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  @moveTransitionTargets.GET
  def _getMoveTransitionTargets(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QQuickItemViewTransitioner::moveTransitionTargets' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickItemViewTransitioner. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QObject *>
    #      QQuickItemViewTransitioner::moveTransitionTargets
    address = self.uglySide.call(
        'ritual_get_26QQuickItemViewTransitioner21moveTransitionTargets',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  @removeTransitionTargets.GET
  def _getRemoveTransitionTargets(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QQuickItemViewTransitioner::removeTransitionTargets' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickItemViewTransitioner. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QObject *>
    #      QQuickItemViewTransitioner::removeTransitionTargets
    address = self.uglySide.call(
        'ritual_get_26QQuickItemViewTransitioner23removeTransitionTargets',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  @changeListener.GET
  def _getChangeListener(
      self,
  ) -> Optional[QQuickItemViewTransitionChangeListener]:
    """
    Reads Qt's data member 'QQuickItemViewTransitionChangeListener *
    QQuickItemViewTransitioner::changeListener'.
    """
    #  reads the data member QQuickItemViewTransitionChangeListener *
    #      QQuickItemViewTransitioner::changeListener
    address = self.uglySide.call(
        'ritual_get_26QQuickItemViewTransitioner14changeListener',
    )
    from . import QQuickItemViewTransitionChangeListener
    return QQuickItemViewTransitionChangeListener._cuteAt(address)

  @usePopulateTransition.GET
  def _getUsePopulateTransition(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickItemViewTransitioner::usePopulateTransition'.
    """
    #  reads the data member bool
    #      QQuickItemViewTransitioner::usePopulateTransition
    return self.uglySide.call(
        'ritual_get_26QQuickItemViewTransitioner21usePopulateTransition',
    )

  @overload(TransitionType, bool)
  def canTransition(self, type: TransitionType, asTarget: bool) -> bool:
    """
    Calls Qt's 'bool
    QQuickItemViewTransitioner::canTransition(QQuickItemViewTransitioner::
    TransitionType type, bool asTarget) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitioner.html#canTransition

    Parameters
    ----------

    type : TransitionType
      Passed on as its number.

    asTarget : bool
      Passed on as it is.
    """
    #  bool QQuickItemViewTransitioner::canTransition(
    #      QQuickItemViewTransitioner::TransitionType type, bool asTarget)
    #      const
    return self.uglySide.call(
        'ritual_ZNK26QQuickItemViewTransitioner13canTransitionENS_14Transit'
        'ionTypeEb',
        type.value, asTarget,
    )

  @overload(TransitionType, bool)
  def transitionObject(
      self,
      type: TransitionType,
      asTarget: bool,
  ) -> Optional[QQuickTransition]:
    """
    Calls Qt's 'QQuickTransition
    *QQuickItemViewTransitioner::transitionObject(
    QQuickItemViewTransitioner::TransitionType type, bool asTarget) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitioner.html#transitionObject

    Parameters
    ----------

    type : TransitionType
      Passed on as its number.

    asTarget : bool
      Passed on as it is.

    Returns
    -------

    Optional[QQuickTransition]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTransition *QQuickItemViewTransitioner::transitionObject(
    #      QQuickItemViewTransitioner::TransitionType type, bool asTarget)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickItemViewTransitioner16transitionObjectENS_14Tran'
        'sitionTypeEb',
        type.value, asTarget,
    )
    from . import QQuickTransition
    return QQuickTransition._cuteAt(address)

  @overload(TransitionType)
  def targetIndexes(self, type: TransitionType) -> QList[int]:
    """
    Calls Qt's 'const QList<int>
    &QQuickItemViewTransitioner::targetIndexes(QQuickItemViewTransitioner::
    TransitionType type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitioner.html#targetIndexes

    Parameters
    ----------

    type : TransitionType
      Passed on as its number.

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<int> &QQuickItemViewTransitioner::targetIndexes(
    #      QQuickItemViewTransitioner::TransitionType type) const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickItemViewTransitioner13targetIndexesENS_14Transit'
        'ionTypeE',
        type.value,
    )
    return QList[int]._cuteOwning(address)

  @overload(TransitionType)
  def targetItems(self, type: TransitionType) -> QList[QObject]:
    """
    Calls Qt's 'const QList<QObject *>
    &QQuickItemViewTransitioner::targetItems(QQuickItemViewTransitioner::
    TransitionType type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitioner.html#targetItems

    Parameters
    ----------

    type : TransitionType
      Passed on as its number.

    Returns
    -------

    QList[QObject]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QObject *> &QQuickItemViewTransitioner::targetItems(
    #      QQuickItemViewTransitioner::TransitionType type) const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickItemViewTransitioner11targetItemsENS_14Transitio'
        'nTypeE',
        type.value,
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteOwning(address)

  def populateTransitionEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewTransitioner::populateTransitionEnabled()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitioner.html
    """
    #  bool QQuickItemViewTransitioner::populateTransitionEnabled() const
    return self.uglySide.call(
        'ritual_ZNK26QQuickItemViewTransitioner25populateTransitionEnabledE'
        'v',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @addTransitionIndexes.SET
  def _setAddTransitionIndexes(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QQuickItemViewTransitioner::addTransitionIndexes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('addTransitionIndexes', value, QList[int])
    #  writes the data member QList<int>
    #      QQuickItemViewTransitioner::addTransitionIndexes
    self.uglySide.call(
        'ritual_set_26QQuickItemViewTransitioner20addTransitionIndexes',
        self._valueOf(value),
    )

  @moveTransitionIndexes.SET
  def _setMoveTransitionIndexes(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QQuickItemViewTransitioner::moveTransitionIndexes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('moveTransitionIndexes', value, QList[int])
    #  writes the data member QList<int>
    #      QQuickItemViewTransitioner::moveTransitionIndexes
    self.uglySide.call(
        'ritual_set_26QQuickItemViewTransitioner21moveTransitionIndexes',
        self._valueOf(value),
    )

  @removeTransitionIndexes.SET
  def _setRemoveTransitionIndexes(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QQuickItemViewTransitioner::removeTransitionIndexes'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('removeTransitionIndexes', value, QList[int])
    #  writes the data member QList<int>
    #      QQuickItemViewTransitioner::removeTransitionIndexes
    self.uglySide.call(
        'ritual_set_26QQuickItemViewTransitioner23removeTransitionIndexes',
        self._valueOf(value),
    )

  @addTransitionTargets.SET
  def _setAddTransitionTargets(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QQuickItemViewTransitioner::addTransitionTargets'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('addTransitionTargets', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QQuickItemViewTransitioner::addTransitionTargets
    self.uglySide.call(
        'ritual_set_26QQuickItemViewTransitioner20addTransitionTargets',
        self._valueOf(value),
    )

  @moveTransitionTargets.SET
  def _setMoveTransitionTargets(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QQuickItemViewTransitioner::moveTransitionTargets'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('moveTransitionTargets', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QQuickItemViewTransitioner::moveTransitionTargets
    self.uglySide.call(
        'ritual_set_26QQuickItemViewTransitioner21moveTransitionTargets',
        self._valueOf(value),
    )

  @removeTransitionTargets.SET
  def _setRemoveTransitionTargets(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QQuickItemViewTransitioner::removeTransitionTargets'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('removeTransitionTargets', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QQuickItemViewTransitioner::removeTransitionTargets
    self.uglySide.call(
        'ritual_set_26QQuickItemViewTransitioner23removeTransitionTargets',
        self._valueOf(value),
    )

  @changeListener.SET
  def _setChangeListener(
      self,
      value: QQuickItemViewTransitionChangeListener,
  ) -> None:
    """
    Writes Qt's data member 'QQuickItemViewTransitionChangeListener *
    QQuickItemViewTransitioner::changeListener'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItemViewTransitionChangeListener
    if not isinstance(value, (QQuickItemViewTransitionChangeListener, NoneType)):
      raise TypeException(
          'changeListener', value, QQuickItemViewTransitionChangeListener, NoneType)
    #  writes the data member QQuickItemViewTransitionChangeListener *
    #      QQuickItemViewTransitioner::changeListener
    self.uglySide.call(
        'ritual_set_26QQuickItemViewTransitioner14changeListener',
        self._addressOf(value, 'QQuickItemViewTransitionChangeListener'),
    )

  @usePopulateTransition.SET
  def _setUsePopulateTransition(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewTransitioner::usePopulateTransition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('usePopulateTransition', value, bool)
    #  writes the data member bool
    #      QQuickItemViewTransitioner::usePopulateTransition
    self.uglySide.call(
        'ritual_set_26QQuickItemViewTransitioner21usePopulateTransition',
        value,
    )

  @overload(bool)
  def setPopulateTransitionEnabled(self, b: bool) -> None:
    """
    Calls Qt's 'void
    QQuickItemViewTransitioner::setPopulateTransitionEnabled(bool b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitioner.html

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QQuickItemViewTransitioner::setPopulateTransitionEnabled(bool b)
    self.uglySide.call(
        'ritual_ZN26QQuickItemViewTransitioner28setPopulateTransitionEnable'
        'dEb',
        b,
    )

  @overload(QQuickItemViewTransitionChangeListener)
  @overload(NoneType)
  def setChangeListener(
      self,
      obj: Optional[QQuickItemViewTransitionChangeListener],
  ) -> None:
    """
    Calls Qt's 'void QQuickItemViewTransitioner::setChangeListener(
    QQuickItemViewTransitionChangeListener *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitioner.html#setChangeListener

    Parameters
    ----------

    obj : Optional[QQuickItemViewTransitionChangeListener]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemViewTransitioner::setChangeListener(
    #      QQuickItemViewTransitionChangeListener *obj)
    self.uglySide.call(
        'ritual_ZN26QQuickItemViewTransitioner17setChangeListenerEP38QQuick'
        'ItemViewTransitionChangeListener',
        self._addressOf(obj, 'QQuickItemViewTransitionChangeListener'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickItemViewTransitioner:
    """
    Gives a new QQuickItemViewTransitioner made by Qt's copy constructor: a
    C++ QQuickItemViewTransitioner of its own, which Python owns, holding
    what this one holds.
    """
    return QQuickItemViewTransitioner(self)

  def __deepcopy__(self, memo: dict) -> QQuickItemViewTransitioner:
    """As '__copy__': C++ copies a QQuickItemViewTransitioner whole."""
    return QQuickItemViewTransitioner(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickItemViewTransitioner::QQuickItemViewTransitioner()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitioner.html
    """
    #  QQuickItemViewTransitioner::QQuickItemViewTransitioner()
    self._noteCreation(QQuickItemViewTransitioner, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QQuickItemViewTransitionerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickItemViewTransitioner) -> None:
    """
    Notes what was given, for Qt's
    'QQuickItemViewTransitioner::QQuickItemViewTransitioner(const
    QQuickItemViewTransitioner &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitioner.html

    Parameters
    ----------

    other : QQuickItemViewTransitioner
      Passed on as a value: Qt reads the C++ QQuickItemViewTransitioner,
      which stays Python's own.
    """
    #  QQuickItemViewTransitioner::QQuickItemViewTransitioner(const
    #      QQuickItemViewTransitioner &other)
    self._noteCreation(QQuickItemViewTransitioner, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QQuickItemViewTransitionerC1ERKS_',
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

  @overload(QQuickItemViewTransitionableItem, TransitionType, bool)
  @overload(NoneType, TransitionType, bool)
  def transitionNextReposition(
      self,
      item: Optional[QQuickItemViewTransitionableItem],
      type: TransitionType,
      isTarget: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuickItemViewTransitioner::transitionNextReposition(
    QQuickItemViewTransitionableItem *item,
    QQuickItemViewTransitioner::TransitionType type, bool isTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitioner.html

    Parameters
    ----------

    item : Optional[QQuickItemViewTransitionableItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : TransitionType
      Passed on as its number.

    isTarget : bool
      Passed on as it is.
    """
    #  void QQuickItemViewTransitioner::transitionNextReposition(
    #      QQuickItemViewTransitionableItem *item,
    #      QQuickItemViewTransitioner::TransitionType type, bool isTarget)
    self.uglySide.call(
        'ritual_ZN26QQuickItemViewTransitioner24transitionNextRepositionEP3'
        '2QQuickItemViewTransitionableItemNS_14TransitionTypeEb',
        self._addressOf(item), type.value, isTarget,
    )

  @overload(TransitionType, QQuickItemViewTransitionableItem, int)
  @overload(TransitionType, NoneType, int)
  def addToTargetLists(
      self,
      type: TransitionType,
      item: Optional[QQuickItemViewTransitionableItem],
      index: int,
  ) -> None:
    """
    Calls Qt's 'void QQuickItemViewTransitioner::addToTargetLists(
    QQuickItemViewTransitioner::TransitionType type,
    QQuickItemViewTransitionableItem *item, int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitioner.html#addToTargetLists

    Parameters
    ----------

    type : TransitionType
      Passed on as its number.

    item : Optional[QQuickItemViewTransitionableItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.
    """
    #  void QQuickItemViewTransitioner::addToTargetLists(
    #      QQuickItemViewTransitioner::TransitionType type,
    #      QQuickItemViewTransitionableItem *item, int index)
    self.uglySide.call(
        'ritual_ZN26QQuickItemViewTransitioner16addToTargetListsENS_14Trans'
        'itionTypeEP32QQuickItemViewTransitionableItemi',
        type.value, self._addressOf(item), index,
    )

  def resetTargetLists(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewTransitioner::resetTargetLists()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitioner.html#resetTargetLists
    """
    #  void QQuickItemViewTransitioner::resetTargetLists()
    self.uglySide.call(
        'ritual_ZN26QQuickItemViewTransitioner16resetTargetListsEv',
    )

  @overload(int, QQuickItemViewTransitionableItem)
  @overload(int, NoneType)
  @overload(NoneType, QQuickItemViewTransitionableItem)
  @overload(NoneType, NoneType)
  def finishedTransition(
      self,
      job: Optional[int],
      item: Optional[QQuickItemViewTransitionableItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickItemViewTransitioner::finishedTransition(
    QQuickItemViewTransitionJob *job, QQuickItemViewTransitionableItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitioner.html#finishedTransition

    Parameters
    ----------

    job : Optional[int]
      The address of a 'QQuickItemViewTransitionJob', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    item : Optional[QQuickItemViewTransitionableItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemViewTransitioner::finishedTransition(
    #      QQuickItemViewTransitionJob *job, QQuickItemViewTransitionableItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN26QQuickItemViewTransitioner18finishedTransitionEP27QQuic'
        'kItemViewTransitionJobP32QQuickItemViewTransitionableItem',
        job, self._addressOf(item),
    )
