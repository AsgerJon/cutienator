"""
QQuick3DPropertyChangedTracker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dshaderutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DPropertyChangedTracker to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaProperty
  from ..QtQuick3DUtils import QSSGBaseTypeProperty
  from . import QQuick3DObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaProperty = WAIT['QMetaProperty']
  QQuick3DObject = WAIT['QQuick3DObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DPropertyChangedTracker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DPropertyChangedTracker: a plain Python object
  standing in front of one C++ QQuick3DPropertyChangedTracker.

  What exists
  -----------

  Every function of Qt's QQuick3DPropertyChangedTracker that has a ritual and
  that Python can call so far, 4 names in all: 'extractProperties',
  'addPropertyWatcher', 'markTrackedPropertyDirty',
  'createOrUpdateTrackedProperty'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QQuick3DPropertyChangedTracker that Python can read are attributes, 4
  in all: 'm_owner', 'm_superClassName', 'm_propertyList', 'm_extracted'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DPropertyChangedTracker::~QQuick3DPropertyChangedTracker()':
    the destructor: Python never removes a C++
    QQuick3DPropertyChangedTracker.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QQuick3DPropertyChangedTracker is created at the first use, not
    by 'QQuick3DPropertyChangedTracker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DPropertyChangedTracker.
  - Each name of Qt's QQuick3DPropertyChangedTracker that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuick3DPropertyChangedTracker, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class DirtyPropertyHint(CuteNum, scoped=True):
    """
    The enum 'QQuick3DPropertyChangedTracker::DirtyPropertyHint' of Qt, with
    the 2 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    Value = Kee[int](0)
    Reference = Kee[int](1)

  #  The classes Qt writes inside QQuick3DPropertyChangedTracker, each a
  #  class in here as in C++.

  class Tracked(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DPropertyChangedTracker::Tracked: a plain
    Python object standing in front of one C++
    QQuick3DPropertyChangedTracker::Tracked.

    C++ hands a QQuick3DPropertyChangedTracker::Tracked around as a copy, so
    every C++ QQuick3DPropertyChangedTracker::Tracked behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuick3DPropertyChangedTracker::Tracked yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DPropertyChangedTracker::Tracked that Python can read are
    attributes, 3 in all: 'watcher', 'object', 'pid'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DPropertyChangedTracker::Tracked::~Tracked()': the
      destructor: Python removes its C++
      QQuick3DPropertyChangedTracker::Tracked by it, and has no other use for
      it.
    - Qt's 'writes the data member QPointer<QQuick3DObject>
      QQuick3DPropertyChangedTracker::Tracked::object': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QQuick3DPropertyChangedTracker::Tracked is created at the first
      use, not by 'QQuick3DPropertyChangedTracker::Tracked(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DPropertyChangedTracker::Tracked back gives
      a copy the ritual made for Python, in a new cute
      QQuick3DPropertyChangedTracker::Tracked.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DPropertyChangedTracker::Tracked'

    #  Qt's '~QQuick3DPropertyChangedTracker::Tracked()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuick3DPropertyChangedTracker::Tracked behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QQuick3DPropertyChangedTracker7TrackedD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DPropertyChangedTracker::Tracked, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    watcher = Field()
    object = Field()
    pid = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @watcher.GET
    def _getWatcher(self) -> Optional[QQuick3DPropertyWatcher]:
      """
      Reads Qt's data member 'QQuick3DPropertyWatcher *
      QQuick3DPropertyChangedTracker::Tracked::watcher'.
      """
      #  reads the data member QQuick3DPropertyWatcher *
      #      QQuick3DPropertyChangedTracker::Tracked::watcher
      address = self.uglySide.call(
          'ritual_get_30QQuick3DPropertyChangedTracker7Tracked7watcher',
      )
      from . import QQuick3DPropertyWatcher
      return QQuick3DPropertyWatcher._cuteAt(address)

    @object.GET
    def _getObject(self) -> Optional[QQuick3DObject]:
      """
      Reads Qt's data member 'QPointer<QQuick3DObject>
      QQuick3DPropertyChangedTracker::Tracked::object'.
      """
      #  reads the data member QPointer<QQuick3DObject>
      #      QQuick3DPropertyChangedTracker::Tracked::object
      address = self.uglySide.call(
          'ritual_get_30QQuick3DPropertyChangedTracker7Tracked6object',
      )
      from . import QQuick3DObject
      return QQuick3DObject._cuteAt(address)

    @pid.GET
    def _getPid(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DPropertyChangedTracker::Tracked::pid'.
      """
      #  reads the data member int
      #      QQuick3DPropertyChangedTracker::Tracked::pid
      return self.uglySide.call(
          'ritual_get_30QQuick3DPropertyChangedTracker7Tracked3pid',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @watcher.SET
    def _setWatcher(self, value: QQuick3DPropertyWatcher) -> None:
      """
      Writes Qt's data member 'QQuick3DPropertyWatcher *
      QQuick3DPropertyChangedTracker::Tracked::watcher'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QQuick3DPropertyWatcher
      if not isinstance(value, (QQuick3DPropertyWatcher, NoneType)):
        raise TypeException(
            'watcher', value, QQuick3DPropertyWatcher, NoneType)
      #  writes the data member QQuick3DPropertyWatcher *
      #      QQuick3DPropertyChangedTracker::Tracked::watcher
      self.uglySide.call(
          'ritual_set_30QQuick3DPropertyChangedTracker7Tracked7watcher',
          self._addressOf(value),
      )

    @pid.SET
    def _setPid(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DPropertyChangedTracker::Tracked::pid'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pid', value, int)
      #  writes the data member int
      #      QQuick3DPropertyChangedTracker::Tracked::pid
      self.uglySide.call(
          'ritual_set_30QQuick3DPropertyChangedTracker7Tracked3pid', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Tracked:
      """
      Gives a new QQuick3DPropertyChangedTracker::Tracked made by Qt's copy
      constructor: a C++ QQuick3DPropertyChangedTracker::Tracked of its own,
      which Python owns, holding what this one holds.
      """
      return QQuick3DPropertyChangedTracker.Tracked(self)

    def __deepcopy__(self, memo: dict) -> Tracked:
      """As '__copy__': C++ copies a QQuick3DPropertyChangedTracker::Tracked whole."""
      return QQuick3DPropertyChangedTracker.Tracked(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DPropertyChangedTracker::Tracked::Tracked()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dpropertychangedtracker-tracked.html
      """
      #  QQuick3DPropertyChangedTracker::Tracked::Tracked()
      self._noteCreation(
          QQuick3DPropertyChangedTracker.Tracked, lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN30QQuick3DPropertyChangedTracker7TrackedC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuick3DPropertyChangedTracker.Tracked,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DPropertyChangedTracker::Tracked::Tracked(const
      QQuick3DPropertyChangedTracker::Tracked &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dpropertychangedtracker-tracked.html

      Parameters
      ----------

      other : QQuick3DPropertyChangedTracker.Tracked
        Passed on as a value: Qt reads the C++
        QQuick3DPropertyChangedTracker::Tracked, which stays Python's own.
      """
      #  QQuick3DPropertyChangedTracker::Tracked::Tracked(const
      #      QQuick3DPropertyChangedTracker::Tracked &other)
      self._noteCreation(
          QQuick3DPropertyChangedTracker.Tracked, lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN30QQuick3DPropertyChangedTracker7TrackedC1ERKS0_',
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
  __qt_class__ = 'QQuick3DPropertyChangedTracker'

  #  A C++ QQuick3DPropertyChangedTracker Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DPropertyChangedTracker'

  #  The functions Qt calls itself that QQuick3DPropertyChangedTracker is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'markTrackedPropertyDirty': (
          ('_ZN30QQuick3DPropertyChangedTracker24markTrackedPropertyDirtyE1'
           '3QMetaPropertyNS_17DirtyPropertyHintE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QMetaProperty'),
               ('int', 'enum',
                'QtQuick3D:QQuick3DPropertyChangedTracker.DirtyPropertyHint'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DPropertyChangedTracker, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_owner = Field()
  m_superClassName = Field()
  m_propertyList = Field()
  m_extracted = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_owner.GET
  def _getM_owner(self) -> Optional[QQuick3DObject]:
    """
    Reads Qt's data member 'QQuick3DObject *
    QQuick3DPropertyChangedTracker::m_owner'.
    """
    #  reads the data member QQuick3DObject *
    #      QQuick3DPropertyChangedTracker::m_owner
    address = self._callAs(
        'QQuick3DPropertyChangedTracker',
        'ritual_get_30QQuick3DPropertyChangedTracker7m_owner',
    )
    from . import QQuick3DObject
    return QQuick3DObject._cuteAt(address)

  @m_superClassName.GET
  def _getM_superClassName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQuick3DPropertyChangedTracker::m_superClassName'.
    """
    #  reads the data member const char *
    #      QQuick3DPropertyChangedTracker::m_superClassName
    chars = self._callAs(
        'QQuick3DPropertyChangedTracker',
        'ritual_get_30QQuick3DPropertyChangedTracker16m_superClassName',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @m_propertyList.GET
  def _getM_propertyList(self) -> QList[QSSGBaseTypeProperty]:
    """
    Reads Qt's data member
    'QList<QQuick3DPropertyChangedTracker::UniformProperty>
    QQuick3DPropertyChangedTracker::m_propertyList' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DPropertyChangedTracker. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<UniformProperty>
    #      QQuick3DPropertyChangedTracker::m_propertyList
    address = self._callAs(
        'QQuick3DPropertyChangedTracker',
        'ritual_get_30QQuick3DPropertyChangedTracker14m_propertyList',
    )
    from ..QtQuick3DUtils import QSSGBaseTypeProperty
    return QList[QSSGBaseTypeProperty]._cuteInside(address, self)

  @m_extracted.GET
  def _getM_extracted(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DPropertyChangedTracker::m_extracted'.
    """
    #  reads the data member bool QQuick3DPropertyChangedTracker::m_extracted
    return self._callAs(
        'QQuick3DPropertyChangedTracker',
        'ritual_get_30QQuick3DPropertyChangedTracker11m_extracted',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_owner.SET
  def _setM_owner(self, value: QQuick3DObject) -> None:
    """
    Writes Qt's data member 'QQuick3DObject *
    QQuick3DPropertyChangedTracker::m_owner'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DObject
    if not isinstance(value, (QQuick3DObject, NoneType)):
      raise TypeException('m_owner', value, QQuick3DObject, NoneType)
    #  writes the data member QQuick3DObject *
    #      QQuick3DPropertyChangedTracker::m_owner
    self._callAs(
        'QQuick3DPropertyChangedTracker',
        'ritual_set_30QQuick3DPropertyChangedTracker7m_owner',
        self._addressOf(value),
    )

  @m_superClassName.SET
  def _setM_superClassName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQuick3DPropertyChangedTracker::m_superClassName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_superClassName', value, str)
    #  writes the data member const char *
    #      QQuick3DPropertyChangedTracker::m_superClassName
    self._callAs(
        'QQuick3DPropertyChangedTracker',
        'ritual_set_30QQuick3DPropertyChangedTracker16m_superClassName',
        self._bytesOf(value),
    )

  @m_propertyList.SET
  def _setM_propertyList(self, value: QList[QSSGBaseTypeProperty]) -> None:
    """
    Writes Qt's data member
    'QList<QQuick3DPropertyChangedTracker::UniformProperty>
    QQuick3DPropertyChangedTracker::m_propertyList'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGBaseTypeProperty
    if isinstance(value, (list, tuple)):
      value = QList[QSSGBaseTypeProperty](value)
    if not isinstance(value, QList[QSSGBaseTypeProperty]):
      raise TypeException(
          'm_propertyList', value, QList[QSSGBaseTypeProperty])
    #  writes the data member QList<UniformProperty>
    #      QQuick3DPropertyChangedTracker::m_propertyList
    self._callAs(
        'QQuick3DPropertyChangedTracker',
        'ritual_set_30QQuick3DPropertyChangedTracker14m_propertyList',
        self._valueOf(value),
    )

  @m_extracted.SET
  def _setM_extracted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DPropertyChangedTracker::m_extracted'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_extracted', value, bool)
    #  writes the data member bool
    #      QQuick3DPropertyChangedTracker::m_extracted
    self._callAs(
        'QQuick3DPropertyChangedTracker',
        'ritual_set_30QQuick3DPropertyChangedTracker11m_extracted',
        value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQuick3DPropertyChangedTracker::QQuick3DPropertyChangedTracker': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QQuick3DPropertyChangedTracker.__init__' has no cute function "
        "yet. Qt's "
        "'QQuick3DPropertyChangedTracker::QQuick3DPropertyChangedTracker': "
        "a template: a pattern and no single function.")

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

  def extractProperties(self) -> QList[QSSGBaseTypeProperty]:
    """
    Calls Qt's 'QList<UniformProperty>
    QQuick3DPropertyChangedTracker::extractProperties()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpropertychangedtracker.html

    Returns
    -------

    QList[QSSGBaseTypeProperty]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<UniformProperty>
    #      QQuick3DPropertyChangedTracker::extractProperties()
    address = self._callAs(
        'QQuick3DPropertyChangedTracker',
        'ritual_ZN30QQuick3DPropertyChangedTracker17extractPropertiesEv',
    )
    from ..QtQuick3DUtils import QSSGBaseTypeProperty
    return QList[QSSGBaseTypeProperty]._cuteOwning(address)

  @overload(QMetaProperty, DirtyPropertyHint)
  @overload(QMetaProperty, DirtyPropertyHint, QQuick3DObject)
  @overload(QMetaProperty, DirtyPropertyHint, NoneType)
  def addPropertyWatcher(
      self,
      property: QMetaProperty,
      hint: DirtyPropertyHint,
      object: Optional[QQuick3DObject] = None,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DPropertyChangedTracker::addPropertyWatcher(QMetaProperty
    property, DirtyPropertyHint hint, QQuick3DObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpropertychangedtracker.html

    Parameters
    ----------

    property : QMetaProperty
      Passed on as a value: Qt reads the C++ QMetaProperty, which stays
      Python's own.

    hint : DirtyPropertyHint
      Passed on as its number.

    object : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QQuick3DPropertyChangedTracker::addPropertyWatcher(QMetaProperty
    #      property, DirtyPropertyHint hint, QQuick3DObject *object)
    self._callAs(
        'QQuick3DPropertyChangedTracker',
        'ritual_ZN30QQuick3DPropertyChangedTracker18addPropertyWatcherE13QM'
        'etaPropertyNS_17DirtyPropertyHintEP14QQuick3DObject',
        self._valueOf(property), hint.value, self._addressOf(object),
    )

  @overload(QMetaProperty, DirtyPropertyHint)
  @abstract
  def markTrackedPropertyDirty(
      self,
      property: QMetaProperty,
      hint: DirtyPropertyHint,
  ) -> None:
    """
    Qt's 'void
    QQuick3DPropertyChangedTracker::markTrackedPropertyDirty(QMetaProperty
    property, DirtyPropertyHint hint)', an abstract method: a class built on
    QQuick3DPropertyChangedTracker writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpropertychangedtracker.html

    Parameters
    ----------

    property : QMetaProperty
      Passed on as a value: Qt reads the C++ QMetaProperty, which stays
      Python's own.

    hint : DirtyPropertyHint
      Passed on as its number.
    """

  @overload(QMetaProperty, bool)
  def createOrUpdateTrackedProperty(
      self,
      property: QMetaProperty,
      addWatchers: bool,
  ) -> Optional[QSSGBaseTypeProperty]:
    """
    Calls Qt's 'std::optional<UniformProperty>
    QQuick3DPropertyChangedTracker::createOrUpdateTrackedProperty(const
    QMetaProperty property, bool addWatchers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpropertychangedtracker.html

    Parameters
    ----------

    property : QMetaProperty
      Passed on as a value: Qt reads the C++ QMetaProperty, which stays
      Python's own.

    addWatchers : bool
      Passed on as it is.

    Returns
    -------

    Optional[QSSGBaseTypeProperty]
      A new cute QSSGBaseTypeProperty around the copy Qt gave back. Python
      owns it. None where Qt gave back none.
    """
    #  std::optional<UniformProperty>
    #      QQuick3DPropertyChangedTracker::createOrUpdateTrackedProperty(
    #      const QMetaProperty property, bool addWatchers)
    address = self._callAs(
        'QQuick3DPropertyChangedTracker',
        'ritual_ZN30QQuick3DPropertyChangedTracker29createOrUpdateTrackedPr'
        'opertyE13QMetaPropertyb',
        self._valueOf(property), addWatchers,
    )
    if address is None:
      return None
    from ..QtQuick3DUtils import QSSGBaseTypeProperty
    return QSSGBaseTypeProperty._cuteOwning(address)
