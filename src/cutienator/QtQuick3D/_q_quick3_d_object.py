"""
QQuick3DObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/qquick3dobject.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', the class docstring, written by hand on 2026-12-12, '__init__',
#  written by hand on 2026-12-19, and 'updateSpatialNode',
#  '_handSpatialNode', '_ownSpatialNode' and '_createUglySide', written by
#  hand on 2026-12-22, and 'ItemChangeData', 'itemChange', '_handItemChange',
#  '__change_members__', '__spatial_signal__', '__virtual_turns__', written
#  by hand on 2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, CuteUnion, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from ..QtQml import QQmlParserStatus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
else:
  #  The cute class this file names and is not built on. It is brought in by
  #  the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DObject(QObject, QQmlParserStatus):
  """
  The cute side of Qt's QQuick3DObject: a plain Python object standing in
  front of one C++ QQuick3DObject.

  It is built on the cute 'QObject', as Qt's QQuick3DObject is built on Qt's
  QObject, and has everything that class has. It is built on the cute
  'QQmlParserStatus' as well, as Qt's QQuick3DObject is built on Qt's
  QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DObject that has a ritual and that Python can
  call so far, 17 names in all: 'metaObject', 'tr', 'state', 'setState',
  'childItems', 'parentItem', 'update', 'setParentItem', 'parentChanged',
  'childrenChanged', 'stateChanged', 'markAllDirty', 'itemChange',
  'classBegin', 'componentComplete', 'isComponentComplete', 'preSync'. It can
  be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DObject::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQuick3DObject::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DObject::~QQuick3DObject()': the destructor: Python never
    removes a C++ QQuick3DObject.

  Written by hand on 2026-12-22, beside those: 'updateSpatialNode', which Qt
  calls for what it draws for the object, and which takes and gives a
  QSSGRenderGraphObject, an eldritch class.

  What has no ritual
  ------------------

  9 of the 30 functions Qt declares: 7 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQuick3DObject is created by 'QQuick3DObject(...)' at once.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DObject.
  - Qt tells when it has removed the C++ QQuick3DObject. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - A class of a program writes 'updateSpatialNode' to say what Qt draws for
    an object: one built on QQuick3DRenderExtension gives a
    QSSGRenderExtension of the program, any other what Qt's own gave, or
    None. Anything else is refused, as Qt goes by the class of the object
    when it reads what is in it. For a class built on QQuick3DObject itself
    Qt's own gives None: nothing is drawn for it.
  """

  #  The enums Qt writes inside QQuick3DObject, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ItemChange(CuteNum):
    """
    The enum 'QQuick3DObject::ItemChange' of Qt, with the 11 names Qt gives
    in it.
    """

    ItemChildAddedChange = Kee[int](0)
    ItemChildRemovedChange = Kee[int](1)
    ItemSceneChange = Kee[int](2)
    ItemVisibleHasChanged = Kee[int](3)
    ItemParentHasChanged = Kee[int](4)
    ItemOpacityHasChanged = Kee[int](5)
    ItemActiveFocusHasChanged = Kee[int](6)
    ItemRotationHasChanged = Kee[int](7)
    ItemAntialiasingHasChanged = Kee[int](8)
    ItemDevicePixelRatioHasChanged = Kee[int](9)
    ItemEnabledHasChanged = Kee[int](10)

  #  The classes Qt writes inside QQuick3DObject, each a class in here as in
  #  C++.

  class ItemChangeData(CuteUnion, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DObject::ItemChangeData: a plain Python
    object standing in front of one C++ QQuick3DObject::ItemChangeData.

    C++ hands a QQuick3DObject::ItemChangeData around as a copy, so every C++
    QQuick3DObject::ItemChangeData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuick3DObject::ItemChangeData yet. It can be made
    from Python, in 4 ways; see '__init__'. The data members of Qt's
    QQuick3DObject::ItemChangeData that Python can read are attributes, 3 in
    all: 'item', 'realValue', 'boolValue'; see the section 'NAMESPACE'. C++
    keeps them in one place, so it holds one of them, the one written last,
    and reading another one raises ValueError; see 'CuteUnion'. For
    'ItemSceneChange' Qt writes a further one, 'sceneManager', whose class it
    keeps to itself: none of the three can be read then.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DObject::ItemChangeData::~ItemChangeData()': the
      destructor: Python removes its C++ QQuick3DObject::ItemChangeData by
      it, and has no other use for it.

    What has no ritual
    ------------------

    1 of the 6 functions Qt declares: 1 not a gap.

    What to expect
    --------------

    - The C++ QQuick3DObject::ItemChangeData is created by
      'QQuick3DObject::ItemChangeData(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DObject::ItemChangeData back gives a copy
      the ritual made for Python, in a new cute
      QQuick3DObject::ItemChangeData.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QQuick3DObject = WAIT['QQuick3DObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DObject::ItemChangeData'

    #  What C++ makes a QQuick3DObject::ItemChangeData of, unasked, where a
    #  QQuick3DObject::ItemChangeData is taken: the one argument of each
    #  constructor Qt does not declare 'explicit'. A call given one of these
    #  where a QQuick3DObject::ItemChangeData is taken makes one of it; see
    #  'CuteSpace'.
    __implicit_from__ = ('QQuick3DObject', 'float', 'bool',)

    #  Qt's '~QQuick3DObject::ItemChangeData()'. Naming it makes this a value
    #  class: Python owns every C++ QQuick3DObject::ItemChangeData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QQuick3DObject14ItemChangeDataD1Ev'

    #  Fallback Variables

    #  Private Variables
    #  The members that hold the address of an object; see 'CuteUnion'.
    __object_members__ = ('item',)

    #  Public Variables
    #  The data members of Qt's QQuick3DObject::ItemChangeData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    item = Field()
    realValue = Field()
    boolValue = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.GET
    def _getItem(self) -> Optional[QQuick3DObject]:
      """
      Reads Qt's data member 'QQuick3DObject *
      QQuick3DObject::ItemChangeData::item'.
      """
      #  reads the data member QQuick3DObject *
      #      QQuick3DObject::ItemChangeData::item
      address = self.uglySide.call(
          'ritual_get_14QQuick3DObject14ItemChangeData4item',
      )
      return self._objectIn('item', QQuick3DObject, address)

    @realValue.GET
    def _getRealValue(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuick3DObject::ItemChangeData::realValue'.
      """
      #  reads the data member qreal
      #      QQuick3DObject::ItemChangeData::realValue
      self._checkMember('realValue')
      return self.uglySide.call(
          'ritual_get_14QQuick3DObject14ItemChangeData9realValue',
      )

    @boolValue.GET
    def _getBoolValue(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuick3DObject::ItemChangeData::boolValue'.
      """
      #  reads the data member bool QQuick3DObject::ItemChangeData::boolValue
      self._checkMember('boolValue')
      return self.uglySide.call(
          'ritual_get_14QQuick3DObject14ItemChangeData9boolValue',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.SET
    def _setItem(self, value: QQuick3DObject) -> None:
      """
      Writes Qt's data member 'QQuick3DObject *
      QQuick3DObject::ItemChangeData::item'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QQuick3DObject, NoneType)):
        raise TypeException('item', value, QQuick3DObject, NoneType)
      #  writes the data member QQuick3DObject *
      #      QQuick3DObject::ItemChangeData::item
      self.uglySide.call(
          'ritual_set_14QQuick3DObject14ItemChangeData4item',
          self._addressOf(value),
      )
      self._noteMember('item', value)

    @realValue.SET
    def _setRealValue(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuick3DObject::ItemChangeData::realValue'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('realValue', value, int, float)
      #  writes the data member qreal
      #      QQuick3DObject::ItemChangeData::realValue
      self.uglySide.call(
          'ritual_set_14QQuick3DObject14ItemChangeData9realValue', value,
      )
      self._noteMember('realValue')

    @boolValue.SET
    def _setBoolValue(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuick3DObject::ItemChangeData::boolValue'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('boolValue', value, bool)
      #  writes the data member bool
      #      QQuick3DObject::ItemChangeData::boolValue
      self.uglySide.call(
          'ritual_set_14QQuick3DObject14ItemChangeData9boolValue', value,
      )
      self._noteMember('boolValue')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ItemChangeData:
      """
      Gives a new QQuick3DObject::ItemChangeData made by Qt's copy
      constructor: a C++ QQuick3DObject::ItemChangeData of its own, which
      Python owns, holding what this one holds.
      """
      return QQuick3DObject.ItemChangeData(self)

    def __deepcopy__(self, memo: dict) -> ItemChangeData:
      """As '__copy__': C++ copies a QQuick3DObject::ItemChangeData whole."""
      return QQuick3DObject.ItemChangeData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QQuick3DObject)
    @overload(NoneType)
    def __init__(self, v: Optional[QQuick3DObject]) -> None:
      """
      Calls Qt's
      'QQuick3DObject::ItemChangeData::ItemChangeData(QQuick3DObject *v)' at
      once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dobject-itemchangedata.html

      Parameters
      ----------

      v : Optional[QQuick3DObject]
        Passed on as the address of its C++ object. None is passed on as no
        object. Qt goes on reading it, so the object made holds it for as
        long as it lives itself; the program may let go of it.
      """
      #  QQuick3DObject::ItemChangeData::ItemChangeData(QQuick3DObject *v)
      self._noteCreation(
          QQuick3DObject.ItemChangeData, lambda: Rituals.callFrom(
              'QtQuick3D', 'ritual_ZN14QQuick3DObject14ItemChangeDataC1EPS_',
              self._madeOnAddress(v),
          ))
      self._getUglySide()
      self._noteMember('item', v)

    @overload(float)
    def __init__(self, v: float) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DObject::ItemChangeData::ItemChangeData(qreal v)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dobject-itemchangedata.html

      Parameters
      ----------

      v : float
        Passed on as it is.
      """
      #  QQuick3DObject::ItemChangeData::ItemChangeData(qreal v)
      self._noteCreation(
          QQuick3DObject.ItemChangeData, lambda: Rituals.callFrom(
              'QtQuick3D', 'ritual_ZN14QQuick3DObject14ItemChangeDataC1Ed',
              v,
          ))
      self._noteMember('realValue')

    @overload(bool)
    def __init__(self, v: bool) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DObject::ItemChangeData::ItemChangeData(bool v)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dobject-itemchangedata.html

      Parameters
      ----------

      v : bool
        Passed on as it is.
      """
      #  QQuick3DObject::ItemChangeData::ItemChangeData(bool v)
      self._noteCreation(
          QQuick3DObject.ItemChangeData, lambda: Rituals.callFrom(
              'QtQuick3D', 'ritual_ZN14QQuick3DObject14ItemChangeDataC1Eb',
              v,
          ))
      self._noteMember('boolValue')

    @overload(THIS)
    def __init__(self, other: QQuick3DObject.ItemChangeData) -> None:
      """
      Calls Qt's 'QQuick3DObject::ItemChangeData::ItemChangeData(const
      QQuick3DObject::ItemChangeData &other)' at once, as C++ does: Qt reads
      what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dobject-itemchangedata.html

      Parameters
      ----------

      other : QQuick3DObject.ItemChangeData
        Passed on as a value: Qt reads the C++
        QQuick3DObject::ItemChangeData, which stays Python's own.
      """
      #  QQuick3DObject::ItemChangeData::ItemChangeData(const
      #      QQuick3DObject::ItemChangeData &other)
      self._noteCreation(
          QQuick3DObject.ItemChangeData, lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN14QQuick3DObject14ItemChangeDataC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()
      self._noteCopied(other)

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

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuick3DObject::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DObject::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN14QQuick3DObject2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DObject'
  #  The signals Qt declares in QQuick3DObject, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('parentChanged', 'childrenChanged', 'stateChanged')

  #  Qt's QQuick3DObject is built on more than one class. The part of a C++
  #  QQuick3DObject that belongs to a class after the first begins somewhere
  #  inside the object, and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus': 'ritual_cast_QQuick3DObject_QQmlParserStatus',
  }

  #  A C++ QQuick3DObject Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DObject'

  #  The functions Qt calls itself that QQuick3DObject is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'updateSpatialNode': (
          ('_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject',
           ('address', 'memory', ''),
           (
               ('address', 'address',
                'QtQuick3DRuntimeRender:QSSGRenderGraphObject'),
           )),
      ),
      'markAllDirty': (
          ('_ZN14QQuick3DObject12markAllDirtyEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'itemChange': (
          ('_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChan'
           'geDataE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtQuick3D:QQuick3DObject.ItemChange'),
               ('address', 'value',
                'QtQuick3D:QQuick3DObject.ItemChangeData'),
           )),
      ),
      'preSync': (
          ('_ZN14QQuick3DObject7preSyncEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  What Qt calls in the place of a function a class of a program writes:
  #  '_handSpatialNode' looks at what 'updateSpatialNode' gives before Qt is
  #  handed it, and '_handItemChange' says which member of its data Qt wrote.
  __virtual_turns__ = {
      'updateSpatialNode': '_handSpatialNode',
      'itemChange': '_handItemChange',
  }

  #  Fallback Variables

  #  Private Variables
  #  What Qt handed 'updateSpatialNode' and what Qt's own gave in the call
  #  Qt is in; None outside of one.
  __spatial_call__ = None
  #  The signal by which Qt has whatever draws with the object ask anew for
  #  what 'updateSpatialNode' gave, as a Model for its geometry, which keeps
  #  the address of it. Named by the classes that have one.
  __spatial_signal__ = None
  #  The member of ItemChangeData Qt writes for each change. No function of
  #  Python reads 'sceneManager': Qt keeps the class of it to itself.
  __change_members__ = {
      'ItemChildAddedChange': 'item',
      'ItemChildRemovedChange': 'item',
      'ItemSceneChange': 'sceneManager',
      'ItemVisibleHasChanged': 'boolValue',
      'ItemParentHasChanged': 'item',
      'ItemOpacityHasChanged': 'realValue',
      'ItemActiveFocusHasChanged': 'boolValue',
      'ItemRotationHasChanged': 'realValue',
      'ItemAntialiasingHasChanged': 'boolValue',
      'ItemDevicePixelRatioHasChanged': 'realValue',
      'ItemEnabledHasChanged': 'boolValue',
  }

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DObject::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DObject::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QQuick3DObject10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def state(self) -> str:
    """
    Calls Qt's 'QString QQuick3DObject::state() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#state

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DObject::state() const
    return self.uglySide.call('ritual_ZNK14QQuick3DObject5stateEv')

  def childItems(self) -> QList[QQuick3DObject]:
    """
    Calls Qt's 'QList<QQuick3DObject *> QQuick3DObject::childItems() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#childItems

    Returns
    -------

    QList[QQuick3DObject]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuick3DObject *> QQuick3DObject::childItems() const
    address = self.uglySide.call('ritual_ZNK14QQuick3DObject10childItemsEv')
    return QList[QQuick3DObject]._cuteOwning(address)

  def parentItem(self) -> Optional[QQuick3DObject]:
    """
    Calls Qt's 'QQuick3DObject *QQuick3DObject::parentItem() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#parentItem

    Returns
    -------

    Optional[QQuick3DObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DObject *QQuick3DObject::parentItem() const
    address = self.uglySide.call('ritual_ZNK14QQuick3DObject10parentItemEv')
    return QQuick3DObject._cuteAt(address)

  def isComponentComplete(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DObject::isComponentComplete() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobject.html#isComponentComplete
    """
    #  bool QQuick3DObject::isComponentComplete() const
    return self.uglySide.call(
        'ritual_ZNK14QQuick3DObject19isComponentCompleteEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setState(self, state: str) -> None:
    """
    Calls Qt's 'void QQuick3DObject::setState(const QString &state)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#setState

    Parameters
    ----------

    state : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuick3DObject::setState(const QString &state)
    self.uglySide.call(
        'ritual_ZN14QQuick3DObject8setStateERK7QString', state,
    )

  @overload(THIS)
  @overload(NoneType)
  def setParentItem(self, parentItem: Optional[QQuick3DObject]) -> None:
    """
    Calls Qt's 'void QQuick3DObject::setParentItem(QQuick3DObject
    *parentItem)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#setParentItem

    Parameters
    ----------

    parentItem : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DObject::setParentItem(QQuick3DObject *parentItem)
    self.uglySide.call(
        'ritual_ZN14QQuick3DObject13setParentItemEPS_',
        self._addressOf(parentItem),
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
  @overload(THIS)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DObject] = None) -> None:
    """
    Calls Qt's 'QQuick3DObject::QQuick3DObject(QQuick3DObject *parent)' at
    once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#QQuick3DObject

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DObject::QQuick3DObject(QQuick3DObject *parent)
    self._noteCreation(QQuick3DObject, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN14QQuick3DObjectC1EPS_',
        self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _createUglySide(self) -> None:
    """
    Makes the C++ object as 'CuteMixin' does, and has it leave the list
    'extensions' of every View3D as it goes: Qt keeps its address there and
    reads it afterwards. A View3D is found where it hangs together with a
    window or with a scene the object had a place in, and where the program
    has held it. Written by hand on 2026-12-22.
    """
    super()._createUglySide()
    Rituals.callFrom(
        'QtQuick3D', 'ritual_cute_scene_item_watch',
        self._valueOf(self, 'QQuick3DObject'))

  def _handSpatialNode(
      self, node: Optional[QSSGRenderGraphObject]) -> Optional[int]:
    """
    What Qt calls where a class of a program writes 'updateSpatialNode':
    runs that, and hands Qt what it gave once Qt can do with it. Where it
    gives None for a node Qt has, whoever draws with the object is told by
    the signal '__spatial_signal__' names. What Qt's own made in the call and
    Qt is not given is removed, as nobody has it. Written by hand on
    2026-12-22.

    Returns
    -------

    Optional[int]
      The address of what Qt is to draw, None for nothing.

    Raises
    ------

    TypeException
      The program gave something else than a QSSGRenderGraphObject or None.

    ValueError
      It gave one that is not Qt's for this object, or an extension Qt has
      for another object or removes.
    """
    from ..QtQuick3DRuntimeRender import QSSGRenderExtension
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    from . import QQuick3DRenderExtension
    before, call = self.__spatial_call__, [node]
    self.__spatial_call__ = call
    drawn = node
    try:
      given = self._askVirtual('updateSpatialNode', node)
      if given is None:
        if node is not None and self.__spatial_signal__ is not None:
          #  Qt removes 'node' now and tells nobody: its own functions give
          #  back each node they have. What draws with it keeps its address.
          getattr(self, self.__spatial_signal__).emit()
        return None
      if not isinstance(given, QSSGRenderGraphObject):
        raise TypeException(
            'updateSpatialNode', given, QSSGRenderGraphObject, type(None))
      if any(given is one for one in call):
        drawn = given
        return given.uglySide.getAddress()
      if isinstance(given, QSSGRenderExtension) and isinstance(
          self, QQuick3DRenderExtension):
        return given._giveToScene(self)
      infoSpec = """'updateSpatialNode' of '%s' gave a %s that is not Qt's
      for this object. Give back what Qt handed over, what
      'super().updateSpatialNode(node)' gave, or None. An extension of the
      program is given by a class built on QQuick3DRenderExtension."""
      info = infoSpec % (type(self).__name__, type(given).__name__)
      raise ValueError(' '.join(info.split()))
    finally:
      self.__spatial_call__ = before
      #  What Qt made is Qt's, and is known here for this call alone, also
      #  where the program raised: Qt goes on with 'node' then and removes
      #  it later.
      for one in call:
        if one is None or isinstance(one, QSSGRenderExtension):
          continue
        if one.uglySide.isEmptied():
          continue
        address = one.uglySide.getAddress()
        one._endLoan(
            "Qt lent it to 'updateSpatialNode' for that call alone")
        if one is not node and one is not drawn:
          Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_cute_render_graph_object_drop', address)

  def _handItemChange(
      self,
      change: QQuick3DObject.ItemChange,
      data: QQuick3DObject.ItemChangeData,
  ) -> None:
    """
    What Qt calls where a class of a program writes 'itemChange': runs that,
    with 'data' knowing which of its members Qt wrote. Written by hand on
    2026-12-22.
    """
    data._startCall(self.__change_members__.get(change.name, None))
    try:
      self._askVirtual('itemChange', change, data)
    finally:
      data._endCall()

  def _ownSpatialNode(
      self, ritualName: str, node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Runs Qt's own 'updateSpatialNode' of a class, inside Qt's call of it.
    Written by hand on 2026-12-22.

    Raises
    ------

    RuntimeError
      Qt is not in its call: what Qt makes would be given to nobody, and the
      object would count as drawn.

    ValueError
      'node' is not what Qt handed over: Qt would read it as an object of
      another class.
    """
    call = self.__spatial_call__
    if call is None:
      infoSpec = """Qt calls 'updateSpatialNode' itself, as it brings the
      scene up to date. Call 'update()' to have it do so, and
      'super().updateSpatialNode(node)' only in the one your class
      writes."""
      raise RuntimeError(' '.join(infoSpec.split()))
    if not any(node is one for one in call):
      infoSpec = """'updateSpatialNode' of '%s' was handed another node than
      Qt's own for this object. Pass on what Qt handed over."""
      info = infoSpec % type(self).__name__
      raise ValueError(' '.join(info.split()))
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    address = self.uglySide.call(
        ritualName, None if node is None else self._valueOf(node))
    made = QSSGRenderGraphObject._cuteAt(address)
    call.append(made)
    return made

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def updateSpatialNode(
      self, node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DObject::updateSpatialNode(QSSGRenderGraphObject *node)': gives
    what Qt Quick 3D draws for the object.

    What Qt runs itself gives 'node' back as it is.

    Qt calls it on the thread it draws on, as it brings its scene up to date,
    while the thread of the program waits. A program calls it from there
    alone, as 'super().updateSpatialNode(node)'. Written by hand on
    2026-12-22.

    Parameters
    ----------

    node : Optional[QSSGRenderGraphObject]
      What the last call gave, which Qt owns; None the first time, and after
      the object was out of the scene.

    Returns
    -------

    Optional[QSSGRenderGraphObject]
      What Qt is to draw from now on, which Qt owns. It removes 'node' where
      this is another one or None.

    Raises
    ------

    RuntimeError
      Qt is not in its call of this function.

    ValueError
      'node' is not what Qt handed over.
    """
    #  QSSGRenderGraphObject
    #      *QQuick3DObject::updateSpatialNode(QSSGRenderGraphObject *node)
    return self._ownSpatialNode(
        'ritual_own_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRe'
        'nderGraphObject',
        node)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def update(self) -> None:
    """
    Calls Qt's 'void QQuick3DObject::update()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#update
    """
    #  void QQuick3DObject::update()
    self.uglySide.call('ritual_ZN14QQuick3DObject6updateEv')

  def parentChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DObject::parentChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#parentChanged
    """
    #  void QQuick3DObject::parentChanged()
    self.uglySide.call('ritual_ZN14QQuick3DObject13parentChangedEv')

  def childrenChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DObject::childrenChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobject.html#childrenChanged
    """
    #  void QQuick3DObject::childrenChanged()
    self.uglySide.call('ritual_ZN14QQuick3DObject15childrenChangedEv')

  def stateChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DObject::stateChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#stateChanged
    """
    #  void QQuick3DObject::stateChanged()
    self.uglySide.call('ritual_ZN14QQuick3DObject12stateChangedEv')

  def markAllDirty(self) -> None:
    """
    Calls Qt's 'void QQuick3DObject::markAllDirty()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#markAllDirty
    """
    #  void QQuick3DObject::markAllDirty()
    ritual = 'ritual_ZN14QQuick3DObject12markAllDirtyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QQuick3DObject12markAllDirtyEv'
    self.uglySide.call(ritual)

  @overload(ItemChange, ItemChangeData)
  def itemChange(self, ItemChange: ItemChange, a1: ItemChangeData) -> None:
    """
    Calls Qt's 'void QQuick3DObject::itemChange(ItemChange a0, const
    ItemChangeData &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#itemChange

    Parameters
    ----------

    ItemChange : ItemChange
      Passed on as its number.

    a1 : ItemChangeData
      Passed on as a value: Qt reads the C++ QQuick3DObject::ItemChangeData,
      which stays Python's own.

    Raises
    ------

    ValueError
      'a1' holds another member than the one Qt reads for the change; see
      '__change_members__'.

    RuntimeError
      Qt has removed the object 'a1' names.
    """
    #  void QQuick3DObject::itemChange(ItemChange a0, const ItemChangeData
    #      &a1)
    a1._checkFor(self.__change_members__.get(ItemChange.name, None))
    ritual = (
        'ritual_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemC'
        'hangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_1'
          '4ItemChangeDataE')
    self.uglySide.call(ritual, ItemChange.value, self._valueOf(a1))

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQuick3DObject::classBegin()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#classBegin
    """
    #  void QQuick3DObject::classBegin()
    ritual = 'ritual_ZN14QQuick3DObject10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QQuick3DObject10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuick3DObject::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobject.html#componentComplete
    """
    #  void QQuick3DObject::componentComplete()
    ritual = 'ritual_ZN14QQuick3DObject17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QQuick3DObject17componentCompleteEv'
    self.uglySide.call(ritual)

  def preSync(self) -> None:
    """
    Calls Qt's 'void QQuick3DObject::preSync()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobject.html#preSync
    """
    #  void QQuick3DObject::preSync()
    ritual = 'ritual_ZN14QQuick3DObject7preSyncEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QQuick3DObject7preSyncEv'
    self.uglySide.call(ritual)


#  Qt's 'QList<QQuick3DObject *>': the list of QQuick3DObject, which
#  'QList[QQuick3DObject]' gives. It is made here, so that there is one as
#  soon as there can be a QQuick3DObject.
QList.createSpecialization(
    QQuick3DObject, 'address',
    make='ritual_list_make_QQuick3DObject_ptr',
    add='ritual_list_add_QQuick3DObject_ptr',
    size='ritual_list_size_QQuick3DObject_ptr',
    at='ritual_list_at_QQuick3DObject_ptr',
    drop='ritual_list_drop_QQuick3DObject_ptr',
)
