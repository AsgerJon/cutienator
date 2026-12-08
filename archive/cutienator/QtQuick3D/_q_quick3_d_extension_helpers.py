"""
QQuick3DExtensionHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/ssg/qquick3dextensionhelpers.h, Qt 6.12.0.
#  Changes made here are lost, save 'isNull', written by hand on 2026-12-06
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGCameraId, QSSGExtensionId, QSSGNodeId
from ..QtQuick3DUtils import QSSGResourceId
from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Union

  from . import QQuick3DObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DObject = WAIT['QQuick3DObject']


class QQuick3DExtensionHelpers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DExtensionHelpers: a plain Python object
  standing in front of one C++ QQuick3DExtensionHelpers.

  C++ hands a QQuick3DExtensionHelpers around as a copy, so every C++
  QQuick3DExtensionHelpers behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuick3DExtensionHelpers that has a ritual and that
  Python can call so far, 6 names in all: 'getNodeId', 'getResourceId',
  'getCameraId', 'getExtensionId', 'getNodeIdType', 'isNull'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DExtensionHelpers::~QQuick3DExtensionHelpers()': the
    destructor: Python removes its C++ QQuick3DExtensionHelpers by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuick3DExtensionHelpers is created at the first use, not by
    'QQuick3DExtensionHelpers(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DExtensionHelpers back gives a copy the ritual
    made for Python, in a new cute QQuick3DExtensionHelpers.
  - Qt's template taking its type from an argument, 'isNull', is written by
    hand, on the rituals of the template for Qt's four enums of ids,
    QSSGNodeId, QSSGResourceId, QSSGCameraId and QSSGExtensionId: the type
    is that of the id given, as 'isNull(QSSGNodeId.Invalid)'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuick3DObject)
  def getNodeId(node: QQuick3DObject) -> QSSGNodeId:
    """
    Calls Qt's 'QSSGNodeId QQuick3DExtensionHelpers::getNodeId(const
    QQuick3DObject &node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dextensionhelpers.html#getNodeId

    Parameters
    ----------

    node : QQuick3DObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QSSGNodeId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSSGNodeId(number)'
      gives.
    """
    #  QSSGNodeId QQuick3DExtensionHelpers::getNodeId(const QQuick3DObject
    #      &node)
    return QSSGNodeId(Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN24QQuick3DExtensionHelpers9getNodeIdERK14QQuick3DObject',
        CuteMixin._addressOf(node),
    ))

  @staticmethod
  @overload(QQuick3DObject)
  def getResourceId(resource: QQuick3DObject) -> QSSGResourceId:
    """
    Calls Qt's 'QSSGResourceId QQuick3DExtensionHelpers::getResourceId(const
    QQuick3DObject &resource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dextensionhelpers.html#getResourceId

    Parameters
    ----------

    resource : QQuick3DObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QSSGResourceId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSSGResourceId(number)'
      gives.
    """
    #  QSSGResourceId QQuick3DExtensionHelpers::getResourceId(const
    #      QQuick3DObject &resource)
    return QSSGResourceId(Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN24QQuick3DExtensionHelpers13getResourceIdERK14QQuick3DObj'
        'ect',
        CuteMixin._addressOf(resource),
    ))

  @staticmethod
  @overload(QQuick3DObject)
  def getCameraId(camera: QQuick3DObject) -> QSSGCameraId:
    """
    Calls Qt's 'QSSGCameraId QQuick3DExtensionHelpers::getCameraId(const
    QQuick3DObject &camera)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dextensionhelpers.html#getCameraId

    Parameters
    ----------

    camera : QQuick3DObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QSSGCameraId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSSGCameraId(number)'
      gives.
    """
    #  QSSGCameraId QQuick3DExtensionHelpers::getCameraId(const
    #      QQuick3DObject &camera)
    return QSSGCameraId(Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN24QQuick3DExtensionHelpers11getCameraIdERK14QQuick3DObjec'
        't',
        CuteMixin._addressOf(camera),
    ))

  @staticmethod
  @overload(QQuick3DObject)
  def getExtensionId(extension: QQuick3DObject) -> QSSGExtensionId:
    """
    Calls Qt's 'QSSGExtensionId
    QQuick3DExtensionHelpers::getExtensionId(const QQuick3DObject
    &extension)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dextensionhelpers.html#getExtensionId

    Parameters
    ----------

    extension : QQuick3DObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QSSGExtensionId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSSGExtensionId(number)'
      gives.
    """
    #  QSSGExtensionId QQuick3DExtensionHelpers::getExtensionId(const
    #      QQuick3DObject &extension)
    return QSSGExtensionId(Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN24QQuick3DExtensionHelpers14getExtensionIdERK14QQuick3DOb'
        'ject',
        CuteMixin._addressOf(extension),
    ))

  @staticmethod
  @overload(QSSGNodeId)
  def getNodeIdType(nodeId: QSSGNodeId) -> QSSGRenderGraphObject.Type:
    """
    Calls Qt's 'QSSGRenderGraphObject::Type
    QQuick3DExtensionHelpers::getNodeIdType(QSSGNodeId nodeId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dextensionhelpers.html#getNodeIdType

    Parameters
    ----------

    nodeId : QSSGNodeId
      Passed on as its number.

    Returns
    -------

    QSSGRenderGraphObject.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderGraphObject.Type(number)' gives.
    """
    #  QSSGRenderGraphObject::Type
    #      QQuick3DExtensionHelpers::getNodeIdType(QSSGNodeId nodeId)
    return QSSGRenderGraphObject.Type(Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN24QQuick3DExtensionHelpers13getNodeIdTypeE10QSSGNodeId',
        nodeId.value,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DExtensionHelpers'

  #  Qt's '~QQuick3DExtensionHelpers()'. Naming it makes this a value class:
  #  Python owns every C++ QQuick3DExtensionHelpers behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QQuick3DExtensionHelpersD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DExtensionHelpers:
    """
    Gives a new QQuick3DExtensionHelpers made by Qt's copy constructor: a C++
    QQuick3DExtensionHelpers of its own, which Python owns, holding what this
    one holds.
    """
    return QQuick3DExtensionHelpers(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DExtensionHelpers:
    """As '__copy__': C++ copies a QQuick3DExtensionHelpers whole."""
    return QQuick3DExtensionHelpers(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DExtensionHelpers::QQuick3DExtensionHelpers()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dextensionhelpers.html
    """
    #  QQuick3DExtensionHelpers::QQuick3DExtensionHelpers()
    self._noteCreation(QQuick3DExtensionHelpers, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN24QQuick3DExtensionHelpersC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuick3DExtensionHelpers) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DExtensionHelpers::QQuick3DExtensionHelpers(const
    QQuick3DExtensionHelpers &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dextensionhelpers.html

    Parameters
    ----------

    other : QQuick3DExtensionHelpers
      Passed on as a value: Qt reads the C++ QQuick3DExtensionHelpers, which
      stays Python's own.
    """
    #  QQuick3DExtensionHelpers::QQuick3DExtensionHelpers(const
    #      QQuick3DExtensionHelpers &other)
    self._noteCreation(QQuick3DExtensionHelpers, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN24QQuick3DExtensionHelpersC1ERKS_',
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

  @staticmethod
  @overload(QSSGNodeId)
  @overload(QSSGResourceId)
  @overload(QSSGCameraId)
  @overload(QSSGExtensionId)
  def isNull(
      id: Union[QSSGNodeId, QSSGResourceId, QSSGCameraId, QSSGExtensionId],
  ) -> bool:
    """
    Says whether an id is the one standing for nothing, 'Invalid', as Qt's
    template 'bool QQuick3DExtensionHelpers::isNull<QSSGTypeId>(QSSGTypeId
    id)'. Written by hand, on the rituals of the template for Qt's four
    enums of ids: the type is that of the id given, as C++ takes it from
    the argument.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dextensionhelpers.html#isNull

    Parameters
    ----------

    id : Union[QSSGNodeId, QSSGResourceId, QSSGCameraId, QSSGExtensionId]
      Passed on as its number.

    Raises
    ------

    OverflowError
      The id has a number that the 64 bits of Qt's enums do not hold.
    """
    #  bool QQuick3DExtensionHelpers::isNull<QSSGTypeId>(QSSGTypeId id), the
    #  ritual of the template for the enum the id is of.
    start = 'ritual_ZN24QQuick3DExtensionHelpers6isNull'
    ritualNames = {
        QSSGNodeId: start + 'I10QSSGNodeIdEEbT_',
        QSSGResourceId: start + 'I14QSSGResourceIdEEbT_',
        QSSGCameraId: start + 'I12QSSGCameraIdEEbT_',
        QSSGExtensionId: start + 'I15QSSGExtensionIdEEbT_',
    }
    #  The rituals take the 64 bits of the number as a number with a sign.
    number = id.value
    if not -2 ** 63 <= number <= 2 ** 64 - 1:
      #  Python makes a member of any number; cut to 64 bits, one such as
      #  2 ** 64 would be taken for 'Invalid'.
      infoSpec = """Qt keeps a '%s' in 64 bits, which do not hold the
      number %d."""
      info = infoSpec % (type(id).__name__, number)
      raise OverflowError(' '.join(info.split()))
    if number >= 2 ** 63:
      number -= 2 ** 64
    return Rituals.callFrom('QtQuick3D', ritualNames[type(id)], number)
