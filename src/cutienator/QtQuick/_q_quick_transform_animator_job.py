"""
QQuickTransformAnimatorJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimatorjob_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTransformAnimatorJob to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QQuickAnimatorJob

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickItem = WAIT['QQuickItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTransformAnimatorJob(QQuickAnimatorJob):
  """
  The cute side of Qt's QQuickTransformAnimatorJob: a plain Python object
  standing in front of one C++ QQuickTransformAnimatorJob.

  It is built on the cute 'QQuickAnimatorJob', as Qt's
  QQuickTransformAnimatorJob is built on Qt's QQuickAnimatorJob, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTransformAnimatorJob that has a ritual and
  that Python can call so far, 4 names in all: 'commit', 'preSync',
  'setTarget', 'invalidate'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQuickTransformAnimatorJob that Python can read are attributes, 1 in all:
  'm_helper'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QQuickTransformAnimatorJob.

  What to expect
  --------------

  - The C++ QQuickTransformAnimatorJob is created at the first use, not by
    'QQuickTransformAnimatorJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTransformAnimatorJob.
  - Each name of Qt's QQuickTransformAnimatorJob that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside QQuickTransformAnimatorJob, each a class in
  #  here as in C++.

  class Helper(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickTransformAnimatorJob::Helper: a plain Python
    object standing in front of one C++ QQuickTransformAnimatorJob::Helper.

    C++ hands a QQuickTransformAnimatorJob::Helper around as a copy, so every
    C++ QQuickTransformAnimatorJob::Helper behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QQuickTransformAnimatorJob::Helper that has a
    ritual and that Python can call so far, 2 names in all: 'sync', 'commit'.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QQuickTransformAnimatorJob::Helper that Python can read are
    attributes, 11 in all: 'ref', 'item', 'node', 'ox', 'oy', 'dx', 'dy',
    'scale', 'rotation', 'wasSynced', 'wasChanged'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickTransformAnimatorJob::Helper::~Helper()': the destructor:
      Python removes its C++ QQuickTransformAnimatorJob::Helper by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QQuickTransformAnimatorJob::Helper is created at the first use,
      not by 'QQuickTransformAnimatorJob::Helper(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickTransformAnimatorJob::Helper back gives a
      copy the ritual made for Python, in a new cute
      QQuickTransformAnimatorJob::Helper.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickTransformAnimatorJob::Helper'

    #  Qt's '~QQuickTransformAnimatorJob::Helper()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickTransformAnimatorJob::Helper
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN26QQuickTransformAnimatorJob6HelperD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickTransformAnimatorJob::Helper, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    ref = Field()
    item = Field()
    node = Field()
    ox = Field()
    oy = Field()
    dx = Field()
    dy = Field()
    scale = Field()
    rotation = Field()
    wasSynced = Field()
    wasChanged = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ref.GET
    def _getRef(self) -> int:
      """
      Reads Qt's data member 'int QQuickTransformAnimatorJob::Helper::ref'.
      """
      #  reads the data member int QQuickTransformAnimatorJob::Helper::ref
      return self.uglySide.call(
          'ritual_get_26QQuickTransformAnimatorJob6Helper3ref',
      )

    @item.GET
    def _getItem(self) -> Optional[QQuickItem]:
      """
      Reads Qt's data member 'QQuickItem *
      QQuickTransformAnimatorJob::Helper::item'.
      """
      #  reads the data member QQuickItem *
      #      QQuickTransformAnimatorJob::Helper::item
      address = self.uglySide.call(
          'ritual_get_26QQuickTransformAnimatorJob6Helper4item',
      )
      from . import QQuickItem
      return QQuickItem._cuteAt(address)

    @node.GET
    def _getNode(self) -> Optional[QSGTransformNode]:
      """
      Reads Qt's data member 'QSGTransformNode *
      QQuickTransformAnimatorJob::Helper::node'.
      """
      #  reads the data member QSGTransformNode *
      #      QQuickTransformAnimatorJob::Helper::node
      address = self.uglySide.call(
          'ritual_get_26QQuickTransformAnimatorJob6Helper4node',
      )
      from . import QSGTransformNode
      return QSGTransformNode._cuteAt(address)

    @ox.GET
    def _getOx(self) -> float:
      """
      Reads Qt's data member 'float QQuickTransformAnimatorJob::Helper::ox'.
      """
      #  reads the data member float QQuickTransformAnimatorJob::Helper::ox
      return self.uglySide.call(
          'ritual_get_26QQuickTransformAnimatorJob6Helper2ox',
      )

    @oy.GET
    def _getOy(self) -> float:
      """
      Reads Qt's data member 'float QQuickTransformAnimatorJob::Helper::oy'.
      """
      #  reads the data member float QQuickTransformAnimatorJob::Helper::oy
      return self.uglySide.call(
          'ritual_get_26QQuickTransformAnimatorJob6Helper2oy',
      )

    @dx.GET
    def _getDx(self) -> float:
      """
      Reads Qt's data member 'float QQuickTransformAnimatorJob::Helper::dx'.
      """
      #  reads the data member float QQuickTransformAnimatorJob::Helper::dx
      return self.uglySide.call(
          'ritual_get_26QQuickTransformAnimatorJob6Helper2dx',
      )

    @dy.GET
    def _getDy(self) -> float:
      """
      Reads Qt's data member 'float QQuickTransformAnimatorJob::Helper::dy'.
      """
      #  reads the data member float QQuickTransformAnimatorJob::Helper::dy
      return self.uglySide.call(
          'ritual_get_26QQuickTransformAnimatorJob6Helper2dy',
      )

    @scale.GET
    def _getScale(self) -> float:
      """
      Reads Qt's data member 'float
      QQuickTransformAnimatorJob::Helper::scale'.
      """
      #  reads the data member float
      #      QQuickTransformAnimatorJob::Helper::scale
      return self.uglySide.call(
          'ritual_get_26QQuickTransformAnimatorJob6Helper5scale',
      )

    @rotation.GET
    def _getRotation(self) -> float:
      """
      Reads Qt's data member 'float
      QQuickTransformAnimatorJob::Helper::rotation'.
      """
      #  reads the data member float
      #      QQuickTransformAnimatorJob::Helper::rotation
      return self.uglySide.call(
          'ritual_get_26QQuickTransformAnimatorJob6Helper8rotation',
      )

    @wasSynced.GET
    def _getWasSynced(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickTransformAnimatorJob::Helper::wasSynced'.
      """
      #  reads the data member uint
      #      QQuickTransformAnimatorJob::Helper::wasSynced
      return self.uglySide.call(
          'ritual_get_26QQuickTransformAnimatorJob6Helper9wasSynced',
      )

    @wasChanged.GET
    def _getWasChanged(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickTransformAnimatorJob::Helper::wasChanged'.
      """
      #  reads the data member uint
      #      QQuickTransformAnimatorJob::Helper::wasChanged
      return self.uglySide.call(
          'ritual_get_26QQuickTransformAnimatorJob6Helper10wasChanged',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ref.SET
    def _setRef(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQuickTransformAnimatorJob::Helper::ref'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('ref', value, int)
      #  writes the data member int QQuickTransformAnimatorJob::Helper::ref
      self.uglySide.call(
          'ritual_set_26QQuickTransformAnimatorJob6Helper3ref', value,
      )

    @item.SET
    def _setItem(self, value: QQuickItem) -> None:
      """
      Writes Qt's data member 'QQuickItem *
      QQuickTransformAnimatorJob::Helper::item'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QQuickItem
      if not isinstance(value, (QQuickItem, NoneType)):
        raise TypeException('item', value, QQuickItem, NoneType)
      #  writes the data member QQuickItem *
      #      QQuickTransformAnimatorJob::Helper::item
      self.uglySide.call(
          'ritual_set_26QQuickTransformAnimatorJob6Helper4item',
          self._addressOf(value),
      )

    @node.SET
    def _setNode(self, value: QSGTransformNode) -> None:
      """
      Writes Qt's data member 'QSGTransformNode *
      QQuickTransformAnimatorJob::Helper::node'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QSGTransformNode
      if not isinstance(value, (QSGTransformNode, NoneType)):
        raise TypeException('node', value, QSGTransformNode, NoneType)
      #  writes the data member QSGTransformNode *
      #      QQuickTransformAnimatorJob::Helper::node
      self.uglySide.call(
          'ritual_set_26QQuickTransformAnimatorJob6Helper4node',
          self._addressOf(value, 'QSGTransformNode'),
      )

    @ox.SET
    def _setOx(self, value: float) -> None:
      """
      Writes Qt's data member 'float QQuickTransformAnimatorJob::Helper::ox'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('ox', value, int, float)
      #  writes the data member float QQuickTransformAnimatorJob::Helper::ox
      self.uglySide.call(
          'ritual_set_26QQuickTransformAnimatorJob6Helper2ox', value,
      )

    @oy.SET
    def _setOy(self, value: float) -> None:
      """
      Writes Qt's data member 'float QQuickTransformAnimatorJob::Helper::oy'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('oy', value, int, float)
      #  writes the data member float QQuickTransformAnimatorJob::Helper::oy
      self.uglySide.call(
          'ritual_set_26QQuickTransformAnimatorJob6Helper2oy', value,
      )

    @dx.SET
    def _setDx(self, value: float) -> None:
      """
      Writes Qt's data member 'float QQuickTransformAnimatorJob::Helper::dx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('dx', value, int, float)
      #  writes the data member float QQuickTransformAnimatorJob::Helper::dx
      self.uglySide.call(
          'ritual_set_26QQuickTransformAnimatorJob6Helper2dx', value,
      )

    @dy.SET
    def _setDy(self, value: float) -> None:
      """
      Writes Qt's data member 'float QQuickTransformAnimatorJob::Helper::dy'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('dy', value, int, float)
      #  writes the data member float QQuickTransformAnimatorJob::Helper::dy
      self.uglySide.call(
          'ritual_set_26QQuickTransformAnimatorJob6Helper2dy', value,
      )

    @scale.SET
    def _setScale(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuickTransformAnimatorJob::Helper::scale'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('scale', value, int, float)
      #  writes the data member float
      #      QQuickTransformAnimatorJob::Helper::scale
      self.uglySide.call(
          'ritual_set_26QQuickTransformAnimatorJob6Helper5scale', value,
      )

    @rotation.SET
    def _setRotation(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuickTransformAnimatorJob::Helper::rotation'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rotation', value, int, float)
      #  writes the data member float
      #      QQuickTransformAnimatorJob::Helper::rotation
      self.uglySide.call(
          'ritual_set_26QQuickTransformAnimatorJob6Helper8rotation', value,
      )

    @wasSynced.SET
    def _setWasSynced(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickTransformAnimatorJob::Helper::wasSynced'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('wasSynced', value, int)
      #  writes the data member uint
      #      QQuickTransformAnimatorJob::Helper::wasSynced
      self.uglySide.call(
          'ritual_set_26QQuickTransformAnimatorJob6Helper9wasSynced', value,
      )

    @wasChanged.SET
    def _setWasChanged(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickTransformAnimatorJob::Helper::wasChanged'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('wasChanged', value, int)
      #  writes the data member uint
      #      QQuickTransformAnimatorJob::Helper::wasChanged
      self.uglySide.call(
          'ritual_set_26QQuickTransformAnimatorJob6Helper10wasChanged',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Helper:
      """
      Gives a new QQuickTransformAnimatorJob::Helper made by Qt's copy
      constructor: a C++ QQuickTransformAnimatorJob::Helper of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickTransformAnimatorJob.Helper(self)

    def __deepcopy__(self, memo: dict) -> Helper:
      """As '__copy__': C++ copies a QQuickTransformAnimatorJob::Helper whole."""
      return QQuickTransformAnimatorJob.Helper(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTransformAnimatorJob::Helper::Helper()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktransformanimatorjob-helper.html#Helper
      """
      #  QQuickTransformAnimatorJob::Helper::Helper()
      self._noteCreation(
          QQuickTransformAnimatorJob.Helper, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN26QQuickTransformAnimatorJob6HelperC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickTransformAnimatorJob.Helper) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTransformAnimatorJob::Helper::Helper(const
      QQuickTransformAnimatorJob::Helper &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktransformanimatorjob-helper.html#Helper

      Parameters
      ----------

      other : QQuickTransformAnimatorJob.Helper
        Passed on as a value: Qt reads the C++
        QQuickTransformAnimatorJob::Helper, which stays Python's own.
      """
      #  QQuickTransformAnimatorJob::Helper::Helper(const
      #      QQuickTransformAnimatorJob::Helper &other)
      self._noteCreation(
          QQuickTransformAnimatorJob.Helper, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN26QQuickTransformAnimatorJob6HelperC1ERKS0_',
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

    def sync(self) -> None:
      """
      Calls Qt's 'void QQuickTransformAnimatorJob::Helper::sync()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktransformanimatorjob-helper.html#sync
      """
      #  void QQuickTransformAnimatorJob::Helper::sync()
      self.uglySide.call(
          'ritual_ZN26QQuickTransformAnimatorJob6Helper4syncEv',
      )

    def commit(self) -> None:
      """
      Calls Qt's 'void QQuickTransformAnimatorJob::Helper::commit()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktransformanimatorjob-helper.html#commit
      """
      #  void QQuickTransformAnimatorJob::Helper::commit()
      self.uglySide.call(
          'ritual_ZN26QQuickTransformAnimatorJob6Helper6commitEv',
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTransformAnimatorJob'

  #  A C++ QQuickTransformAnimatorJob Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTransformAnimatorJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTransformAnimatorJob, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_helper = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_helper.GET
  def _getM_helper(self) -> Optional[Helper]:
    """
    Reads Qt's data member 'QQuickTransformAnimatorJob::Helper *
    QQuickTransformAnimatorJob::m_helper'.
    """
    #  reads the data member Helper * QQuickTransformAnimatorJob::m_helper
    address = self.uglySide.call(
        'ritual_get_26QQuickTransformAnimatorJob8m_helper',
    )
    return QQuickTransformAnimatorJob.Helper._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_helper.SET
  def _setM_helper(self, value: Helper) -> None:
    """
    Writes Qt's data member 'QQuickTransformAnimatorJob::Helper *
    QQuickTransformAnimatorJob::m_helper'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickTransformAnimatorJob.Helper, NoneType)):
      raise TypeException(
          'm_helper', value, QQuickTransformAnimatorJob.Helper, NoneType)
    #  writes the data member Helper * QQuickTransformAnimatorJob::m_helper
    self.uglySide.call(
        'ritual_set_26QQuickTransformAnimatorJob8m_helper',
        self._addressOf(value),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setTarget(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickTransformAnimatorJob::setTarget(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransformanimatorjob.html#setTarget

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTransformAnimatorJob::setTarget(QQuickItem *item)
    ritual = 'ritual_ZN26QQuickTransformAnimatorJob9setTargetEP10QQuickItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickTransformAnimatorJob9setTargetEP10QQuickIte'
          'm')
    self.uglySide.call(ritual, self._addressOf(item))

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
    Qt's 'QQuickTransformAnimatorJob::QQuickTransformAnimatorJob()': leans on
    'QQuickTransformAnimatorJob::preSync()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTransformAnimatorJob.__init__' has no cute function yet. "
        "Qt's 'QQuickTransformAnimatorJob::QQuickTransformAnimatorJob()': "
        "leans on 'QQuickTransformAnimatorJob::preSync()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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

  def commit(self) -> None:
    """
    Calls Qt's 'void QQuickTransformAnimatorJob::commit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransformanimatorjob.html#commit
    """
    #  void QQuickTransformAnimatorJob::commit()
    ritual = 'ritual_ZN26QQuickTransformAnimatorJob6commitEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN26QQuickTransformAnimatorJob6commitEv'
    self.uglySide.call(ritual)

  def preSync(self) -> None:
    """
    Calls Qt's 'void QQuickTransformAnimatorJob::preSync()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransformanimatorjob.html#preSync
    """
    #  void QQuickTransformAnimatorJob::preSync()
    self.uglySide.call('ritual_ZN26QQuickTransformAnimatorJob7preSyncEv')

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QQuickTransformAnimatorJob::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransformanimatorjob.html#invalidate
    """
    #  void QQuickTransformAnimatorJob::invalidate()
    ritual = 'ritual_ZN26QQuickTransformAnimatorJob10invalidateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN26QQuickTransformAnimatorJob10invalidateEv'
    self.uglySide.call(ritual)
