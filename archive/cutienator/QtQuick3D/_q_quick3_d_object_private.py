"""
QQuick3DObjectPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dobject_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuick3DObjectPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate
from ..QtQml import QV4
from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
from . import QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
  from ..QtQuick import QQuickStateGroup
  from . import QQuick3DObjectChangeListener, QQuick3DSceneManager
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQuick3DObjectChangeListener = WAIT['QQuick3DObjectChangeListener']
  QQuick3DSceneManager = WAIT['QQuick3DSceneManager']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DObjectPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuick3DObjectPrivate: a plain Python object standing
  in front of one C++ QQuick3DObjectPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQuick3DObjectPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DObjectPrivate that has a ritual and that
  Python can call so far, 40 names in all: 'q_func', 'get',
  'updateSpatialNode', 'init', 'state', 'setState', 'data_append',
  'data_count', 'data_at', 'data_clear', 'resources_at', 'resources_append',
  'resources_count', 'resources_clear', 'children_append', 'children_count',
  'children_at', 'children_clear', '_q_resourceObjectDeleted',
  '_q_cleanupContentItem2D', '_q_createJSWrapper', 'addItemChangeListener',
  'updateOrAddItemChangeListener', 'removeItemChangeListener', '_states',
  'dirtyToString', 'dirty', 'addToDirtyList', 'removeFromDirtyList',
  'hasFlag', 'setCulled', 'addChild', 'removeChild', 'siblingOrderChanged',
  'refSceneManager', 'derefSceneManager', 'updateSubFocusItem', 'itemChange',
  'updatePolish', 'requestSecondaryUpdate'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QQuick3DObjectPrivate that
  Python can read are attributes, 20 in all: 'changeListeners',
  '_stateGroup', 'dirtyAttributes', 'nextDirtyItem', 'prevDirtyItem',
  'sceneManager', 'sceneRefCount', 'parentItem', 'childItems',
  'subFocusItem', 'spatialNode', 'type', 'flags', 'secondaryUpdateRequested',
  'componentComplete', 'preSyncNeeded', 'culled', 'sharedResource',
  'contentItem2d', 'profilingId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuick3DObject *QQuick3DObjectPrivate::q_func() const': takes
    in Python what 'QQuick3DObject *QQuick3DObjectPrivate::q_func()' takes.
  - Qt's 'const QQuick3DObjectPrivate *QQuick3DObjectPrivate::get(const
    QQuick3DObject *item)': takes in Python what 'QQuick3DObjectPrivate
    *QQuick3DObjectPrivate::get(QQuick3DObject *item)' takes.
  - Qt's 'QQuick3DObjectPrivate::~QQuick3DObjectPrivate()': the destructor:
    Python never removes a C++ QQuick3DObjectPrivate.
  - Qt's 'QQmlListProperty<QObject> QQuick3DObjectPrivate::data()': gives a
    type Python has no way to take yet.
  - Qt's 'QQmlListProperty<QObject> QQuick3DObjectPrivate::resources()':
    gives a type Python has no way to take yet.
  - Qt's 'QQmlListProperty<QQuick3DObject>
    QQuick3DObjectPrivate::children()': gives a type Python has no way to
    take yet.
  - Qt's 'QQmlListProperty<QQuickState> QQuick3DObjectPrivate::states()':
    gives a type Python has no way to take yet.
  - Qt's 'QQmlListProperty<QQuickTransition>
    QQuick3DObjectPrivate::transitions()': gives a type Python has no way to
    take yet.
  - Qt's 'writes the data member QQuick3DObject **
    QQuick3DObjectPrivate::prevDirtyItem': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuick3DSceneManager>
    QQuick3DObjectPrivate::sceneManager': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 55 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ QQuick3DObjectPrivate is created at the first use, not by
    'QQuick3DObjectPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DObjectPrivate.
  - Each name of Qt's QQuick3DObjectPrivate that has no cute function yet,
    'attachWatcher', 'attachWatcherPriv', 'data', 'resources', 'states',
    'transitions', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  - Qt's QQuick3DObjectPrivate has static functions beside functions of the
    object at 'refSceneManager', 'derefSceneManager'. Through an object, as
    in C++, a call only a static function takes is handed to it, through the
    class.
  """

  #  The enums Qt writes inside QQuick3DObjectPrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class ChangeType(CuteFlags):
    """
    The flags enum 'QQuick3DObjectPrivate::ChangeType' of Qt, with the 11
    names Qt gives in it. Qt names the type of its combinations
    'QQuick3DObjectPrivate::ChangeTypes'.
    """

    Geometry = 0x1
    SiblingOrder = 0x2
    Visibility = 0x4
    Opacity = 0x8
    Destroyed = 0x10
    Parent = 0x20
    Children = 0x40
    Rotation = 0x80
    ImplicitWidth = 0x100
    ImplicitHeight = 0x200
    Enabled = 0x400

  ChangeTypes = ChangeType

  class DirtyType(CuteNum):
    """
    The enum 'QQuick3DObjectPrivate::DirtyType' of Qt, with the 23 names Qt
    gives in it.
    """

    TransformOrigin = Kee[int](1)
    Transform = Kee[int](2)
    BasicTransform = Kee[int](4)
    Position = Kee[int](8)
    Size = Kee[int](16)
    ZValue = Kee[int](32)
    Content = Kee[int](64)
    Smooth = Kee[int](128)
    OpacityValue = Kee[int](256)
    ChildrenChanged = Kee[int](512)
    ChildrenStackingChanged = Kee[int](1024)
    ParentChanged = Kee[int](2048)
    Clip = Kee[int](4096)
    Window = Kee[int](8192)
    EffectReference = Kee[int](32768)
    Visible = Kee[int](65536)
    HideReference = Kee[int](131072)
    Antialiasing = Kee[int](262144)
    InstanceRootChanged = Kee[int](524288)
    TransformUpdateMask = Kee[int](8207)
    ComplexTransformUpdateMask = Kee[int](8194)
    ContentUpdateMask = Kee[int](270544)
    ChildrenUpdateMask = Kee[int](42496)

  class Flags(CuteNum, scoped=True):
    """
    The enum 'QQuick3DObjectPrivate::Flags' of Qt, with the 2 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NULL = Kee[int](0)
    RequiresSecondaryUpdate = Kee[int](1)

  #  The classes Qt writes inside QQuick3DObjectPrivate, each a class in here
  #  as in C++.

  class ChangeListener(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DObjectPrivate::ChangeListener: a plain
    Python object standing in front of one C++
    QQuick3DObjectPrivate::ChangeListener.

    C++ hands a QQuick3DObjectPrivate::ChangeListener around as a copy, so
    every C++ QQuick3DObjectPrivate::ChangeListener behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQuick3DObjectPrivate::ChangeListener that has a
    ritual and that Python can call so far, 1 name in all: '__eq__'. It can
    be made from Python, in 1 way; see '__init__'. The data members of Qt's
    QQuick3DObjectPrivate::ChangeListener that Python can read are
    attributes, 1 in all: 'listener'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DObjectPrivate::ChangeListener::ChangeListener(
      QQuick3DObjectChangeListener *l, ChangeTypes t)': names the enum
      'QQuick3DObjectPrivate::ChangeType', whose class cannot be named here.
    - Qt's 'QQuick3DObjectPrivate::ChangeListener::~ChangeListener()': the
      destructor: Python removes its C++
      QQuick3DObjectPrivate::ChangeListener by it, and has no other use for
      it.
    - Qt's 'reads the data member ChangeTypes
      QQuick3DObjectPrivate::ChangeListener::types': gives the enum
      'QQuick3DObjectPrivate::ChangeType', whose class cannot be named here.

    What has no ritual
    ------------------

    1 of the 5 functions Qt declares: 1 the compiler refuses its ritual as it
    would be written here.

    What to expect
    --------------

    - The C++ QQuick3DObjectPrivate::ChangeListener is created at the first
      use, not by 'QQuick3DObjectPrivate::ChangeListener(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DObjectPrivate::ChangeListener back gives a
      copy the ritual made for Python, in a new cute
      QQuick3DObjectPrivate::ChangeListener.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DObjectPrivate::ChangeListener'

    #  Qt's '~QQuick3DObjectPrivate::ChangeListener()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QQuick3DObjectPrivate::ChangeListener behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN21QQuick3DObjectPrivate14ChangeListenerD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DObjectPrivate::ChangeListener, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    listener = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @listener.GET
    def _getListener(self) -> Optional[QQuick3DObjectChangeListener]:
      """
      Reads Qt's data member 'QQuick3DObjectChangeListener *
      QQuick3DObjectPrivate::ChangeListener::listener'.
      """
      #  reads the data member QQuick3DObjectChangeListener *
      #      QQuick3DObjectPrivate::ChangeListener::listener
      address = self.uglySide.call(
          'ritual_get_21QQuick3DObjectPrivate14ChangeListener8listener',
      )
      from . import QQuick3DObjectChangeListener
      return QQuick3DObjectChangeListener._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @listener.SET
    def _setListener(self, value: QQuick3DObjectChangeListener) -> None:
      """
      Writes Qt's data member 'QQuick3DObjectChangeListener *
      QQuick3DObjectPrivate::ChangeListener::listener'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQuick3DObjectChangeListener
      if not isinstance(value, (QQuick3DObjectChangeListener, NoneType)):
        raise TypeException(
            'listener', value, QQuick3DObjectChangeListener, NoneType)
      #  writes the data member QQuick3DObjectChangeListener *
      #      QQuick3DObjectPrivate::ChangeListener::listener
      self.uglySide.call(
          'ritual_set_21QQuick3DObjectPrivate14ChangeListener8listener',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeListener:
      """
      Gives a new QQuick3DObjectPrivate::ChangeListener made by Qt's copy
      constructor: a C++ QQuick3DObjectPrivate::ChangeListener of its own,
      which Python owns, holding what this one holds.
      """
      return QQuick3DObjectPrivate.ChangeListener(self)

    def __deepcopy__(self, memo: dict) -> ChangeListener:
      """As '__copy__': C++ copies a QQuick3DObjectPrivate::ChangeListener whole."""
      return QQuick3DObjectPrivate.ChangeListener(self)

    @overload(THIS)
    def __eq__(self, other: QQuick3DObjectPrivate.ChangeListener) -> bool:
      """
      Calls Qt's 'bool
      QQuick3DObjectPrivate::ChangeListener::operator==(const ChangeListener
      &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dobjectprivate-changelistener.html

      Parameters
      ----------

      other : QQuick3DObjectPrivate.ChangeListener
        Passed on as a value: Qt reads the C++
        QQuick3DObjectPrivate::ChangeListener, which stays Python's own.
      """
      #  bool QQuick3DObjectPrivate::ChangeListener::operator==(const
      #      ChangeListener &other) const
      return self.uglySide.call(
          'ritual_ZNK21QQuick3DObjectPrivate14ChangeListenereqERKS0_',
          self._valueOf(other),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QQuick3DObjectPrivate.ChangeListener) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DObjectPrivate::ChangeListener::ChangeListener(const
      QQuick3DObjectPrivate::ChangeListener &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dobjectprivate-changelistener.html

      Parameters
      ----------

      other : QQuick3DObjectPrivate.ChangeListener
        Passed on as a value: Qt reads the C++
        QQuick3DObjectPrivate::ChangeListener, which stays Python's own.
      """
      #  QQuick3DObjectPrivate::ChangeListener::ChangeListener(const
      #      QQuick3DObjectPrivate::ChangeListener &other)
      self._noteCreation(
          QQuick3DObjectPrivate.ChangeListener, lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN21QQuick3DObjectPrivate14ChangeListenerC1ERKS0_',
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

  #  Qt's 'QList<QQuick3DObjectPrivate::ChangeListener>': the list of
  #  QQuick3DObjectPrivate::ChangeListener, which 'QList[ChangeListener]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QQuick3DObjectPrivate::ChangeListener.
  QList.createSpecialization(
      ChangeListener, 'value',
      make='ritual_list_make_QQuick3DObjectPrivate__ChangeListener',
      add='ritual_list_add_QQuick3DObjectPrivate__ChangeListener',
      size='ritual_list_size_QQuick3DObjectPrivate__ChangeListener',
      at='ritual_list_at_QQuick3DObjectPrivate__ChangeListener',
      drop='ritual_list_drop_QQuick3DObjectPrivate__ChangeListener',
  )

  class ConnectionKey(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DObjectPrivate::ConnectionKey: a plain
    Python object standing in front of one C++
    QQuick3DObjectPrivate::ConnectionKey.

    C++ hands a QQuick3DObjectPrivate::ConnectionKey around as a copy, so
    every C++ QQuick3DObjectPrivate::ConnectionKey behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQuick3DObjectPrivate::ConnectionKey that has a
    ritual and that Python can call so far, 1 name in all: '__eq__'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DObjectPrivate::ConnectionKey that Python can read are attributes,
    1 in all: 'context'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DObjectPrivate::ConnectionKey::~ConnectionKey()': the
      destructor: Python removes its C++ QQuick3DObjectPrivate::ConnectionKey
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQuick3DObjectPrivate::ConnectionKey is created at the first
      use, not by 'QQuick3DObjectPrivate::ConnectionKey(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DObjectPrivate::ConnectionKey back gives a
      copy the ritual made for Python, in a new cute
      QQuick3DObjectPrivate::ConnectionKey.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DObjectPrivate::ConnectionKey'

    #  Qt's '~QQuick3DObjectPrivate::ConnectionKey()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QQuick3DObjectPrivate::ConnectionKey behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN21QQuick3DObjectPrivate13ConnectionKeyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DObjectPrivate::ConnectionKey, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    context = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @context.GET
    def _getContext(self) -> Optional[QObject]:
      """
      Reads Qt's data member 'QObject *
      QQuick3DObjectPrivate::ConnectionKey::context'.
      """
      #  reads the data member QObject *
      #      QQuick3DObjectPrivate::ConnectionKey::context
      address = self.uglySide.call(
          'ritual_get_21QQuick3DObjectPrivate13ConnectionKey7context',
      )
      from ..QtCore import QObject
      return QObject._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @context.SET
    def _setContext(self, value: QObject) -> None:
      """
      Writes Qt's data member 'QObject *
      QQuick3DObjectPrivate::ConnectionKey::context'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QObject
      if not isinstance(value, (QObject, NoneType)):
        raise TypeException('context', value, QObject, NoneType)
      #  writes the data member QObject *
      #      QQuick3DObjectPrivate::ConnectionKey::context
      self.uglySide.call(
          'ritual_set_21QQuick3DObjectPrivate13ConnectionKey7context',
          self._addressOf(value, 'QObject'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ConnectionKey:
      """
      Gives a new QQuick3DObjectPrivate::ConnectionKey made by Qt's copy
      constructor: a C++ QQuick3DObjectPrivate::ConnectionKey of its own,
      which Python owns, holding what this one holds.
      """
      return QQuick3DObjectPrivate.ConnectionKey(self)

    def __deepcopy__(self, memo: dict) -> ConnectionKey:
      """As '__copy__': C++ copies a QQuick3DObjectPrivate::ConnectionKey whole."""
      return QQuick3DObjectPrivate.ConnectionKey(self)

    @overload(THIS)
    def __eq__(self, b: QQuick3DObjectPrivate.ConnectionKey) -> bool:
      """
      Calls Qt's 'bool operator==(const ConnectionKey &a, const ConnectionKey
      &b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dobjectprivate-connectionkey.html

      Parameters
      ----------

      b : QQuick3DObjectPrivate.ConnectionKey
        Passed on as a value: Qt reads the C++
        QQuick3DObjectPrivate::ConnectionKey, which stays Python's own.
      """
      #  bool operator==(const ConnectionKey &a, const ConnectionKey &b)
      return Rituals.callFrom(
          'QtQuick3D',
          'ritual_ZeqRKN21QQuick3DObjectPrivate13ConnectionKeyES2_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(b),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DObjectPrivate::ConnectionKey::ConnectionKey()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dobjectprivate-connectionkey.html
      """
      #  QQuick3DObjectPrivate::ConnectionKey::ConnectionKey()
      self._noteCreation(
          QQuick3DObjectPrivate.ConnectionKey, lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN21QQuick3DObjectPrivate13ConnectionKeyC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuick3DObjectPrivate.ConnectionKey) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DObjectPrivate::ConnectionKey::ConnectionKey(const
      QQuick3DObjectPrivate::ConnectionKey &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dobjectprivate-connectionkey.html

      Parameters
      ----------

      other : QQuick3DObjectPrivate.ConnectionKey
        Passed on as a value: Qt reads the C++
        QQuick3DObjectPrivate::ConnectionKey, which stays Python's own.
      """
      #  QQuick3DObjectPrivate::ConnectionKey::ConnectionKey(const
      #      QQuick3DObjectPrivate::ConnectionKey &other)
      self._noteCreation(
          QQuick3DObjectPrivate.ConnectionKey, lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN21QQuick3DObjectPrivate13ConnectionKeyC1ERKS0_',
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

  class ExtraData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DObjectPrivate::ExtraData: a plain Python
    object standing in front of one C++ QQuick3DObjectPrivate::ExtraData.

    C++ hands a QQuick3DObjectPrivate::ExtraData around as a copy, so every
    C++ QQuick3DObjectPrivate::ExtraData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuick3DObjectPrivate::ExtraData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DObjectPrivate::ExtraData that Python can read are attributes, 2
    in all: 'hideRefCount', 'resourcesList'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DObjectPrivate::ExtraData::~ExtraData()': the destructor:
      Python removes its C++ QQuick3DObjectPrivate::ExtraData by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQuick3DObjectPrivate::ExtraData is created at the first use,
      not by 'QQuick3DObjectPrivate::ExtraData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DObjectPrivate::ExtraData back gives a copy
      the ritual made for Python, in a new cute
      QQuick3DObjectPrivate::ExtraData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DObjectPrivate::ExtraData'

    #  Qt's '~QQuick3DObjectPrivate::ExtraData()'. Naming it makes this a
    #  value class: Python owns every C++ QQuick3DObjectPrivate::ExtraData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QQuick3DObjectPrivate9ExtraDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DObjectPrivate::ExtraData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    hideRefCount = Field()
    resourcesList = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @hideRefCount.GET
    def _getHideRefCount(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DObjectPrivate::ExtraData::hideRefCount'.
      """
      #  reads the data member int
      #      QQuick3DObjectPrivate::ExtraData::hideRefCount
      return self.uglySide.call(
          'ritual_get_21QQuick3DObjectPrivate9ExtraData12hideRefCount',
      )

    @resourcesList.GET
    def _getResourcesList(self) -> QList[QObject]:
      """
      Reads Qt's data member 'QObjectList
      QQuick3DObjectPrivate::ExtraData::resourcesList' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuick3DObjectPrivate::ExtraData. It keeps this object
      alive while it is held.
      """
      #  reads the data member QObjectList
      #      QQuick3DObjectPrivate::ExtraData::resourcesList
      address = self.uglySide.call(
          'ritual_get_21QQuick3DObjectPrivate9ExtraData13resourcesList',
      )
      from ..QtCore import QObject
      return QList[QObject]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @hideRefCount.SET
    def _setHideRefCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DObjectPrivate::ExtraData::hideRefCount'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('hideRefCount', value, int)
      #  writes the data member int
      #      QQuick3DObjectPrivate::ExtraData::hideRefCount
      self.uglySide.call(
          'ritual_set_21QQuick3DObjectPrivate9ExtraData12hideRefCount',
          value,
      )

    @resourcesList.SET
    def _setResourcesList(self, value: QList[QObject]) -> None:
      """
      Writes Qt's data member 'QObjectList
      QQuick3DObjectPrivate::ExtraData::resourcesList'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QObject
      if isinstance(value, (list, tuple)):
        value = QList[QObject](value)
      if not isinstance(value, QList[QObject]):
        raise TypeException('resourcesList', value, QList[QObject])
      #  writes the data member QObjectList
      #      QQuick3DObjectPrivate::ExtraData::resourcesList
      self.uglySide.call(
          'ritual_set_21QQuick3DObjectPrivate9ExtraData13resourcesList',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExtraData:
      """
      Gives a new QQuick3DObjectPrivate::ExtraData made by Qt's copy
      constructor: a C++ QQuick3DObjectPrivate::ExtraData of its own, which
      Python owns, holding what this one holds.
      """
      return QQuick3DObjectPrivate.ExtraData(self)

    def __deepcopy__(self, memo: dict) -> ExtraData:
      """As '__copy__': C++ copies a QQuick3DObjectPrivate::ExtraData whole."""
      return QQuick3DObjectPrivate.ExtraData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DObjectPrivate::ExtraData::ExtraData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dobjectprivate-extradata.html#ExtraData
      """
      #  QQuick3DObjectPrivate::ExtraData::ExtraData()
      self._noteCreation(
          QQuick3DObjectPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuick3D', 'ritual_ZN21QQuick3DObjectPrivate9ExtraDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuick3DObjectPrivate.ExtraData) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DObjectPrivate::ExtraData::ExtraData(const
      QQuick3DObjectPrivate::ExtraData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dobjectprivate-extradata.html#ExtraData

      Parameters
      ----------

      other : QQuick3DObjectPrivate.ExtraData
        Passed on as a value: Qt reads the C++
        QQuick3DObjectPrivate::ExtraData, which stays Python's own.
      """
      #  QQuick3DObjectPrivate::ExtraData::ExtraData(const
      #      QQuick3DObjectPrivate::ExtraData &other)
      self._noteCreation(
          QQuick3DObjectPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN21QQuick3DObjectPrivate9ExtraDataC1ERKS0_',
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

  @staticmethod
  @overload(QQuick3DObject)
  @overload(NoneType)
  def get(item: Optional[QQuick3DObject]) -> Optional[QQuick3DObjectPrivate]:
    """
    Calls Qt's 'QQuick3DObjectPrivate
    *QQuick3DObjectPrivate::get(QQuick3DObject *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobjectprivate.html#get

    Parameters
    ----------

    item : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuick3DObjectPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DObjectPrivate *QQuick3DObjectPrivate::get(QQuick3DObject
    #      *item)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate3getEP14QQuick3DObject',
        CuteMixin._addressOf(item),
    )
    return QQuick3DObjectPrivate._cuteAt(address)

  @staticmethod
  @overload(QQuick3DObject, QSSGRenderGraphObject)
  @overload(QQuick3DObject, NoneType)
  @overload(NoneType, QSSGRenderGraphObject)
  @overload(NoneType, NoneType)
  def updateSpatialNode(
      o: Optional[QQuick3DObject],
      n: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DObjectPrivate::updateSpatialNode(QQuick3DObject *o,
    QSSGRenderGraphObject *n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#updateSpatialNode

    Parameters
    ----------

    o : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRenderGraphObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderGraphObject
    #      *QQuick3DObjectPrivate::updateSpatialNode(QQuick3DObject *o,
    #      QSSGRenderGraphObject *n)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate17updateSpatialNodeEP14QQuick3DObj'
        'ectP21QSSGRenderGraphObject',
        CuteMixin._addressOf(o), CuteMixin._addressOf(n),
    )
    return QSSGRenderGraphObject._cuteAt(address)

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def data_append(prop: Optional[int], o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QQuick3DObjectPrivate::data_append(QQmlListProperty<QObject> *a0, QObject
    *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#data_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DObjectPrivate::data_append(QQmlListProperty<QObject> *a0,
    #      QObject *a1)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate11data_appendEP16QQmlListPropertyI'
        '7QObjectEPS1_',
        prop, CuteMixin._addressOf(o, 'QObject'),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_count(property: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuick3DObjectPrivate::data_count(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#data_count

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QQuick3DObjectPrivate::data_count(QQmlListProperty<QObject>
    #      *a0)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate10data_countEP16QQmlListPropertyI7'
        'QObjectE',
        property,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def data_at(property: Optional[int], i: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QQuick3DObjectPrivate::data_at(QQmlListProperty<QObject> *a0, qsizetype
    a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobjectprivate.html#data_at

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQuick3DObjectPrivate::data_at(QQmlListProperty<QObject> *a0,
    #      qsizetype a1)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate7data_atEP16QQmlListPropertyI7QObj'
        'ectEx',
        property, i,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_clear(property: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuick3DObjectPrivate::data_clear(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#data_clear

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuick3DObjectPrivate::data_clear(QQmlListProperty<QObject> *a0)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate10data_clearEP16QQmlListPropertyI7'
        'QObjectE',
        property,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def resources_at(prop: Optional[int], index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QQuick3DObjectPrivate::resources_at(QQmlListProperty<QObject> *a0,
    qsizetype a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#resources_at

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQuick3DObjectPrivate::resources_at(QQmlListProperty<QObject>
    #      *a0, qsizetype a1)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate12resources_atEP16QQmlListProperty'
        'I7QObjectEx',
        prop, index,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def resources_append(
      prop: Optional[int],
      object: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DObjectPrivate::resources_append(QQmlListProperty<QObject> *a0,
    QObject *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#resources_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DObjectPrivate::resources_append(QQmlListProperty<QObject>
    #      *a0, QObject *a1)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate16resources_appendEP16QQmlListProp'
        'ertyI7QObjectEPS1_',
        prop, CuteMixin._addressOf(object, 'QObject'),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def resources_count(prop: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuick3DObjectPrivate::resources_count(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#resources_count

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype
    #      QQuick3DObjectPrivate::resources_count(QQmlListProperty<QObject>
    #      *a0)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate15resources_countEP16QQmlListPrope'
        'rtyI7QObjectE',
        prop,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def resources_clear(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuick3DObjectPrivate::resources_clear(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#resources_clear

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuick3DObjectPrivate::resources_clear(QQmlListProperty<QObject>
    #      *a0)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate15resources_clearEP16QQmlListPrope'
        'rtyI7QObjectE',
        prop,
    )

  @staticmethod
  @overload(int, QQuick3DObject)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DObject)
  @overload(NoneType, NoneType)
  def children_append(
      prop: Optional[int],
      o: Optional[QQuick3DObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DObjectPrivate::children_append(QQmlListProperty<QQuick3DObject>
    *a0, QQuick3DObject *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#children_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DObject>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    o : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DObjectPrivate::children_append(
    #      QQmlListProperty<QQuick3DObject> *a0, QQuick3DObject *a1)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate15children_appendEP16QQmlListPrope'
        'rtyI14QQuick3DObjectEPS1_',
        prop, CuteMixin._addressOf(o),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def children_count(prop: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuick3DObjectPrivate::children_count(QQmlListProperty<QQuick3DObject>
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#children_count

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DObject>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuick3DObjectPrivate::children_count(
    #      QQmlListProperty<QQuick3DObject> *a0)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate14children_countEP16QQmlListProper'
        'tyI14QQuick3DObjectE',
        prop,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def children_at(
      prop: Optional[int],
      index: int,
  ) -> Optional[QQuick3DObject]:
    """
    Calls Qt's 'QQuick3DObject
    *QQuick3DObjectPrivate::children_at(QQmlListProperty<QQuick3DObject> *a0,
    qsizetype a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#children_at

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DObject>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DObject *QQuick3DObjectPrivate::children_at(
    #      QQmlListProperty<QQuick3DObject> *a0, qsizetype a1)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate11children_atEP16QQmlListPropertyI'
        '14QQuick3DObjectEx',
        prop, index,
    )
    return QQuick3DObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def children_clear(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuick3DObjectPrivate::children_clear(QQmlListProperty<QQuick3DObject>
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#children_clear

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DObject>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuick3DObjectPrivate::children_clear(
    #      QQmlListProperty<QQuick3DObject> *a0)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate14children_clearEP16QQmlListProper'
        'tyI14QQuick3DObjectE',
        prop,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DObjectPrivate'

  #  A C++ QQuick3DObjectPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DObjectPrivate'

  #  The functions Qt calls itself that QQuick3DObjectPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'updatePolish': (
          ('_ZN21QQuick3DObjectPrivate12updatePolishEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DObjectPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  changeListeners = Field()
  _stateGroup = Field()
  dirtyAttributes = Field()
  nextDirtyItem = Field()
  prevDirtyItem = Field()
  sceneManager = Field()
  sceneRefCount = Field()
  parentItem = Field()
  childItems = Field()
  subFocusItem = Field()
  spatialNode = Field()
  type = Field()
  flags = Field()
  secondaryUpdateRequested = Field()
  componentComplete = Field()
  preSyncNeeded = Field()
  culled = Field()
  sharedResource = Field()
  contentItem2d = Field()
  profilingId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @changeListeners.GET
  def _getChangeListeners(self) -> QList[ChangeListener]:
    """
    Reads Qt's data member 'QVector<QQuick3DObjectPrivate::ChangeListener>
    QQuick3DObjectPrivate::changeListeners' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DObjectPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QQuick3DObjectPrivate::ChangeListener>
    #      QQuick3DObjectPrivate::changeListeners
    address = self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate15changeListeners',
    )
    return QList[QQuick3DObjectPrivate.ChangeListener]._cuteInside(address, self)

  @_stateGroup.GET
  def _getStateGroup(self) -> Optional[QQuickStateGroup]:
    """
    Reads Qt's data member 'QQuickStateGroup *
    QQuick3DObjectPrivate::_stateGroup'.
    """
    #  reads the data member QQuickStateGroup *
    #      QQuick3DObjectPrivate::_stateGroup
    address = self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate11_stateGroup',
    )
    from ..QtQuick import QQuickStateGroup
    return QQuickStateGroup._cuteAt(address)

  @dirtyAttributes.GET
  def _getDirtyAttributes(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuick3DObjectPrivate::dirtyAttributes'.
    """
    #  reads the data member quint32 QQuick3DObjectPrivate::dirtyAttributes
    return self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate15dirtyAttributes',
    )

  @nextDirtyItem.GET
  def _getNextDirtyItem(self) -> Optional[QQuick3DObject]:
    """
    Reads Qt's data member 'QQuick3DObject *
    QQuick3DObjectPrivate::nextDirtyItem'.
    """
    #  reads the data member QQuick3DObject *
    #      QQuick3DObjectPrivate::nextDirtyItem
    address = self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate13nextDirtyItem',
    )
    return QQuick3DObject._cuteAt(address)

  @prevDirtyItem.GET
  def _getPrevDirtyItem(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQuick3DObject **
    QQuick3DObjectPrivate::prevDirtyItem'.
    """
    #  reads the data member QQuick3DObject **
    #      QQuick3DObjectPrivate::prevDirtyItem
    return self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate13prevDirtyItem',
    )

  @sceneManager.GET
  def _getSceneManager(self) -> Optional[QQuick3DSceneManager]:
    """
    Reads Qt's data member 'QPointer<QQuick3DSceneManager>
    QQuick3DObjectPrivate::sceneManager'.
    """
    #  reads the data member QPointer<QQuick3DSceneManager>
    #      QQuick3DObjectPrivate::sceneManager
    address = self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate12sceneManager',
    )
    from . import QQuick3DSceneManager
    return QQuick3DSceneManager._cuteAt(address)

  @sceneRefCount.GET
  def _getSceneRefCount(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DObjectPrivate::sceneRefCount'.
    """
    #  reads the data member int QQuick3DObjectPrivate::sceneRefCount
    return self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate13sceneRefCount',
    )

  @parentItem.GET
  def _getParentItem(self) -> Optional[QQuick3DObject]:
    """
    Reads Qt's data member 'QQuick3DObject *
    QQuick3DObjectPrivate::parentItem'.
    """
    #  reads the data member QQuick3DObject *
    #      QQuick3DObjectPrivate::parentItem
    address = self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate10parentItem',
    )
    return QQuick3DObject._cuteAt(address)

  @childItems.GET
  def _getChildItems(self) -> QList[QQuick3DObject]:
    """
    Reads Qt's data member 'QList<QQuick3DObject *>
    QQuick3DObjectPrivate::childItems' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuick3DObjectPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DObject *>
    #      QQuick3DObjectPrivate::childItems
    address = self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate10childItems',
    )
    return QList[QQuick3DObject]._cuteInside(address, self)

  @subFocusItem.GET
  def _getSubFocusItem(self) -> Optional[QQuick3DObject]:
    """
    Reads Qt's data member 'QQuick3DObject *
    QQuick3DObjectPrivate::subFocusItem'.
    """
    #  reads the data member QQuick3DObject *
    #      QQuick3DObjectPrivate::subFocusItem
    address = self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate12subFocusItem',
    )
    return QQuick3DObject._cuteAt(address)

  @spatialNode.GET
  def _getSpatialNode(self) -> Optional[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QSSGRenderGraphObject *
    QQuick3DObjectPrivate::spatialNode'.
    """
    #  reads the data member QSSGRenderGraphObject *
    #      QQuick3DObjectPrivate::spatialNode
    address = self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate11spatialNode',
    )
    return QSSGRenderGraphObject._cuteAt(address)

  @type.GET
  def _getType(self) -> QSSGRenderGraphObject.Type:
    """
    Reads Qt's data member 'QQuick3DObjectPrivate::Type
    QQuick3DObjectPrivate::type'.
    """
    #  reads the data member Type QQuick3DObjectPrivate::type
    return QSSGRenderGraphObject.Type(self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate4type',
    ))

  @flags.GET
  def _getFlags(self) -> int:
    """
    Reads Qt's data member 'QQuick3DObjectPrivate::FlagsT
    QQuick3DObjectPrivate::flags'.
    """
    #  reads the data member FlagsT QQuick3DObjectPrivate::flags
    return self.uglySide.call('ritual_get_21QQuick3DObjectPrivate5flags')

  @secondaryUpdateRequested.GET
  def _getSecondaryUpdateRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DObjectPrivate::secondaryUpdateRequested'.
    """
    #  reads the data member bool
    #      QQuick3DObjectPrivate::secondaryUpdateRequested
    return self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate24secondaryUpdateRequested',
    )

  @componentComplete.GET
  def _getComponentComplete(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DObjectPrivate::componentComplete'.
    """
    #  reads the data member bool QQuick3DObjectPrivate::componentComplete
    return self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate17componentComplete',
    )

  @preSyncNeeded.GET
  def _getPreSyncNeeded(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DObjectPrivate::preSyncNeeded'.
    """
    #  reads the data member bool QQuick3DObjectPrivate::preSyncNeeded
    return self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate13preSyncNeeded',
    )

  @culled.GET
  def _getCulled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DObjectPrivate::culled'.
    """
    #  reads the data member bool QQuick3DObjectPrivate::culled
    return self.uglySide.call('ritual_get_21QQuick3DObjectPrivate6culled')

  @sharedResource.GET
  def _getSharedResource(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DObjectPrivate::sharedResource'.
    """
    #  reads the data member bool QQuick3DObjectPrivate::sharedResource
    return self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate14sharedResource',
    )

  @contentItem2d.GET
  def _getContentItem2d(self) -> Optional[QQuick3DItem2D]:
    """
    Reads Qt's data member 'QQuick3DItem2D *
    QQuick3DObjectPrivate::contentItem2d'.
    """
    #  reads the data member QQuick3DItem2D *
    #      QQuick3DObjectPrivate::contentItem2d
    address = self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate13contentItem2d',
    )
    from . import QQuick3DItem2D
    return QQuick3DItem2D._cuteAt(address)

  @profilingId.GET
  def _getProfilingId(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DObjectPrivate::profilingId'.
    """
    #  reads the data member int QQuick3DObjectPrivate::profilingId
    return self.uglySide.call(
        'ritual_get_21QQuick3DObjectPrivate11profilingId',
    )

  def state(self) -> str:
    """
    Calls Qt's 'QString QQuick3DObjectPrivate::state() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobjectprivate.html#state

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DObjectPrivate::state() const
    return self.uglySide.call('ritual_ZNK21QQuick3DObjectPrivate5stateEv')

  def dirtyToString(self) -> str:
    """
    Calls Qt's 'QString QQuick3DObjectPrivate::dirtyToString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#dirtyToString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DObjectPrivate::dirtyToString() const
    return self.uglySide.call(
        'ritual_ZNK21QQuick3DObjectPrivate13dirtyToStringEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @changeListeners.SET
  def _setChangeListeners(self, value: QList[ChangeListener]) -> None:
    """
    Writes Qt's data member 'QVector<QQuick3DObjectPrivate::ChangeListener>
    QQuick3DObjectPrivate::changeListeners'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DObjectPrivate.ChangeListener](value)
    if not isinstance(value, QList[QQuick3DObjectPrivate.ChangeListener]):
      raise TypeException(
          'changeListeners', value, QList[QQuick3DObjectPrivate.ChangeListener])
    #  writes the data member QVector<QQuick3DObjectPrivate::ChangeListener>
    #      QQuick3DObjectPrivate::changeListeners
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate15changeListeners',
        self._valueOf(value),
    )

  @_stateGroup.SET
  def _setStateGroup(self, value: QQuickStateGroup) -> None:
    """
    Writes Qt's data member 'QQuickStateGroup *
    QQuick3DObjectPrivate::_stateGroup'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickStateGroup
    if not isinstance(value, (QQuickStateGroup, NoneType)):
      raise TypeException('_stateGroup', value, QQuickStateGroup, NoneType)
    #  writes the data member QQuickStateGroup *
    #      QQuick3DObjectPrivate::_stateGroup
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate11_stateGroup',
        self._addressOf(value),
    )

  @dirtyAttributes.SET
  def _setDirtyAttributes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuick3DObjectPrivate::dirtyAttributes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dirtyAttributes', value, int)
    #  writes the data member quint32 QQuick3DObjectPrivate::dirtyAttributes
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate15dirtyAttributes', value,
    )

  @nextDirtyItem.SET
  def _setNextDirtyItem(self, value: QQuick3DObject) -> None:
    """
    Writes Qt's data member 'QQuick3DObject *
    QQuick3DObjectPrivate::nextDirtyItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuick3DObject, NoneType)):
      raise TypeException('nextDirtyItem', value, QQuick3DObject, NoneType)
    #  writes the data member QQuick3DObject *
    #      QQuick3DObjectPrivate::nextDirtyItem
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate13nextDirtyItem',
        self._addressOf(value),
    )

  @sceneRefCount.SET
  def _setSceneRefCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DObjectPrivate::sceneRefCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sceneRefCount', value, int)
    #  writes the data member int QQuick3DObjectPrivate::sceneRefCount
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate13sceneRefCount', value,
    )

  @parentItem.SET
  def _setParentItem(self, value: QQuick3DObject) -> None:
    """
    Writes Qt's data member 'QQuick3DObject *
    QQuick3DObjectPrivate::parentItem'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQuick3DObject, NoneType)):
      raise TypeException('parentItem', value, QQuick3DObject, NoneType)
    #  writes the data member QQuick3DObject *
    #      QQuick3DObjectPrivate::parentItem
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate10parentItem',
        self._addressOf(value),
    )

  @childItems.SET
  def _setChildItems(self, value: QList[QQuick3DObject]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DObject *>
    QQuick3DObjectPrivate::childItems'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DObject](value)
    if not isinstance(value, QList[QQuick3DObject]):
      raise TypeException('childItems', value, QList[QQuick3DObject])
    #  writes the data member QList<QQuick3DObject *>
    #      QQuick3DObjectPrivate::childItems
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate10childItems',
        self._valueOf(value),
    )

  @subFocusItem.SET
  def _setSubFocusItem(self, value: QQuick3DObject) -> None:
    """
    Writes Qt's data member 'QQuick3DObject *
    QQuick3DObjectPrivate::subFocusItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuick3DObject, NoneType)):
      raise TypeException('subFocusItem', value, QQuick3DObject, NoneType)
    #  writes the data member QQuick3DObject *
    #      QQuick3DObjectPrivate::subFocusItem
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate12subFocusItem',
        self._addressOf(value),
    )

  @spatialNode.SET
  def _setSpatialNode(self, value: QSSGRenderGraphObject) -> None:
    """
    Writes Qt's data member 'QSSGRenderGraphObject *
    QQuick3DObjectPrivate::spatialNode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderGraphObject, NoneType)):
      raise TypeException(
          'spatialNode', value, QSSGRenderGraphObject, NoneType)
    #  writes the data member QSSGRenderGraphObject *
    #      QQuick3DObjectPrivate::spatialNode
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate11spatialNode',
        self._addressOf(value),
    )

  @type.SET
  def _setType(self, value: QSSGRenderGraphObject.Type) -> None:
    """
    Writes Qt's data member 'QQuick3DObjectPrivate::Type
    QQuick3DObjectPrivate::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderGraphObject.Type):
      raise TypeException('type', value, QSSGRenderGraphObject.Type)
    #  writes the data member Type QQuick3DObjectPrivate::type
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate4type', value.value,
    )

  @flags.SET
  def _setFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'QQuick3DObjectPrivate::FlagsT
    QQuick3DObjectPrivate::flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flags', value, int)
    #  writes the data member FlagsT QQuick3DObjectPrivate::flags
    self.uglySide.call('ritual_set_21QQuick3DObjectPrivate5flags', value)

  @secondaryUpdateRequested.SET
  def _setSecondaryUpdateRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DObjectPrivate::secondaryUpdateRequested'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('secondaryUpdateRequested', value, bool)
    #  writes the data member bool
    #      QQuick3DObjectPrivate::secondaryUpdateRequested
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate24secondaryUpdateRequested',
        value,
    )

  @componentComplete.SET
  def _setComponentComplete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DObjectPrivate::componentComplete'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('componentComplete', value, bool)
    #  writes the data member bool QQuick3DObjectPrivate::componentComplete
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate17componentComplete', value,
    )

  @preSyncNeeded.SET
  def _setPreSyncNeeded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DObjectPrivate::preSyncNeeded'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('preSyncNeeded', value, bool)
    #  writes the data member bool QQuick3DObjectPrivate::preSyncNeeded
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate13preSyncNeeded', value,
    )

  @culled.SET
  def _setCulled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DObjectPrivate::culled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('culled', value, bool)
    #  writes the data member bool QQuick3DObjectPrivate::culled
    self.uglySide.call('ritual_set_21QQuick3DObjectPrivate6culled', value)

  @sharedResource.SET
  def _setSharedResource(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DObjectPrivate::sharedResource'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sharedResource', value, bool)
    #  writes the data member bool QQuick3DObjectPrivate::sharedResource
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate14sharedResource', value,
    )

  @contentItem2d.SET
  def _setContentItem2d(self, value: QQuick3DItem2D) -> None:
    """
    Writes Qt's data member 'QQuick3DItem2D *
    QQuick3DObjectPrivate::contentItem2d'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DItem2D
    if not isinstance(value, (QQuick3DItem2D, NoneType)):
      raise TypeException('contentItem2d', value, QQuick3DItem2D, NoneType)
    #  writes the data member QQuick3DItem2D *
    #      QQuick3DObjectPrivate::contentItem2d
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate13contentItem2d',
        self._addressOf(value),
    )

  @profilingId.SET
  def _setProfilingId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DObjectPrivate::profilingId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('profilingId', value, int)
    #  writes the data member int QQuick3DObjectPrivate::profilingId
    self.uglySide.call(
        'ritual_set_21QQuick3DObjectPrivate11profilingId', value,
    )

  @overload(str)
  def setState(self, state: str) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::setState(const QString &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#setState

    Parameters
    ----------

    state : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuick3DObjectPrivate::setState(const QString &a0)
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate8setStateERK7QString', state,
    )

  @overload(bool)
  def setCulled(self, cull: bool) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::setCulled(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#setCulled

    Parameters
    ----------

    cull : bool
      Passed on as it is.
    """
    #  void QQuick3DObjectPrivate::setCulled(bool a0)
    self.uglySide.call('ritual_ZN21QQuick3DObjectPrivate9setCulledEb', cull)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRenderGraphObject.Type, int)
  def __init__(self, t: QSSGRenderGraphObject.Type, f: int) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DObjectPrivate::QQuick3DObjectPrivate(Type t, FlagsT f)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#QQuick3DObjectPrivate

    Parameters
    ----------

    t : QSSGRenderGraphObject.Type
      Passed on as its number.

    f : int
      Passed on as it is.
    """
    #  QQuick3DObjectPrivate::QQuick3DObjectPrivate(Type t, FlagsT f)
    self._noteCreation(QQuick3DObjectPrivate, lambda: Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivateC1EN21QSSGRenderGraphObject4TypeEj',
        t.value, f,
    ))

  @overload(QSSGRenderGraphObject.Type, Flags)
  def __init__(self, t: QSSGRenderGraphObject.Type, f: Flags) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DObjectPrivate::QQuick3DObjectPrivate(Type t, Flags f)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#QQuick3DObjectPrivate

    Parameters
    ----------

    t : QSSGRenderGraphObject.Type
      Passed on as its number.

    f : Flags
      Passed on as its number.
    """
    #  QQuick3DObjectPrivate::QQuick3DObjectPrivate(Type t, Flags f)
    self._noteCreation(QQuick3DObjectPrivate, lambda: Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivateC1EN21QSSGRenderGraphObject4TypeEN'
        'S_5FlagsE',
        t.value, f.value,
    ))

  @overload(QSSGRenderGraphObject.Type)
  def __init__(self, t: QSSGRenderGraphObject.Type) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DObjectPrivate::QQuick3DObjectPrivate(Type t)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#QQuick3DObjectPrivate

    Parameters
    ----------

    t : QSSGRenderGraphObject.Type
      Passed on as its number.
    """
    #  QQuick3DObjectPrivate::QQuick3DObjectPrivate(Type t)
    self._noteCreation(QQuick3DObjectPrivate, lambda: Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivateC1EN21QSSGRenderGraphObject4TypeE',
        t.value,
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

  def q_func(self) -> Optional[QQuick3DObject]:
    """
    Calls Qt's 'QQuick3DObject *QQuick3DObjectPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobjectprivate.html#q_func

    Returns
    -------

    Optional[QQuick3DObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DObject *QQuick3DObjectPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QQuick3DObjectPrivate6q_funcEv')
    return QQuick3DObject._cuteAt(address)

  @overload(QQuick3DObject)
  @overload(NoneType)
  def init(self, parent: Optional[QQuick3DObject]) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::init(QQuick3DObject *parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobjectprivate.html#init

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DObjectPrivate::init(QQuick3DObject *parent)
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate4initEP14QQuick3DObject',
        self._addressOf(parent),
    )

  @overload(QObject)
  @overload(NoneType)
  def _q_resourceObjectDeleted(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::_q_resourceObjectDeleted(QObject
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DObjectPrivate::_q_resourceObjectDeleted(QObject *a0)
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate24_q_resourceObjectDeletedEP7QObje'
        'ct',
        self._addressOf(object, 'QObject'),
    )

  def _q_cleanupContentItem2D(self) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::_q_cleanupContentItem2D()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#_q_cleanupContentItem2D
    """
    #  void QQuick3DObjectPrivate::_q_cleanupContentItem2D()
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate23_q_cleanupContentItem2DEv',
    )

  @overload(WAIT['QV4.ExecutionEngine'])
  @overload(NoneType)
  def _q_createJSWrapper(self, engine: Optional[QV4.ExecutionEngine]) -> int:
    """
    Calls Qt's 'quint64
    QQuick3DObjectPrivate::_q_createJSWrapper(QQmlV4ExecutionEnginePtr
    engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#_q_createJSWrapper

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  quint64
    #      QQuick3DObjectPrivate::_q_createJSWrapper(QQmlV4ExecutionEnginePtr
    #      engine)
    return self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate18_q_createJSWrapperEPN3QV415Execu'
        'tionEngineE',
        self._addressOf(engine),
    )

  @overload(QQuick3DObjectChangeListener, ChangeTypes)
  @overload(NoneType, ChangeTypes)
  def addItemChangeListener(
      self,
      listener: Optional[QQuick3DObjectChangeListener],
      types: ChangeTypes,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DObjectPrivate::addItemChangeListener(QQuick3DObjectChangeListener
    *listener, ChangeTypes types)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#addItemChangeListener

    Parameters
    ----------

    listener : Optional[QQuick3DObjectChangeListener]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    types : ChangeTypes
      Passed on as its number.
    """
    #  void QQuick3DObjectPrivate::addItemChangeListener(
    #      QQuick3DObjectChangeListener *listener, ChangeTypes types)
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate21addItemChangeListenerEP28QQuick3'
        'DObjectChangeListener6QFlagsINS_10ChangeTypeEE',
        self._addressOf(listener), types.value,
    )

  @overload(QQuick3DObjectChangeListener, ChangeTypes)
  @overload(NoneType, ChangeTypes)
  def updateOrAddItemChangeListener(
      self,
      listener: Optional[QQuick3DObjectChangeListener],
      types: ChangeTypes,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::updateOrAddItemChangeListener(
    QQuick3DObjectChangeListener *listener, ChangeTypes types)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html

    Parameters
    ----------

    listener : Optional[QQuick3DObjectChangeListener]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    types : ChangeTypes
      Passed on as its number.
    """
    #  void QQuick3DObjectPrivate::updateOrAddItemChangeListener(
    #      QQuick3DObjectChangeListener *listener, ChangeTypes types)
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate29updateOrAddItemChangeListenerEP2'
        '8QQuick3DObjectChangeListener6QFlagsINS_10ChangeTypeEE',
        self._addressOf(listener), types.value,
    )

  @overload(QQuick3DObjectChangeListener, ChangeTypes)
  @overload(NoneType, ChangeTypes)
  def removeItemChangeListener(
      self,
      listener: Optional[QQuick3DObjectChangeListener],
      types: ChangeTypes,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::removeItemChangeListener(
    QQuick3DObjectChangeListener *a0, ChangeTypes types)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html

    Parameters
    ----------

    listener : Optional[QQuick3DObjectChangeListener]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    types : ChangeTypes
      Passed on as its number.
    """
    #  void QQuick3DObjectPrivate::removeItemChangeListener(
    #      QQuick3DObjectChangeListener *a0, ChangeTypes types)
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate24removeItemChangeListenerEP28QQui'
        'ck3DObjectChangeListener6QFlagsINS_10ChangeTypeEE',
        self._addressOf(listener), types.value,
    )

  def _states(self) -> Optional[QQuickStateGroup]:
    """
    Calls Qt's 'QQuickStateGroup *QQuick3DObjectPrivate::_states()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobjectprivate.html#_states

    Returns
    -------

    Optional[QQuickStateGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickStateGroup *QQuick3DObjectPrivate::_states()
    address = self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate7_statesEv',
    )
    from ..QtQuick import QQuickStateGroup
    return QQuickStateGroup._cuteAt(address)

  @overload(DirtyType)
  def dirty(self, type: DirtyType) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::dirty(DirtyType a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobjectprivate.html#dirty

    Parameters
    ----------

    type : DirtyType
      Passed on as its number.
    """
    #  void QQuick3DObjectPrivate::dirty(DirtyType a0)
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate5dirtyENS_9DirtyTypeE', type.value,
    )

  def addToDirtyList(self) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::addToDirtyList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#addToDirtyList
    """
    #  void QQuick3DObjectPrivate::addToDirtyList()
    self.uglySide.call('ritual_ZN21QQuick3DObjectPrivate14addToDirtyListEv')

  def removeFromDirtyList(self) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::removeFromDirtyList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#removeFromDirtyList
    """
    #  void QQuick3DObjectPrivate::removeFromDirtyList()
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate19removeFromDirtyListEv',
    )

  @overload(Flags)
  def hasFlag(self, flag: Flags) -> bool:
    """
    Calls Qt's 'bool QQuick3DObjectPrivate::hasFlag(Flags flag)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dobjectprivate.html#hasFlag

    Parameters
    ----------

    flag : Flags
      Passed on as its number.
    """
    #  bool QQuick3DObjectPrivate::hasFlag(Flags flag)
    return self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate7hasFlagENS_5FlagsE', flag.value,
    )

  @overload(QQuick3DObject)
  @overload(NoneType)
  def addChild(self, child: Optional[QQuick3DObject]) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::addChild(QQuick3DObject *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#addChild

    Parameters
    ----------

    child : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DObjectPrivate::addChild(QQuick3DObject *a0)
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate8addChildEP14QQuick3DObject',
        self._addressOf(child),
    )

  @overload(QQuick3DObject)
  @overload(NoneType)
  def removeChild(self, child: Optional[QQuick3DObject]) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::removeChild(QQuick3DObject *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#removeChild

    Parameters
    ----------

    child : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DObjectPrivate::removeChild(QQuick3DObject *a0)
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate11removeChildEP14QQuick3DObject',
        self._addressOf(child),
    )

  def siblingOrderChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::siblingOrderChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#siblingOrderChanged
    """
    #  void QQuick3DObjectPrivate::siblingOrderChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate19siblingOrderChangedEv',
    )

  @overload(QQuick3DSceneManager)
  def refSceneManager(self, c: QQuick3DSceneManager) -> None:
    """
    Calls Qt's 'void
    QQuick3DObjectPrivate::refSceneManager(QQuick3DSceneManager &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#refSceneManager

    Parameters
    ----------

    c : QQuick3DSceneManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuick3DObjectPrivate::refSceneManager(QQuick3DSceneManager &a0)
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate15refSceneManagerER20QQuick3DScene'
        'Manager',
        self._addressOf(c),
    )

  @staticmethod
  @overload(QQuick3DObject, QQuick3DSceneManager)
  @overload(NoneType, QQuick3DSceneManager)
  def refSceneManager(
      obj: Optional[QQuick3DObject],
      mgr: QQuick3DSceneManager,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::refSceneManager(QQuick3DObject
    *obj, QQuick3DSceneManager &mgr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#refSceneManager

    Parameters
    ----------

    obj : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mgr : QQuick3DSceneManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuick3DObjectPrivate::refSceneManager(QQuick3DObject *obj,
    #      QQuick3DSceneManager &mgr)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate15refSceneManagerEP14QQuick3DObjec'
        'tR20QQuick3DSceneManager',
        CuteMixin._addressOf(obj), CuteMixin._addressOf(mgr),
    )

  @overload(QQuick3DObject, QQuick3DSceneManager)
  @overload(NoneType, QQuick3DSceneManager)
  def refSceneManager(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DObjectPrivate.refSceneManager(...)', which calls Qt's 'static
    void QQuick3DObjectPrivate::refSceneManager(QQuick3DObject *obj,
    QQuick3DSceneManager &mgr)'.
    """
    return QQuick3DObjectPrivate.refSceneManager(*args, **kwargs)

  @overload()
  def derefSceneManager(self) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::derefSceneManager()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#derefSceneManager
    """
    #  void QQuick3DObjectPrivate::derefSceneManager()
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate17derefSceneManagerEv',
    )

  @staticmethod
  @overload(QQuick3DObject)
  @overload(NoneType)
  def derefSceneManager(obj: Optional[QQuick3DObject]) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::derefSceneManager(QQuick3DObject
    *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#derefSceneManager

    Parameters
    ----------

    obj : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DObjectPrivate::derefSceneManager(QQuick3DObject *obj)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DObjectPrivate17derefSceneManagerEP14QQuick3DObj'
        'ect',
        CuteMixin._addressOf(obj),
    )

  @overload(QQuick3DObject)
  @overload(NoneType)
  def derefSceneManager(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuick3DObjectPrivate.derefSceneManager(...)', which calls Qt's 'static
    void QQuick3DObjectPrivate::derefSceneManager(QQuick3DObject *obj)'.
    """
    return QQuick3DObjectPrivate.derefSceneManager(*args, **kwargs)

  @overload(QQuick3DObject, bool)
  @overload(NoneType, bool)
  def updateSubFocusItem(
      self,
      scope: Optional[QQuick3DObject],
      focus: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::updateSubFocusItem(QQuick3DObject
    *scope, bool focus)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#updateSubFocusItem

    Parameters
    ----------

    scope : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    focus : bool
      Passed on as it is.
    """
    #  void QQuick3DObjectPrivate::updateSubFocusItem(QQuick3DObject *scope,
    #      bool focus)
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate18updateSubFocusItemEP14QQuick3DOb'
        'jectb',
        self._addressOf(scope), focus,
    )

  @overload(QQuick3DObject.ItemChange, QQuick3DObject.ItemChangeData)
  def itemChange(
      self,
      change: QQuick3DObject.ItemChange,
      data: QQuick3DObject.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DObjectPrivate::itemChange(QQuick3DObject::ItemChange a0, const
    QQuick3DObject::ItemChangeData &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#itemChange

    Parameters
    ----------

    change : QQuick3DObject.ItemChange
      Passed on as its number.

    data : QQuick3DObject.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuick3DObject::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuick3DObjectPrivate::itemChange(QQuick3DObject::ItemChange a0,
    #      const QQuick3DObject::ItemChangeData &a1)
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate10itemChangeEN14QQuick3DObject10It'
        'emChangeERKNS0_14ItemChangeDataE',
        change.value, self._valueOf(data),
    )

  def updatePolish(self) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::updatePolish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#updatePolish
    """
    #  void QQuick3DObjectPrivate::updatePolish()
    ritual = 'ritual_ZN21QQuick3DObjectPrivate12updatePolishEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuick3DObjectPrivate12updatePolishEv'
    self.uglySide.call(ritual)

  def requestSecondaryUpdate(self) -> None:
    """
    Calls Qt's 'void QQuick3DObjectPrivate::requestSecondaryUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dobjectprivate.html#requestSecondaryUpdate
    """
    #  void QQuick3DObjectPrivate::requestSecondaryUpdate()
    self.uglySide.call(
        'ritual_ZN21QQuick3DObjectPrivate22requestSecondaryUpdateEv',
    )

  @staticmethod
  def attachWatcher(*__, **_) -> Never:
    """
    Qt's 'QQuick3DObjectPrivate::attachWatcher': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QQuick3DObjectPrivate.attachWatcher' has no cute function yet. "
        "Qt's 'QQuick3DObjectPrivate::attachWatcher': a template: a pattern "
        "and no single function.")

  @staticmethod
  def attachWatcherPriv(*__, **_) -> Never:
    """
    Qt's 'QQuick3DObjectPrivate::attachWatcherPriv': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'QQuick3DObjectPrivate.attachWatcherPriv' has no cute function "
        "yet. Qt's 'QQuick3DObjectPrivate::attachWatcherPriv': a template: "
        "a pattern and no single function.")

  @staticmethod
  def data(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject> QQuick3DObjectPrivate::data()': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DObjectPrivate.data' has no cute function yet. Qt's "
        "'QQmlListProperty<QObject> QQuick3DObjectPrivate::data()': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def resources(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject> QQuick3DObjectPrivate::resources()':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DObjectPrivate.resources' has no cute function yet. Qt's "
        "'QQmlListProperty<QObject> QQuick3DObjectPrivate::resources()': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def states(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickState> QQuick3DObjectPrivate::states()':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DObjectPrivate.states' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuickState> QQuick3DObjectPrivate::states()': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def transitions(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickTransition>
    QQuick3DObjectPrivate::transitions()': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QQuick3DObjectPrivate.transitions' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuickTransition> "
        "QQuick3DObjectPrivate::transitions()': gives a type Python has no "
        "way to take yet.")
