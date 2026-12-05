"""
QSSGRenderReflectionMap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderreflectionmap_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderReflectionMap to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSSGReflectionMapEntry, QSSGRenderContextInterface
  from . import QSSGRenderReflectionProbe
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderReflectionProbe = WAIT['QSSGRenderReflectionProbe']


class QSSGRenderReflectionMap(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderReflectionMap: a plain Python object
  standing in front of one C++ QSSGRenderReflectionMap.

  What exists
  -----------

  Every function of Qt's QSSGRenderReflectionMap that has a ritual and that
  Python can call so far, 5 names in all: 'releaseCachedResources',
  'addReflectionMapEntry', 'addTexturedReflectionMapEntry',
  'reflectionMapEntry', 'reflectionMapEntryCount'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGRenderReflectionMap that Python can read are attributes, 1 in all:
  'm_context'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderReflectionMap::~QSSGRenderReflectionMap()': the
    destructor: Python never removes a C++ QSSGRenderReflectionMap.
  - Qt's 'reads the data member TReflectionMapEntryList
    QSSGRenderReflectionMap::m_reflectionMapList': a list of
    'QSSGReflectionMapEntry', whose class has no rituals of that list, so its
    cute class makes no kind of list of it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderReflectionMap is created at the first use, not by
    'QSSGRenderReflectionMap(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderReflectionMap.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderReflectionMap'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderReflectionMap, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_context = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.GET
  def _getM_context(self) -> Optional[QSSGRenderContextInterface]:
    """
    Reads Qt's data member 'const QSSGRenderContextInterface &
    QSSGRenderReflectionMap::m_context'.
    """
    #  reads the data member const QSSGRenderContextInterface &
    #      QSSGRenderReflectionMap::m_context
    address = self.uglySide.call(
        'ritual_get_23QSSGRenderReflectionMap9m_context',
    )
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRenderContextInterface)
  def __init__(self, inContext: QSSGRenderContextInterface) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderReflectionMap::QSSGRenderReflectionMap(const
    QSSGRenderContextInterface &inContext)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderreflectionmap.html

    Parameters
    ----------

    inContext : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSSGRenderReflectionMap::QSSGRenderReflectionMap(const
    #      QSSGRenderContextInterface &inContext)
    self._noteCreation(QSSGRenderReflectionMap, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN23QSSGRenderReflectionMapC1ERK26QSSGRenderContextInterfac'
        'e',
        self._addressOf(inContext),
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

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QSSGRenderReflectionMap::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderreflectionmap.html
    """
    #  void QSSGRenderReflectionMap::releaseCachedResources()
    self.uglySide.call(
        'ritual_ZN23QSSGRenderReflectionMap22releaseCachedResourcesEv',
    )

  @overload(int, QSSGRenderReflectionProbe)
  def addReflectionMapEntry(
      self,
      probeIdx: int,
      probe: QSSGRenderReflectionProbe,
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderReflectionMap::addReflectionMapEntry(qint32
    probeIdx, const QSSGRenderReflectionProbe &probe)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderreflectionmap.html#addReflectionMapEntry

    Parameters
    ----------

    probeIdx : int
      Passed on as it is.

    probe : QSSGRenderReflectionProbe
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderReflectionMap::addReflectionMapEntry(qint32 probeIdx,
    #      const QSSGRenderReflectionProbe &probe)
    self.uglySide.call(
        'ritual_ZN23QSSGRenderReflectionMap21addReflectionMapEntryEiRK25QSS'
        'GRenderReflectionProbe',
        probeIdx, self._addressOf(probe),
    )

  @overload(int, QSSGRenderReflectionProbe)
  def addTexturedReflectionMapEntry(
      self,
      probeIdx: int,
      probe: QSSGRenderReflectionProbe,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGRenderReflectionMap::addTexturedReflectionMapEntry(qint32 probeIdx,
    const QSSGRenderReflectionProbe &probe)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderreflectionmap.html

    Parameters
    ----------

    probeIdx : int
      Passed on as it is.

    probe : QSSGRenderReflectionProbe
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderReflectionMap::addTexturedReflectionMapEntry(qint32
    #      probeIdx, const QSSGRenderReflectionProbe &probe)
    self.uglySide.call(
        'ritual_ZN23QSSGRenderReflectionMap29addTexturedReflectionMapEntryE'
        'iRK25QSSGRenderReflectionProbe',
        probeIdx, self._addressOf(probe),
    )

  @overload(int)
  def reflectionMapEntry(
      self,
      probeIdx: int,
  ) -> Optional[QSSGReflectionMapEntry]:
    """
    Calls Qt's 'QSSGReflectionMapEntry
    *QSSGRenderReflectionMap::reflectionMapEntry(int probeIdx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderreflectionmap.html#reflectionMapEntry

    Parameters
    ----------

    probeIdx : int
      Passed on as it is.

    Returns
    -------

    Optional[QSSGReflectionMapEntry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGReflectionMapEntry
    #      *QSSGRenderReflectionMap::reflectionMapEntry(int probeIdx)
    address = self.uglySide.call(
        'ritual_ZN23QSSGRenderReflectionMap18reflectionMapEntryEi', probeIdx,
    )
    from . import QSSGReflectionMapEntry
    return QSSGReflectionMapEntry._cuteAt(address)

  def reflectionMapEntryCount(self) -> int:
    """
    Calls Qt's 'qint32 QSSGRenderReflectionMap::reflectionMapEntryCount()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderreflectionmap.html
    """
    #  qint32 QSSGRenderReflectionMap::reflectionMapEntryCount()
    return self.uglySide.call(
        'ritual_ZN23QSSGRenderReflectionMap23reflectionMapEntryCountEv',
    )
