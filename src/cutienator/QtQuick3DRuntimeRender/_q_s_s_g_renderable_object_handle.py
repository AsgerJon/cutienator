"""
QSSGRenderableObjectHandle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderableObjectHandle to be private: it declares the class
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
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtQuick3DUtils import QSSGRenderFlag
  from . import QSSGRenderableObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderFlag = WAIT['QSSGRenderFlag']
  QSSGRenderableObject = WAIT['QSSGRenderableObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderableObjectHandle(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderableObjectHandle: a plain Python object
  standing in front of one C++ QSSGRenderableObjectHandle.

  C++ hands a QSSGRenderableObjectHandle around as a copy, so every C++
  QSSGRenderableObjectHandle behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGRenderableObjectHandle yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QSSGRenderableObjectHandle that Python can read are attributes, 3 in all:
  'obj', 'cameraDistanceSq', 'tag'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderableObjectHandle::~QSSGRenderableObjectHandle()': the
    destructor: Python removes its C++ QSSGRenderableObjectHandle by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRenderableObjectHandle is created at the first use, not by
    'QSSGRenderableObjectHandle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderableObjectHandle back gives a copy the
    ritual made for Python, in a new cute QSSGRenderableObjectHandle.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderableObjectHandle'

  #  Qt's '~QSSGRenderableObjectHandle()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGRenderableObjectHandle behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QSSGRenderableObjectHandleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderableObjectHandle, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  obj = Field()
  cameraDistanceSq = Field()
  tag = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @obj.GET
  def _getObj(self) -> Optional[QSSGRenderableObject]:
    """
    Reads Qt's data member 'QSSGRenderableObject *
    QSSGRenderableObjectHandle::obj'.
    """
    #  reads the data member QSSGRenderableObject *
    #      QSSGRenderableObjectHandle::obj
    address = self.uglySide.call(
        'ritual_get_26QSSGRenderableObjectHandle3obj',
    )
    from . import QSSGRenderableObject
    return QSSGRenderableObject._cuteAt(address)

  @cameraDistanceSq.GET
  def _getCameraDistanceSq(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderableObjectHandle::cameraDistanceSq'.
    """
    #  reads the data member float
    #      QSSGRenderableObjectHandle::cameraDistanceSq
    return self.uglySide.call(
        'ritual_get_26QSSGRenderableObjectHandle16cameraDistanceSq',
    )

  @tag.GET
  def _getTag(self) -> QSSGRenderFlag:
    """
    Reads Qt's data member 'QSSGRenderNodeTag
    QSSGRenderableObjectHandle::tag' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRenderableObjectHandle. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderNodeTag
    #      QSSGRenderableObjectHandle::tag
    address = self.uglySide.call(
        'ritual_get_26QSSGRenderableObjectHandle3tag',
    )
    from ..QtQuick3DUtils import QSSGRenderFlag
    return QSSGRenderFlag._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @obj.SET
  def _setObj(self, value: QSSGRenderableObject) -> None:
    """
    Writes Qt's data member 'QSSGRenderableObject *
    QSSGRenderableObjectHandle::obj'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderableObject
    if not isinstance(value, (QSSGRenderableObject, NoneType)):
      raise TypeException('obj', value, QSSGRenderableObject, NoneType)
    #  writes the data member QSSGRenderableObject *
    #      QSSGRenderableObjectHandle::obj
    self.uglySide.call(
        'ritual_set_26QSSGRenderableObjectHandle3obj',
        self._addressOf(value),
    )

  @cameraDistanceSq.SET
  def _setCameraDistanceSq(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderableObjectHandle::cameraDistanceSq'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('cameraDistanceSq', value, int, float)
    #  writes the data member float
    #      QSSGRenderableObjectHandle::cameraDistanceSq
    self.uglySide.call(
        'ritual_set_26QSSGRenderableObjectHandle16cameraDistanceSq', value,
    )

  @tag.SET
  def _setTag(self, value: QSSGRenderFlag) -> None:
    """
    Writes Qt's data member 'QSSGRenderNodeTag
    QSSGRenderableObjectHandle::tag'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGRenderFlag
    if not isinstance(value, QSSGRenderFlag):
      raise TypeException('tag', value, QSSGRenderFlag)
    #  writes the data member QSSGRenderNodeTag
    #      QSSGRenderableObjectHandle::tag
    self.uglySide.call(
        'ritual_set_26QSSGRenderableObjectHandle3tag', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderableObjectHandle:
    """
    Gives a new QSSGRenderableObjectHandle made by Qt's copy constructor: a
    C++ QSSGRenderableObjectHandle of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGRenderableObjectHandle(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderableObjectHandle:
    """As '__copy__': C++ copies a QSSGRenderableObjectHandle whole."""
    return QSSGRenderableObjectHandle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderableObjectHandle::QSSGRenderableObjectHandle()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderableobjecthandle.html
    """
    #  QSSGRenderableObjectHandle::QSSGRenderableObjectHandle()
    self._noteCreation(QSSGRenderableObjectHandle, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGRenderableObjectHandleC1Ev',
    ))

  @overload(QSSGRenderableObject, float, QSSGRenderFlag)
  @overload(NoneType, float, QSSGRenderFlag)
  def __init__(
      self,
      o: Optional[QSSGRenderableObject],
      camDistSq: float,
      tag: QSSGRenderFlag,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderableObjectHandle::QSSGRenderableObjectHandle(
    QSSGRenderableObject *o, float camDistSq, QSSGRenderNodeTag tag)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderableobjecthandle.html

    Parameters
    ----------

    o : Optional[QSSGRenderableObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    camDistSq : float
      Passed on as it is.

    tag : QSSGRenderFlag
      Passed on as a value: Qt reads the C++ QSSGRenderFlag, which stays
      Python's own.
    """
    #  QSSGRenderableObjectHandle::QSSGRenderableObjectHandle(
    #      QSSGRenderableObject *o, float camDistSq, QSSGRenderNodeTag tag)
    self._noteCreation(QSSGRenderableObjectHandle, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGRenderableObjectHandleC1EP20QSSGRenderableObjectf14'
        'QSSGRenderFlag',
        self._addressOf(o), camDistSq, self._valueOf(tag),
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRenderableObjectHandle) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderableObjectHandle::QSSGRenderableObjectHandle(const
    QSSGRenderableObjectHandle &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderableobjecthandle.html

    Parameters
    ----------

    other : QSSGRenderableObjectHandle
      Passed on as a value: Qt reads the C++ QSSGRenderableObjectHandle,
      which stays Python's own.
    """
    #  QSSGRenderableObjectHandle::QSSGRenderableObjectHandle(const
    #      QSSGRenderableObjectHandle &other)
    self._noteCreation(QSSGRenderableObjectHandle, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGRenderableObjectHandleC1ERKS_',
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


#  Qt's 'QList<QSSGRenderableObjectHandle>': the list of
#  QSSGRenderableObjectHandle, which 'QList[QSSGRenderableObjectHandle]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QSSGRenderableObjectHandle. Qt has a name of its own for it.
QSSGRenderableObjectList = QList.createSpecialization(
    QSSGRenderableObjectHandle, 'value',
    name='QSSGRenderableObjectList',
    make='ritual_list_make_QSSGRenderableObjectHandle',
    add='ritual_list_add_QSSGRenderableObjectHandle',
    size='ritual_list_size_QSSGRenderableObjectHandle',
    at='ritual_list_at_QSSGRenderableObjectHandle',
    drop='ritual_list_drop_QSSGRenderableObjectHandle',
)
