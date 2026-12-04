"""
QLottieRoot binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLottie/6.12.0/QtLottie/private/qlottieroot_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QLottieRoot to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QLottieBase
from ..QtCore import QHash, QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QLottiePrecomposition
  from ..QtCore import QByteArray, QSize, QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLottieRoot(QLottieBase):
  """
  The cute side of Qt's QLottieRoot: a plain Python object standing in front
  of one C++ QLottieRoot.

  It is built on the cute 'QLottieBase', as Qt's QLottieRoot is built on Qt's
  QLottieBase, and has everything that class has.

  C++ hands a QLottieRoot around as a copy, so every C++ QLottieRoot behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLottieRoot that has a ritual and that Python can
  call so far, 10 names in all: 'clone', 'updateProperties', 'layerSize',
  'parseSource', 'setStructureDumping', 'startFrame', 'endFrame',
  'frameRate', 'precompositions', 'resolvePrecompLayers'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QLottieRoot
  that Python can read are attributes, 5 in all: 'm_precompositions',
  'm_size', 'm_frameRate', 'm_startFrame', 'm_endFrame'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLottieRoot::~QLottieRoot()': the destructor: Python removes its
    C++ QLottieRoot by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QLottieRoot is created at the first use, not by
    'QLottieRoot(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLottieRoot back gives a copy the ritual made for
    Python, in a new cute QLottieRoot.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLottieRoot'

  #  A C++ QLottieRoot Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLottieRoot'

  #  Qt's '~QLottieRoot()'. Naming it makes this a value class: Python owns
  #  every C++ QLottieRoot behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QLottieRootD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLottieRoot, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_precompositions = Field()
  m_size = Field()
  m_frameRate = Field()
  m_startFrame = Field()
  m_endFrame = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_precompositions.GET
  def _getM_precompositions(self) -> QMap[str, QLottiePrecomposition]:
    """
    Reads Qt's data member 'QMap<QString, QLottiePrecomposition *>
    QLottieRoot::m_precompositions' in place: what it gives stands for the
    member itself, and a change made through it changes this QLottieRoot. It
    keeps this object alive while it is held.
    """
    #  reads the data member QMap<QString, QLottiePrecomposition *>
    #      QLottieRoot::m_precompositions
    address = self.uglySide.call(
        'ritual_get_11QLottieRoot17m_precompositions',
    )
    from . import QLottiePrecomposition
    return QMap[str, QLottiePrecomposition]._cuteInside(address, self)

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QLottieRoot::m_size' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QLottieRoot. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QLottieRoot::m_size
    address = self.uglySide.call('ritual_get_11QLottieRoot6m_size')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_frameRate.GET
  def _getM_frameRate(self) -> int:
    """
    Reads Qt's data member 'int QLottieRoot::m_frameRate'.
    """
    #  reads the data member int QLottieRoot::m_frameRate
    return self.uglySide.call('ritual_get_11QLottieRoot11m_frameRate')

  @m_startFrame.GET
  def _getM_startFrame(self) -> int:
    """
    Reads Qt's data member 'int QLottieRoot::m_startFrame'.
    """
    #  reads the data member int QLottieRoot::m_startFrame
    return self.uglySide.call('ritual_get_11QLottieRoot12m_startFrame')

  @m_endFrame.GET
  def _getM_endFrame(self) -> int:
    """
    Reads Qt's data member 'int QLottieRoot::m_endFrame'.
    """
    #  reads the data member int QLottieRoot::m_endFrame
    return self.uglySide.call('ritual_get_11QLottieRoot10m_endFrame')

  def clone(self) -> Optional[QLottieBase]:
    """
    Calls Qt's 'QLottieBase *QLottieRoot::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottieroot.html#clone

    Returns
    -------

    Optional[QLottieBase]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLottieBase *QLottieRoot::clone() const
    ritual = 'ritual_ZNK11QLottieRoot5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QLottieRoot5cloneEv'
    address = self.uglySide.call(ritual)
    return QLottieBase._cuteAt(address)

  def layerSize(self) -> QSize:
    """
    Calls Qt's 'QSize QLottieRoot::layerSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottieroot.html#layerSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QLottieRoot::layerSize() const
    ritual = 'ritual_ZNK11QLottieRoot9layerSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QLottieRoot9layerSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def startFrame(self) -> int:
    """
    Calls Qt's 'int QLottieRoot::startFrame() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottieroot.html#startFrame
    """
    #  int QLottieRoot::startFrame() const
    return self.uglySide.call('ritual_ZNK11QLottieRoot10startFrameEv')

  def endFrame(self) -> int:
    """
    Calls Qt's 'int QLottieRoot::endFrame() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottieroot.html#endFrame
    """
    #  int QLottieRoot::endFrame() const
    return self.uglySide.call('ritual_ZNK11QLottieRoot8endFrameEv')

  def frameRate(self) -> int:
    """
    Calls Qt's 'int QLottieRoot::frameRate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottieroot.html#frameRate
    """
    #  int QLottieRoot::frameRate() const
    return self.uglySide.call('ritual_ZNK11QLottieRoot9frameRateEv')

  def precompositions(self) -> QMap[str, QLottiePrecomposition]:
    """
    Calls Qt's 'QMap<QString, QLottiePrecomposition *>
    QLottieRoot::precompositions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottieroot.html#precompositions

    Returns
    -------

    QMap[str, QLottiePrecomposition]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QMap<QString, QLottiePrecomposition *> QLottieRoot::precompositions()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK11QLottieRoot15precompositionsEv',
    )
    from . import QLottiePrecomposition
    return QMap[str, QLottiePrecomposition]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_precompositions.SET
  def _setM_precompositions(
      self,
      value: QMap[str, QLottiePrecomposition],
  ) -> None:
    """
    Writes Qt's data member 'QMap<QString, QLottiePrecomposition *>
    QLottieRoot::m_precompositions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QLottiePrecomposition
    if isinstance(value, (list, tuple)):
      value = QMap[str, QLottiePrecomposition](value)
    if not isinstance(value, QMap[str, QLottiePrecomposition]):
      raise TypeException(
          'm_precompositions', value, QMap[str, QLottiePrecomposition])
    #  writes the data member QMap<QString, QLottiePrecomposition *>
    #      QLottieRoot::m_precompositions
    self.uglySide.call(
        'ritual_set_11QLottieRoot17m_precompositions', self._valueOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QLottieRoot::m_size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize QLottieRoot::m_size
    self.uglySide.call(
        'ritual_set_11QLottieRoot6m_size', self._valueOf(value),
    )

  @m_frameRate.SET
  def _setM_frameRate(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLottieRoot::m_frameRate'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_frameRate', value, int)
    #  writes the data member int QLottieRoot::m_frameRate
    self.uglySide.call('ritual_set_11QLottieRoot11m_frameRate', value)

  @m_startFrame.SET
  def _setM_startFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLottieRoot::m_startFrame'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_startFrame', value, int)
    #  writes the data member int QLottieRoot::m_startFrame
    self.uglySide.call('ritual_set_11QLottieRoot12m_startFrame', value)

  @m_endFrame.SET
  def _setM_endFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLottieRoot::m_endFrame'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_endFrame', value, int)
    #  writes the data member int QLottieRoot::m_endFrame
    self.uglySide.call('ritual_set_11QLottieRoot10m_endFrame', value)

  @overload(bool)
  def setStructureDumping(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QLottieRoot::setStructureDumping(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottieroot.html#setStructureDumping

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QLottieRoot::setStructureDumping(bool enabled)
    self.uglySide.call(
        'ritual_ZN11QLottieRoot19setStructureDumpingEb', enabled,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLottieRoot:
    """
    Gives a new QLottieRoot made by Qt's copy constructor: a C++ QLottieRoot
    of its own, which Python owns, holding what this one holds.
    """
    return QLottieRoot(self)

  def __deepcopy__(self, memo: dict) -> QLottieRoot:
    """As '__copy__': C++ copies a QLottieRoot whole."""
    return QLottieRoot(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QLottieRoot::QLottieRoot()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlottieroot.html#QLottieRoot
    """
    #  QLottieRoot::QLottieRoot()
    self._noteCreation(QLottieRoot, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN11QLottieRootC1Ev'))

  @overload(THIS)
  def __init__(self, other: QLottieRoot) -> None:
    """
    Notes what was given, for Qt's 'QLottieRoot::QLottieRoot(const
    QLottieRoot &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlottieroot.html#QLottieRoot

    Parameters
    ----------

    other : QLottieRoot
      Passed on as a value: Qt reads the C++ QLottieRoot, which stays
      Python's own.
    """
    #  QLottieRoot::QLottieRoot(const QLottieRoot &other)
    self._noteCreation(QLottieRoot, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN11QLottieRootC1ERKS_', self._valueOf(other)))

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

  @overload(int)
  def updateProperties(self, frame: int) -> None:
    """
    Calls Qt's 'void QLottieRoot::updateProperties(int frame)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottieroot.html#updateProperties

    Parameters
    ----------

    frame : int
      Passed on as it is.
    """
    #  void QLottieRoot::updateProperties(int frame)
    ritual = 'ritual_ZN11QLottieRoot16updatePropertiesEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QLottieRoot16updatePropertiesEi'
    self.uglySide.call(ritual, frame)

  @overload(QByteArray, QUrl)
  def parseSource(self, jsonSource: QByteArray, fileSource: QUrl) -> int:
    """
    Calls Qt's 'int QLottieRoot::parseSource(const QByteArray &jsonSource,
    const QUrl &fileSource)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottieroot.html#parseSource

    Parameters
    ----------

    jsonSource : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    fileSource : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  int QLottieRoot::parseSource(const QByteArray &jsonSource, const QUrl
    #      &fileSource)
    return self.uglySide.call(
        'ritual_ZN11QLottieRoot11parseSourceERK10QByteArrayRK4QUrl',
        self._valueOf(jsonSource), self._valueOf(fileSource),
    )

  @overload(QLottieBase, int)
  @overload(QLottieBase, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def resolvePrecompLayers(
      self,
      element: Optional[QLottieBase],
      visitedIds: Optional[int],
  ) -> bool:
    """
    Calls Qt's 'bool QLottieRoot::resolvePrecompLayers(QLottieBase *element,
    QStack<QString> *visitedIds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottieroot.html#resolvePrecompLayers

    Parameters
    ----------

    element : Optional[QLottieBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    visitedIds : Optional[int]
      The address of a 'QStack<QString>', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  bool QLottieRoot::resolvePrecompLayers(QLottieBase *element,
    #      QStack<QString> *visitedIds)
    return self.uglySide.call(
        'ritual_ZN11QLottieRoot20resolvePrecompLayersEP11QLottieBaseP6QStac'
        'kI7QStringE',
        self._addressOf(element), visitedIds,
    )


#  Qt's 'QHash<int, QLottieRoot *>': the QHash from a number to QLottieRoot,
#  which 'QHash[int, QLottieRoot]' gives. It is completed here, in the file
#  of the class of its values.
QHash.createKind(
    int, QLottieRoot, 'address',
    make='ritual_map_make_QHash_int_QLottieRoot_ptr',
    put='ritual_map_put_QHash_int_QLottieRoot_ptr',
    size='ritual_map_size_QHash_int_QLottieRoot_ptr',
    key='ritual_map_key_QHash_int_QLottieRoot_ptr',
    value='ritual_map_value_QHash_int_QLottieRoot_ptr',
    has='ritual_map_has_QHash_int_QLottieRoot_ptr',
    get='ritual_map_get_QHash_int_QLottieRoot_ptr',
    drop='ritual_map_drop_QHash_int_QLottieRoot_ptr',
)
