"""
QSSGRenderableNodeEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderableNodeEntry to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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

  from . import QSSGRenderNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderNode = WAIT['QSSGRenderNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderableNodeEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderableNodeEntry: a plain Python object
  standing in front of one C++ QSSGRenderableNodeEntry.

  C++ hands a QSSGRenderableNodeEntry around as a copy, so every C++
  QSSGRenderableNodeEntry behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGRenderableNodeEntry that has a ritual and that
  Python can call so far, 1 name in all: 'isNull'. It can be made from
  Python, in 4 ways; see '__init__'. The data members of Qt's
  QSSGRenderableNodeEntry that Python can read are attributes, 2 in all:
  'node', 'overridden'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderableNodeEntry::~QSSGRenderableNodeEntry()': the
    destructor: Python removes its C++ QSSGRenderableNodeEntry by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QSSGRenderableNodeEntry is created at the first use, not by
    'QSSGRenderableNodeEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderableNodeEntry back gives a copy the ritual
    made for Python, in a new cute QSSGRenderableNodeEntry.
  """

  #  The enums Qt writes inside QSSGRenderableNodeEntry, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Overridden(CuteNum):
    """
    The enum 'QSSGRenderableNodeEntry::Overridden' of Qt, with the 5 names Qt
    gives in it.
    """

    Original = Kee[int](0)
    Disabled = Kee[int](1)
    GlobalTransform = Kee[int](2)
    Materials = Kee[int](4)
    GlobalOpacity = Kee[int](8)

  #  The classes Qt writes inside QSSGRenderableNodeEntry, each a class in
  #  here as in C++.

  class ExtensionOverrides(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderableNodeEntry::ExtensionOverrides: a
    plain Python object standing in front of one C++
    QSSGRenderableNodeEntry::ExtensionOverrides.

    C++ hands a QSSGRenderableNodeEntry::ExtensionOverrides around as a copy,
    so every C++ QSSGRenderableNodeEntry::ExtensionOverrides behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRenderableNodeEntry::ExtensionOverrides yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QSSGRenderableNodeEntry::ExtensionOverrides that Python can read are
    attributes, 3 in all: 'globalTransform', 'materials', 'globalOpacity';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSSGRenderableNodeEntry::ExtensionOverrides::~ExtensionOverrides()':
      the destructor: Python removes its C++
      QSSGRenderableNodeEntry::ExtensionOverrides by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGRenderableNodeEntry::ExtensionOverrides is created at the
      first use, not by 'QSSGRenderableNodeEntry::ExtensionOverrides(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderableNodeEntry::ExtensionOverrides back
      gives a copy the ritual made for Python, in a new cute
      QSSGRenderableNodeEntry::ExtensionOverrides.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderableNodeEntry::ExtensionOverrides'

    #  Qt's '~QSSGRenderableNodeEntry::ExtensionOverrides()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGRenderableNodeEntry::ExtensionOverrides behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QSSGRenderableNodeEntry18ExtensionOverridesD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderableNodeEntry::ExtensionOverrides,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    globalTransform = Field()
    materials = Field()
    globalOpacity = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @globalTransform.GET
    def _getGlobalTransform(self) -> QMatrix4x4:
      """
      Reads Qt's data member 'QMatrix4x4
      QSSGRenderableNodeEntry::ExtensionOverrides::globalTransform' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QSSGRenderableNodeEntry::ExtensionOverrides. It keeps
      this object alive while it is held.
      """
      #  reads the data member QMatrix4x4
      #      QSSGRenderableNodeEntry::ExtensionOverrides::globalTransform
      address = self.uglySide.call(
          'ritual_get_23QSSGRenderableNodeEntry18ExtensionOverrides15global'
          'Transform',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteInside(address, self)

    @materials.GET
    def _getMaterials(self) -> QList[QSSGRenderGraphObject]:
      """
      Reads Qt's data member 'QVector<QSSGRenderGraphObject *>
      QSSGRenderableNodeEntry::ExtensionOverrides::materials' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QSSGRenderableNodeEntry::ExtensionOverrides. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector<QSSGRenderGraphObject *>
      #      QSSGRenderableNodeEntry::ExtensionOverrides::materials
      address = self.uglySide.call(
          'ritual_get_23QSSGRenderableNodeEntry18ExtensionOverrides9materia'
          'ls',
      )
      from . import QSSGRenderGraphObject
      return QList[QSSGRenderGraphObject]._cuteInside(address, self)

    @globalOpacity.GET
    def _getGlobalOpacity(self) -> float:
      """
      Reads Qt's data member 'float
      QSSGRenderableNodeEntry::ExtensionOverrides::globalOpacity'.
      """
      #  reads the data member float
      #      QSSGRenderableNodeEntry::ExtensionOverrides::globalOpacity
      return self.uglySide.call(
          'ritual_get_23QSSGRenderableNodeEntry18ExtensionOverrides13global'
          'Opacity',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @globalTransform.SET
    def _setGlobalTransform(self, value: QMatrix4x4) -> None:
      """
      Writes Qt's data member 'QMatrix4x4
      QSSGRenderableNodeEntry::ExtensionOverrides::globalTransform'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QMatrix4x4
      if not isinstance(value, QMatrix4x4):
        raise TypeException('globalTransform', value, QMatrix4x4)
      #  writes the data member QMatrix4x4
      #      QSSGRenderableNodeEntry::ExtensionOverrides::globalTransform
      self.uglySide.call(
          'ritual_set_23QSSGRenderableNodeEntry18ExtensionOverrides15global'
          'Transform',
          self._valueOf(value),
      )

    @materials.SET
    def _setMaterials(self, value: QList[QSSGRenderGraphObject]) -> None:
      """
      Writes Qt's data member 'QVector<QSSGRenderGraphObject *>
      QSSGRenderableNodeEntry::ExtensionOverrides::materials'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QSSGRenderGraphObject
      if isinstance(value, (list, tuple)):
        value = QList[QSSGRenderGraphObject](value)
      if not isinstance(value, QList[QSSGRenderGraphObject]):
        raise TypeException('materials', value, QList[QSSGRenderGraphObject])
      #  writes the data member QVector<QSSGRenderGraphObject *>
      #      QSSGRenderableNodeEntry::ExtensionOverrides::materials
      self.uglySide.call(
          'ritual_set_23QSSGRenderableNodeEntry18ExtensionOverrides9materia'
          'ls',
          self._valueOf(value),
      )

    @globalOpacity.SET
    def _setGlobalOpacity(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSSGRenderableNodeEntry::ExtensionOverrides::globalOpacity'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('globalOpacity', value, int, float)
      #  writes the data member float
      #      QSSGRenderableNodeEntry::ExtensionOverrides::globalOpacity
      self.uglySide.call(
          'ritual_set_23QSSGRenderableNodeEntry18ExtensionOverrides13global'
          'Opacity',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExtensionOverrides:
      """
      Gives a new QSSGRenderableNodeEntry::ExtensionOverrides made by Qt's
      copy constructor: a C++ QSSGRenderableNodeEntry::ExtensionOverrides of
      its own, which Python owns, holding what this one holds.
      """
      return QSSGRenderableNodeEntry.ExtensionOverrides(self)

    def __deepcopy__(self, memo: dict) -> ExtensionOverrides:
      """As '__copy__': C++ copies a QSSGRenderableNodeEntry::ExtensionOverrides whole."""
      return QSSGRenderableNodeEntry.ExtensionOverrides(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderableNodeEntry::ExtensionOverrides::ExtensionOverrides()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderablenodeentry-extensionoverrides.html
      """
      #  QSSGRenderableNodeEntry::ExtensionOverrides::ExtensionOverrides()
      self._noteCreation(
          QSSGRenderableNodeEntry.ExtensionOverrides,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN23QSSGRenderableNodeEntry18ExtensionOverridesC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGRenderableNodeEntry.ExtensionOverrides,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderableNodeEntry::ExtensionOverrides::ExtensionOverrides(const
      QSSGRenderableNodeEntry::ExtensionOverrides &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderablenodeentry-extensionoverrides.html

      Parameters
      ----------

      other : QSSGRenderableNodeEntry.ExtensionOverrides
        Passed on as a value: Qt reads the C++
        QSSGRenderableNodeEntry::ExtensionOverrides, which stays Python's
        own.
      """
      #  QSSGRenderableNodeEntry::ExtensionOverrides::ExtensionOverrides(
      #      const QSSGRenderableNodeEntry::ExtensionOverrides &other)
      self._noteCreation(
          QSSGRenderableNodeEntry.ExtensionOverrides,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN23QSSGRenderableNodeEntry18ExtensionOverridesC1ERKS'
              '0_',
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
  __qt_class__ = 'QSSGRenderableNodeEntry'

  #  What C++ makes a QSSGRenderableNodeEntry of, unasked, where a
  #  QSSGRenderableNodeEntry is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QSSGRenderableNodeEntry is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSSGRenderNode',)

  #  Qt's '~QSSGRenderableNodeEntry()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRenderableNodeEntry behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QSSGRenderableNodeEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderableNodeEntry, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  node = Field()
  overridden = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @node.GET
  def _getNode(self) -> Optional[QSSGRenderNode]:
    """
    Reads Qt's data member 'QSSGRenderNode * QSSGRenderableNodeEntry::node'.
    """
    #  reads the data member QSSGRenderNode * QSSGRenderableNodeEntry::node
    address = self.uglySide.call('ritual_get_23QSSGRenderableNodeEntry4node')
    from . import QSSGRenderNode
    return QSSGRenderNode._cuteAt(address)

  @overridden.GET
  def _getOverridden(self) -> int:
    """
    Reads Qt's data member 'quint16 QSSGRenderableNodeEntry::overridden'.
    """
    #  reads the data member quint16 QSSGRenderableNodeEntry::overridden
    return self.uglySide.call(
        'ritual_get_23QSSGRenderableNodeEntry10overridden',
    )

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QSSGRenderableNodeEntry::isNull() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderablenodeentry.html#isNull
    """
    #  bool QSSGRenderableNodeEntry::isNull() const
    return self.uglySide.call('ritual_ZNK23QSSGRenderableNodeEntry6isNullEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @node.SET
  def _setNode(self, value: QSSGRenderNode) -> None:
    """
    Writes Qt's data member 'QSSGRenderNode * QSSGRenderableNodeEntry::node'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderNode
    if not isinstance(value, (QSSGRenderNode, NoneType)):
      raise TypeException('node', value, QSSGRenderNode, NoneType)
    #  writes the data member QSSGRenderNode * QSSGRenderableNodeEntry::node
    self.uglySide.call(
        'ritual_set_23QSSGRenderableNodeEntry4node', self._addressOf(value),
    )

  @overridden.SET
  def _setOverridden(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QSSGRenderableNodeEntry::overridden'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('overridden', value, int)
    #  writes the data member quint16 QSSGRenderableNodeEntry::overridden
    self.uglySide.call(
        'ritual_set_23QSSGRenderableNodeEntry10overridden', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderableNodeEntry:
    """
    Gives a new QSSGRenderableNodeEntry made by Qt's copy constructor: a C++
    QSSGRenderableNodeEntry of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGRenderableNodeEntry(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderableNodeEntry:
    """As '__copy__': C++ copies a QSSGRenderableNodeEntry whole."""
    return QSSGRenderableNodeEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderableNodeEntry::QSSGRenderableNodeEntry()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderablenodeentry.html
    """
    #  QSSGRenderableNodeEntry::QSSGRenderableNodeEntry()
    self._noteCreation(QSSGRenderableNodeEntry, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN23QSSGRenderableNodeEntryC1Ev',
    ))

  @overload(QSSGRenderNode)
  def __init__(self, inNode: QSSGRenderNode) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderableNodeEntry::QSSGRenderableNodeEntry(QSSGRenderNode
    &inNode)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderablenodeentry.html

    Parameters
    ----------

    inNode : QSSGRenderNode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSSGRenderableNodeEntry::QSSGRenderableNodeEntry(QSSGRenderNode
    #      &inNode)
    self._noteCreation(QSSGRenderableNodeEntry, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN23QSSGRenderableNodeEntryC1ER14QSSGRenderNode',
        self._addressOf(inNode),
    ))

  @overload(NoneType)
  def __init__(self, inNode: Optional[QSSGRenderNode]) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderableNodeEntry::QSSGRenderableNodeEntry(QSSGRenderNode
    *inNode)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderablenodeentry.html

    Parameters
    ----------

    inNode : Optional[QSSGRenderNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSSGRenderableNodeEntry::QSSGRenderableNodeEntry(QSSGRenderNode
    #      *inNode)
    self._noteCreation(QSSGRenderableNodeEntry, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN23QSSGRenderableNodeEntryC1EP14QSSGRenderNode',
        self._addressOf(inNode),
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRenderableNodeEntry) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderableNodeEntry::QSSGRenderableNodeEntry(const
    QSSGRenderableNodeEntry &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderablenodeentry.html

    Parameters
    ----------

    other : QSSGRenderableNodeEntry
      Passed on as a value: Qt reads the C++ QSSGRenderableNodeEntry, which
      stays Python's own.
    """
    #  QSSGRenderableNodeEntry::QSSGRenderableNodeEntry(const
    #      QSSGRenderableNodeEntry &other)
    self._noteCreation(QSSGRenderableNodeEntry, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN23QSSGRenderableNodeEntryC1ERKS_',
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
