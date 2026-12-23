"""
QQuick3DInstancing binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/qquick3dinstancing.h, Qt 6.12.0. Changes made here are lost,
#  save 'instancePosition', 'instanceScale', 'instanceRotation',
#  'instanceColor', 'instanceCustomData', written by hand on 2026-12-18,
#  'updateSpatialNode', written by hand on 2026-12-22, and
#  '__spatial_signal__', written by hand on 2026-12-22, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QByteArray, QMetaObject
  from ..QtGui import QColor, QQuaternion, QVector3D, QVector4D
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QQuaternion = WAIT['QQuaternion']
  QVector3D = WAIT['QVector3D']
  QVector4D = WAIT['QVector4D']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DInstancing(QQuick3DObject):
  """
  The cute side of Qt's QQuick3DInstancing: a plain Python object standing in
  front of one C++ QQuick3DInstancing.

  It is built on the cute 'QQuick3DObject', as Qt's QQuick3DInstancing is
  built on Qt's QQuick3DObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DInstancing that has a ritual and that Python
  can call so far, 29 names in all: 'metaObject', 'tr', 'instanceBuffer',
  'instanceCountOverride', 'hasTransparency', 'depthSortingEnabled',
  'shadowBoundsMinimum', 'shadowBoundsMaximum', 'instancePosition',
  'instanceScale', 'instanceRotation', 'instanceColor', 'instanceCustomData',
  'setInstanceCountOverride', 'setHasTransparency', 'setDepthSortingEnabled',
  'setShadowBoundsMinimum', 'setShadowBoundsMaximum', 'instanceTableChanged',
  'instanceNodeDirty', 'instanceCountOverrideChanged',
  'hasTransparencyChanged', 'depthSortingEnabledChanged',
  'shadowBoundsMinimumChanged', 'shadowBoundsMaximumChanged',
  'getInstanceBuffer', 'markDirty', 'calculateTableEntry',
  'calculateTableEntryFromQuaternion'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DInstancing::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuick3DInstancing::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DInstancing::~QQuick3DInstancing()': the destructor: Python
    never removes a C++ QQuick3DInstancing.

  Written by hand on 2026-12-22, beside those: 'updateSpatialNode', which Qt
  calls for what it draws for the object, and which takes and gives a
  QSSGRenderGraphObject, an eldritch class.

  What has no ritual
  ------------------

  7 of the 40 functions Qt declares: 7 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DInstancing is created by 'QQuick3DInstancing(...)' at
    once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DInstancing.
  - Qt tells when it has removed the C++ QQuick3DInstancing. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - A class of a program built on QQuick3DInstancing writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The classes Qt writes inside QQuick3DInstancing, each a class in here as
  #  in C++.

  class InstanceTableEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DInstancing::InstanceTableEntry: a plain
    Python object standing in front of one C++
    QQuick3DInstancing::InstanceTableEntry.

    C++ hands a QQuick3DInstancing::InstanceTableEntry around as a copy, so
    every C++ QQuick3DInstancing::InstanceTableEntry behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQuick3DInstancing::InstanceTableEntry that has a
    ritual and that Python can call so far, 4 names in all: 'getPosition',
    'getScale', 'getRotation', 'getColor'. It can be made from Python, in 2
    ways; see '__init__'. The data members of Qt's
    QQuick3DInstancing::InstanceTableEntry that Python can read are
    attributes, 5 in all: 'row0', 'row1', 'row2', 'color', 'instanceData';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DInstancing::InstanceTableEntry::~InstanceTableEntry()':
      the destructor: Python removes its C++
      QQuick3DInstancing::InstanceTableEntry by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQuick3DInstancing::InstanceTableEntry is created by
      'QQuick3DInstancing::InstanceTableEntry(...)' at once where it is
      handed a cute object, a list, a map or memory, which Qt reads as it is
      then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DInstancing::InstanceTableEntry back gives a
      copy the ritual made for Python, in a new cute
      QQuick3DInstancing::InstanceTableEntry.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DInstancing::InstanceTableEntry'

    #  Qt's '~QQuick3DInstancing::InstanceTableEntry()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QQuick3DInstancing::InstanceTableEntry behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN18QQuick3DInstancing18InstanceTableEntryD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DInstancing::InstanceTableEntry, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    row0 = Field()
    row1 = Field()
    row2 = Field()
    color = Field()
    instanceData = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @row0.GET
    def _getRow0(self) -> QVector4D:
      """
      Reads Qt's data member 'QVector4D
      QQuick3DInstancing::InstanceTableEntry::row0' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuick3DInstancing::InstanceTableEntry. It keeps this object alive
      while it is held.
      """
      #  reads the data member QVector4D
      #      QQuick3DInstancing::InstanceTableEntry::row0
      address = self.uglySide.call(
          'ritual_get_18QQuick3DInstancing18InstanceTableEntry4row0',
      )
      from ..QtGui import QVector4D
      return QVector4D._cuteInside(address, self)

    @row1.GET
    def _getRow1(self) -> QVector4D:
      """
      Reads Qt's data member 'QVector4D
      QQuick3DInstancing::InstanceTableEntry::row1' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuick3DInstancing::InstanceTableEntry. It keeps this object alive
      while it is held.
      """
      #  reads the data member QVector4D
      #      QQuick3DInstancing::InstanceTableEntry::row1
      address = self.uglySide.call(
          'ritual_get_18QQuick3DInstancing18InstanceTableEntry4row1',
      )
      from ..QtGui import QVector4D
      return QVector4D._cuteInside(address, self)

    @row2.GET
    def _getRow2(self) -> QVector4D:
      """
      Reads Qt's data member 'QVector4D
      QQuick3DInstancing::InstanceTableEntry::row2' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuick3DInstancing::InstanceTableEntry. It keeps this object alive
      while it is held.
      """
      #  reads the data member QVector4D
      #      QQuick3DInstancing::InstanceTableEntry::row2
      address = self.uglySide.call(
          'ritual_get_18QQuick3DInstancing18InstanceTableEntry4row2',
      )
      from ..QtGui import QVector4D
      return QVector4D._cuteInside(address, self)

    @color.GET
    def _getColor(self) -> QVector4D:
      """
      Reads Qt's data member 'QVector4D
      QQuick3DInstancing::InstanceTableEntry::color' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuick3DInstancing::InstanceTableEntry. It keeps this object alive
      while it is held.
      """
      #  reads the data member QVector4D
      #      QQuick3DInstancing::InstanceTableEntry::color
      address = self.uglySide.call(
          'ritual_get_18QQuick3DInstancing18InstanceTableEntry5color',
      )
      from ..QtGui import QVector4D
      return QVector4D._cuteInside(address, self)

    @instanceData.GET
    def _getInstanceData(self) -> QVector4D:
      """
      Reads Qt's data member 'QVector4D
      QQuick3DInstancing::InstanceTableEntry::instanceData' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuick3DInstancing::InstanceTableEntry. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector4D
      #      QQuick3DInstancing::InstanceTableEntry::instanceData
      address = self.uglySide.call(
          'ritual_get_18QQuick3DInstancing18InstanceTableEntry12instanceDat'
          'a',
      )
      from ..QtGui import QVector4D
      return QVector4D._cuteInside(address, self)

    def getPosition(self) -> QVector3D:
      """
      Calls Qt's 'QVector3D
      QQuick3DInstancing::InstanceTableEntry::getPosition() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dinstancing-instancetableentry.html

      Returns
      -------

      QVector3D
        A new cute QVector3D around the copy Qt gave back. Python owns it.
      """
      #  QVector3D QQuick3DInstancing::InstanceTableEntry::getPosition()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK18QQuick3DInstancing18InstanceTableEntry11getPositionE'
          'v',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteOwning(address)

    def getScale(self) -> QVector3D:
      """
      Calls Qt's 'QVector3D
      QQuick3DInstancing::InstanceTableEntry::getScale() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dinstancing-instancetableentry.html

      Returns
      -------

      QVector3D
        A new cute QVector3D around the copy Qt gave back. Python owns it.
      """
      #  QVector3D QQuick3DInstancing::InstanceTableEntry::getScale() const
      address = self.uglySide.call(
          'ritual_ZNK18QQuick3DInstancing18InstanceTableEntry8getScaleEv',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteOwning(address)

    def getRotation(self) -> QQuaternion:
      """
      Calls Qt's 'QQuaternion
      QQuick3DInstancing::InstanceTableEntry::getRotation() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dinstancing-instancetableentry.html

      Returns
      -------

      QQuaternion
        A new cute QQuaternion around the copy Qt gave back. Python owns it.
      """
      #  QQuaternion QQuick3DInstancing::InstanceTableEntry::getRotation()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK18QQuick3DInstancing18InstanceTableEntry11getRotationE'
          'v',
      )
      from ..QtGui import QQuaternion
      return QQuaternion._cuteOwning(address)

    def getColor(self) -> QColor:
      """
      Calls Qt's 'QColor QQuick3DInstancing::InstanceTableEntry::getColor()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dinstancing-instancetableentry.html

      Returns
      -------

      QColor
        A new cute QColor around the copy Qt gave back. Python owns it.
      """
      #  QColor QQuick3DInstancing::InstanceTableEntry::getColor() const
      address = self.uglySide.call(
          'ritual_ZNK18QQuick3DInstancing18InstanceTableEntry8getColorEv',
      )
      from ..QtGui import QColor
      return QColor._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @row0.SET
    def _setRow0(self, value: QVector4D) -> None:
      """
      Writes Qt's data member 'QVector4D
      QQuick3DInstancing::InstanceTableEntry::row0'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector4D
      if not isinstance(value, QVector4D):
        raise TypeException('row0', value, QVector4D)
      #  writes the data member QVector4D
      #      QQuick3DInstancing::InstanceTableEntry::row0
      self.uglySide.call(
          'ritual_set_18QQuick3DInstancing18InstanceTableEntry4row0',
          self._valueOf(value),
      )

    @row1.SET
    def _setRow1(self, value: QVector4D) -> None:
      """
      Writes Qt's data member 'QVector4D
      QQuick3DInstancing::InstanceTableEntry::row1'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector4D
      if not isinstance(value, QVector4D):
        raise TypeException('row1', value, QVector4D)
      #  writes the data member QVector4D
      #      QQuick3DInstancing::InstanceTableEntry::row1
      self.uglySide.call(
          'ritual_set_18QQuick3DInstancing18InstanceTableEntry4row1',
          self._valueOf(value),
      )

    @row2.SET
    def _setRow2(self, value: QVector4D) -> None:
      """
      Writes Qt's data member 'QVector4D
      QQuick3DInstancing::InstanceTableEntry::row2'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector4D
      if not isinstance(value, QVector4D):
        raise TypeException('row2', value, QVector4D)
      #  writes the data member QVector4D
      #      QQuick3DInstancing::InstanceTableEntry::row2
      self.uglySide.call(
          'ritual_set_18QQuick3DInstancing18InstanceTableEntry4row2',
          self._valueOf(value),
      )

    @color.SET
    def _setColor(self, value: QVector4D) -> None:
      """
      Writes Qt's data member 'QVector4D
      QQuick3DInstancing::InstanceTableEntry::color'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector4D
      if not isinstance(value, QVector4D):
        raise TypeException('color', value, QVector4D)
      #  writes the data member QVector4D
      #      QQuick3DInstancing::InstanceTableEntry::color
      self.uglySide.call(
          'ritual_set_18QQuick3DInstancing18InstanceTableEntry5color',
          self._valueOf(value),
      )

    @instanceData.SET
    def _setInstanceData(self, value: QVector4D) -> None:
      """
      Writes Qt's data member 'QVector4D
      QQuick3DInstancing::InstanceTableEntry::instanceData'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector4D
      if not isinstance(value, QVector4D):
        raise TypeException('instanceData', value, QVector4D)
      #  writes the data member QVector4D
      #      QQuick3DInstancing::InstanceTableEntry::instanceData
      self.uglySide.call(
          'ritual_set_18QQuick3DInstancing18InstanceTableEntry12instanceDat'
          'a',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InstanceTableEntry:
      """
      Gives a new QQuick3DInstancing::InstanceTableEntry made by Qt's copy
      constructor: a C++ QQuick3DInstancing::InstanceTableEntry of its own,
      which Python owns, holding what this one holds.
      """
      return QQuick3DInstancing.InstanceTableEntry(self)

    def __deepcopy__(self, memo: dict) -> InstanceTableEntry:
      """As '__copy__': C++ copies a QQuick3DInstancing::InstanceTableEntry whole."""
      return QQuick3DInstancing.InstanceTableEntry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DInstancing::InstanceTableEntry::InstanceTableEntry()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dinstancing-instancetableentry.html
      """
      #  QQuick3DInstancing::InstanceTableEntry::InstanceTableEntry()
      self._noteCreation(
          QQuick3DInstancing.InstanceTableEntry, lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN18QQuick3DInstancing18InstanceTableEntryC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuick3DInstancing.InstanceTableEntry) -> None:
      """
      Calls Qt's
      'QQuick3DInstancing::InstanceTableEntry::InstanceTableEntry(const
      QQuick3DInstancing::InstanceTableEntry &other)' at once, as C++ does:
      Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dinstancing-instancetableentry.html

      Parameters
      ----------

      other : QQuick3DInstancing.InstanceTableEntry
        Passed on as a value: Qt reads the C++
        QQuick3DInstancing::InstanceTableEntry, which stays Python's own.
      """
      #  QQuick3DInstancing::InstanceTableEntry::InstanceTableEntry(const
      #      QQuick3DInstancing::InstanceTableEntry &other)
      self._noteCreation(
          QQuick3DInstancing.InstanceTableEntry, lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN18QQuick3DInstancing18InstanceTableEntryC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()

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
    Calls Qt's 'QString QQuick3DInstancing::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dinstancing.html#tr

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
    #  QString QQuick3DInstancing::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN18QQuick3DInstancing2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QVector3D, QVector3D, QVector3D, QColor)
  @overload(QVector3D, QVector3D, QVector3D, QColor, QVector4D)
  def calculateTableEntry(
      position: QVector3D,
      scale: QVector3D,
      eulerRotation: QVector3D,
      color: QColor,
      customData: Optional[QVector4D] = None,
  ) -> InstanceTableEntry:
    """
    Calls Qt's 'InstanceTableEntry
    QQuick3DInstancing::calculateTableEntry(const QVector3D &position, const
    QVector3D &scale, const QVector3D &eulerRotation, const QColor &color,
    const QVector4D &customData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#calculateTableEntry

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    scale : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    eulerRotation : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    customData : Optional[QVector4D]
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own. May be left out, as in Qt: a new 'QVector4D()' is then passed on.

    Returns
    -------

    InstanceTableEntry
      A new cute QQuick3DInstancing::InstanceTableEntry around the copy Qt
      gave back. Python owns it.
    """
    #  InstanceTableEntry QQuick3DInstancing::calculateTableEntry(const
    #      QVector3D &position, const QVector3D &scale, const QVector3D
    #      &eulerRotation, const QColor &color, const QVector4D &customData)
    if customData is None:
      from ..QtGui import QVector4D
      customData = QVector4D()
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN18QQuick3DInstancing19calculateTableEntryERK9QVector3DS2_'
        'S2_RK6QColorRK9QVector4D',
        CuteMixin._valueOf(position), CuteMixin._valueOf(scale),
        CuteMixin._valueOf(eulerRotation), CuteMixin._valueOf(color),
        CuteMixin._valueOf(customData),
    )
    return QQuick3DInstancing.InstanceTableEntry._cuteOwning(address)

  @staticmethod
  @overload(QVector3D, QVector3D, QQuaternion, QColor)
  @overload(QVector3D, QVector3D, QQuaternion, QColor, QVector4D)
  def calculateTableEntryFromQuaternion(
      position: QVector3D,
      scale: QVector3D,
      rotation: QQuaternion,
      color: QColor,
      customData: Optional[QVector4D] = None,
  ) -> InstanceTableEntry:
    """
    Calls Qt's 'InstanceTableEntry
    QQuick3DInstancing::calculateTableEntryFromQuaternion(const QVector3D
    &position, const QVector3D &scale, const QQuaternion &rotation, const
    QColor &color, const QVector4D &customData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    scale : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    rotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    customData : Optional[QVector4D]
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own. May be left out, as in Qt: a new 'QVector4D()' is then passed on.

    Returns
    -------

    InstanceTableEntry
      A new cute QQuick3DInstancing::InstanceTableEntry around the copy Qt
      gave back. Python owns it.
    """
    #  InstanceTableEntry
    #      QQuick3DInstancing::calculateTableEntryFromQuaternion(const
    #      QVector3D &position, const QVector3D &scale, const QQuaternion
    #      &rotation, const QColor &color, const QVector4D &customData)
    if customData is None:
      from ..QtGui import QVector4D
      customData = QVector4D()
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN18QQuick3DInstancing33calculateTableEntryFromQuaternionER'
        'K9QVector3DS2_RK11QQuaternionRK6QColorRK9QVector4D',
        CuteMixin._valueOf(position), CuteMixin._valueOf(scale),
        CuteMixin._valueOf(rotation), CuteMixin._valueOf(color),
        CuteMixin._valueOf(customData),
    )
    return QQuick3DInstancing.InstanceTableEntry._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DInstancing'
  #  The signals Qt declares in QQuick3DInstancing, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'instanceTableChanged', 'instanceNodeDirty',
      'instanceCountOverrideChanged', 'hasTransparencyChanged',
      'depthSortingEnabledChanged', 'shadowBoundsMinimumChanged',
      'shadowBoundsMaximumChanged',
  )

  #  A C++ QQuick3DInstancing Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DInstancing'

  #  The functions Qt calls itself that QQuick3DInstancing is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'getInstanceBuffer': (
          ('_ZN18QQuick3DInstancing17getInstanceBufferEPi',
           ('address', 'value', 'QtCore:QByteArray'),
           (
               ('address', 'number given back', 'int'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables
  #  The signal by which Qt has a Model ask anew for what this gives; see
  #  'QQuick3DObject'.
  __spatial_signal__ = 'instanceNodeDirty'

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DInstancing::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dinstancing.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DInstancing::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuick3DInstancing10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def instanceCountOverride(self) -> int:
    """
    Calls Qt's 'int QQuick3DInstancing::instanceCountOverride() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#instanceCountOverride
    """
    #  int QQuick3DInstancing::instanceCountOverride() const
    return self.uglySide.call(
        'ritual_ZNK18QQuick3DInstancing21instanceCountOverrideEv',
    )

  def hasTransparency(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DInstancing::hasTransparency() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#hasTransparency
    """
    #  bool QQuick3DInstancing::hasTransparency() const
    return self.uglySide.call(
        'ritual_ZNK18QQuick3DInstancing15hasTransparencyEv',
    )

  def depthSortingEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DInstancing::depthSortingEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#depthSortingEnabled
    """
    #  bool QQuick3DInstancing::depthSortingEnabled() const
    return self.uglySide.call(
        'ritual_ZNK18QQuick3DInstancing19depthSortingEnabledEv',
    )

  def shadowBoundsMinimum(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DInstancing::shadowBoundsMinimum() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#shadowBoundsMinimum

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DInstancing::shadowBoundsMinimum() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuick3DInstancing19shadowBoundsMinimumEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def shadowBoundsMaximum(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DInstancing::shadowBoundsMaximum() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#shadowBoundsMaximum

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DInstancing::shadowBoundsMaximum() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuick3DInstancing19shadowBoundsMaximumEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setInstanceCountOverride(self, instanceCountOverride: int) -> None:
    """
    Calls Qt's 'void QQuick3DInstancing::setInstanceCountOverride(int
    instanceCountOverride)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#setInstanceCountOverride

    Parameters
    ----------

    instanceCountOverride : int
      Passed on as it is.
    """
    #  void QQuick3DInstancing::setInstanceCountOverride(int
    #      instanceCountOverride)
    self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing24setInstanceCountOverrideEi',
        instanceCountOverride,
    )

  @overload(bool)
  def setHasTransparency(self, hasTransparency: bool) -> None:
    """
    Calls Qt's 'void QQuick3DInstancing::setHasTransparency(bool
    hasTransparency)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#setHasTransparency

    Parameters
    ----------

    hasTransparency : bool
      Passed on as it is.
    """
    #  void QQuick3DInstancing::setHasTransparency(bool hasTransparency)
    self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing18setHasTransparencyEb',
        hasTransparency,
    )

  @overload(bool)
  def setDepthSortingEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuick3DInstancing::setDepthSortingEnabled(bool
    enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#setDepthSortingEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuick3DInstancing::setDepthSortingEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing22setDepthSortingEnabledEb', enabled,
    )

  @overload(QVector3D)
  def setShadowBoundsMinimum(
      self,
      newShadowBoundsMinimum: QVector3D,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DInstancing::setShadowBoundsMinimum(const
    QVector3D &newShadowBoundsMinimum)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#setShadowBoundsMinimum

    Parameters
    ----------

    newShadowBoundsMinimum : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuick3DInstancing::setShadowBoundsMinimum(const QVector3D
    #      &newShadowBoundsMinimum)
    self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing22setShadowBoundsMinimumERK9QVector3D',
        self._valueOf(newShadowBoundsMinimum),
    )

  @overload(QVector3D)
  def setShadowBoundsMaximum(
      self,
      newShadowBoundsMinimum: QVector3D,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DInstancing::setShadowBoundsMaximum(const
    QVector3D &newShadowBoundsMinimum)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#setShadowBoundsMaximum

    Parameters
    ----------

    newShadowBoundsMinimum : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QQuick3DInstancing::setShadowBoundsMaximum(const QVector3D
    #      &newShadowBoundsMinimum)
    self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing22setShadowBoundsMaximumERK9QVector3D',
        self._valueOf(newShadowBoundsMinimum),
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
  @overload(QQuick3DObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DObject] = None) -> None:
    """
    Calls Qt's 'QQuick3DInstancing::QQuick3DInstancing(QQuick3DObject
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#QQuick3DInstancing

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DInstancing::QQuick3DInstancing(QQuick3DObject *parent)
    self._noteCreation(QQuick3DInstancing, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN18QQuick3DInstancingC1EP14QQuick3DObject',
        self._addressOf(parent),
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

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def updateSpatialNode(
      self, node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DInstancing::updateSpatialNode(QSSGRenderGraphObject *node)':
    gives what Qt Quick 3D draws for the object.

    What Qt runs itself brings what is drawn up to date with the table of the
    copies, and makes it where 'node' is None. Give back what
    'super().updateSpatialNode(node)' gave, or None.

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
    #      *QQuick3DInstancing::updateSpatialNode(QSSGRenderGraphObject
    #      *node)
    return self._ownSpatialNode(
        'ritual_own_ZN18QQuick3DInstancing17updateSpatialNodeEP21QS'
        'SGRenderGraphObject',
        node)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def instanceBuffer(self) -> Tuple[QByteArray, int]:
    """
    Calls Qt's 'QByteArray QQuick3DInstancing::instanceBuffer(int
    *instanceCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#instanceBuffer

    Returns
    -------

    Tuple[QByteArray, int]
      A new cute QByteArray around the copy Qt gave back. Python owns it.
      Then what Qt left in 'instanceCount'.
    """
    #  QByteArray QQuick3DInstancing::instanceBuffer(int *instanceCount)
    instanceCount = ctypes.c_int()
    address = self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing14instanceBufferEPi',
        ctypes.addressof(instanceCount),
    )
    from ..QtCore import QByteArray
    given = QByteArray._cuteOwning(address)
    return given, instanceCount.value

  @overload(int)
  def instancePosition(self, index: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DInstancing::instancePosition(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#instancePosition

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      'index' is below 0, where C++ reads before its table of instances.
    """
    #  QVector3D QQuick3DInstancing::instancePosition(int index)
    if index < 0:
      infoSpec = """There is no instance %d: Qt would read before its
      first."""
      raise IndexError(' '.join((infoSpec % index).split()))
    address = self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing16instancePositionEi', index,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(int)
  def instanceScale(self, index: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DInstancing::instanceScale(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#instanceScale

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      'index' is below 0, where C++ reads before its table of instances.
    """
    #  QVector3D QQuick3DInstancing::instanceScale(int index)
    if index < 0:
      infoSpec = """There is no instance %d: Qt would read before its
      first."""
      raise IndexError(' '.join((infoSpec % index).split()))
    address = self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing13instanceScaleEi', index,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(int)
  def instanceRotation(self, index: int) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuick3DInstancing::instanceRotation(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#instanceRotation

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      'index' is below 0, where C++ reads before its table of instances.
    """
    #  QQuaternion QQuick3DInstancing::instanceRotation(int index)
    if index < 0:
      infoSpec = """There is no instance %d: Qt would read before its
      first."""
      raise IndexError(' '.join((infoSpec % index).split()))
    address = self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing16instanceRotationEi', index,
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteOwning(address)

  @overload(int)
  def instanceColor(self, index: int) -> QColor:
    """
    Calls Qt's 'QColor QQuick3DInstancing::instanceColor(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#instanceColor

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      'index' is below 0, where C++ reads before its table of instances.
    """
    #  QColor QQuick3DInstancing::instanceColor(int index)
    if index < 0:
      infoSpec = """There is no instance %d: Qt would read before its
      first."""
      raise IndexError(' '.join((infoSpec % index).split()))
    address = self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing13instanceColorEi', index,
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  @overload(int)
  def instanceCustomData(self, index: int) -> QVector4D:
    """
    Calls Qt's 'QVector4D QQuick3DInstancing::instanceCustomData(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#instanceCustomData

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      'index' is below 0, where C++ reads before its table of instances.
    """
    #  QVector4D QQuick3DInstancing::instanceCustomData(int index)
    if index < 0:
      infoSpec = """There is no instance %d: Qt would read before its
      first."""
      raise IndexError(' '.join((infoSpec % index).split()))
    address = self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing18instanceCustomDataEi', index,
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  def instanceTableChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DInstancing::instanceTableChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#instanceTableChanged
    """
    #  void QQuick3DInstancing::instanceTableChanged()
    self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing20instanceTableChangedEv',
    )

  def instanceNodeDirty(self) -> None:
    """
    Calls Qt's 'void QQuick3DInstancing::instanceNodeDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#instanceNodeDirty
    """
    #  void QQuick3DInstancing::instanceNodeDirty()
    self.uglySide.call('ritual_ZN18QQuick3DInstancing17instanceNodeDirtyEv')

  def instanceCountOverrideChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DInstancing::instanceCountOverrideChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html
    """
    #  void QQuick3DInstancing::instanceCountOverrideChanged()
    self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing28instanceCountOverrideChangedEv',
    )

  def hasTransparencyChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DInstancing::hasTransparencyChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#hasTransparencyChanged
    """
    #  void QQuick3DInstancing::hasTransparencyChanged()
    self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing22hasTransparencyChangedEv',
    )

  def depthSortingEnabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DInstancing::depthSortingEnabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#depthSortingEnabledChanged
    """
    #  void QQuick3DInstancing::depthSortingEnabledChanged()
    self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing26depthSortingEnabledChangedEv',
    )

  def shadowBoundsMinimumChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DInstancing::shadowBoundsMinimumChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#shadowBoundsMinimumChanged
    """
    #  void QQuick3DInstancing::shadowBoundsMinimumChanged()
    self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing26shadowBoundsMinimumChangedEv',
    )

  def shadowBoundsMaximumChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DInstancing::shadowBoundsMaximumChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#shadowBoundsMaximumChanged
    """
    #  void QQuick3DInstancing::shadowBoundsMaximumChanged()
    self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing26shadowBoundsMaximumChangedEv',
    )

  @AbstractCute
  def getInstanceBuffer(self) -> Tuple[QByteArray, int]:
    """
    Qt's 'QByteArray QQuick3DInstancing::getInstanceBuffer(int
    *instanceCount)', an abstract method: a class built on QQuick3DInstancing
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancing.html#getInstanceBuffer

    Returns
    -------

    Tuple[QByteArray, int]
      The result Qt takes, then the number Qt takes back for 'instanceCount',
      written nowhere where Qt hands no place for it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QQuick3DInstancing, as 'super().getInstanceBuffer()': Qt has no
      'getInstanceBuffer' of its own to run.
    """
    #  QByteArray QQuick3DInstancing::getInstanceBuffer(int *instanceCount)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QQuick3DInstancing has no 'getInstanceBuffer' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    instanceCount = ctypes.c_int()
    address = self.uglySide.call(
        'ritual_ZN18QQuick3DInstancing17getInstanceBufferEPi',
        ctypes.addressof(instanceCount),
    )
    from ..QtCore import QByteArray
    given = QByteArray._cuteOwning(address)
    return given, instanceCount.value

  def markDirty(self) -> None:
    """
    Calls Qt's 'void QQuick3DInstancing::markDirty()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dinstancing.html#markDirty
    """
    #  void QQuick3DInstancing::markDirty()
    self.uglySide.call('ritual_ZN18QQuick3DInstancing9markDirtyEv')
