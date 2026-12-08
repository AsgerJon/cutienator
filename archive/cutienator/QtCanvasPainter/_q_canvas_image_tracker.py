"""
QCanvasImageTracker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvaspainter_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCanvasImageTracker to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QCanvasImage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanvasImage = WAIT['QCanvasImage']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCanvasImageTracker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCanvasImageTracker: a plain Python object standing
  in front of one C++ QCanvasImageTracker.

  C++ hands a QCanvasImageTracker around as a copy, so every C++
  QCanvasImageTracker behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCanvasImageTracker that has a ritual and that
  Python can call so far, 10 names in all: 'contains', 'image', 'textureId',
  'insert', 'dataAmount', 'size', 'removeTemporaryResources',
  'removeTextureId', 'markTextureIdUsed', 'clear'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QCanvasImageTracker that Python can read are attributes, 6 in all:
  'm_painterPrivate', 'm_data', 'm_cleanupTextures', 'm_usedTextureIDs',
  'm_dataAmount', 'm_doingResourcesRemoval'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCanvasImageTracker::~QCanvasImageTracker()': the destructor:
    Python removes its C++ QCanvasImageTracker by it, and has no other use
    for it.

  What has no ritual
  ------------------

  1 of the 14 functions Qt declares: 1 leans on 'QCPainterRhiRenderer.

  What to expect
  --------------

  - The C++ QCanvasImageTracker is created at the first use, not by
    'QCanvasImageTracker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanvasImageTracker back gives a copy the ritual made
    for Python, in a new cute QCanvasImageTracker.
  - Each name of Qt's QCanvasImageTracker that has no cute function yet,
    'handleRemoveTextures', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasImageTracker'

  #  Qt's '~QCanvasImageTracker()'. Naming it makes this a value class:
  #  Python owns every C++ QCanvasImageTracker behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QCanvasImageTrackerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanvasImageTracker, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_painterPrivate = Field()
  m_data = Field()
  m_cleanupTextures = Field()
  m_usedTextureIDs = Field()
  m_dataAmount = Field()
  m_doingResourcesRemoval = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_painterPrivate.GET
  def _getM_painterPrivate(self) -> Optional[QCanvasPainterPrivate]:
    """
    Reads Qt's data member 'QCanvasPainterPrivate *
    QCanvasImageTracker::m_painterPrivate'.
    """
    #  reads the data member QCanvasPainterPrivate *
    #      QCanvasImageTracker::m_painterPrivate
    address = self.uglySide.call(
        'ritual_get_19QCanvasImageTracker16m_painterPrivate',
    )
    from . import QCanvasPainterPrivate
    return QCanvasPainterPrivate._cuteAt(address)

  @m_data.GET
  def _getM_data(self) -> QHash['qint64', QCanvasImage]:
    """
    Reads Qt's data member 'QHash<qint64, QCanvasImage>
    QCanvasImageTracker::m_data' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QCanvasImageTracker. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<qint64, QCanvasImage>
    #      QCanvasImageTracker::m_data
    address = self.uglySide.call('ritual_get_19QCanvasImageTracker6m_data')
    from . import QCanvasImage
    return QHash['qint64', QCanvasImage]._cuteInside(address, self)

  @m_cleanupTextures.GET
  def _getM_cleanupTextures(self) -> QList[QCanvasImage]:
    """
    Reads Qt's data member 'QList<QCanvasImage>
    QCanvasImageTracker::m_cleanupTextures' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QCanvasImageTracker. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QCanvasImage>
    #      QCanvasImageTracker::m_cleanupTextures
    address = self.uglySide.call(
        'ritual_get_19QCanvasImageTracker17m_cleanupTextures',
    )
    from . import QCanvasImage
    return QList[QCanvasImage]._cuteInside(address, self)

  @m_usedTextureIDs.GET
  def _getM_usedTextureIDs(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QCanvasImageTracker::m_usedTextureIDs'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCanvasImageTracker. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<int> QCanvasImageTracker::m_usedTextureIDs
    address = self.uglySide.call(
        'ritual_get_19QCanvasImageTracker16m_usedTextureIDs',
    )
    return QList[int]._cuteInside(address, self)

  @m_dataAmount.GET
  def _getM_dataAmount(self) -> int:
    """
    Reads Qt's data member 'qsizetype QCanvasImageTracker::m_dataAmount'.
    """
    #  reads the data member qsizetype QCanvasImageTracker::m_dataAmount
    return self.uglySide.call(
        'ritual_get_19QCanvasImageTracker12m_dataAmount',
    )

  @m_doingResourcesRemoval.GET
  def _getM_doingResourcesRemoval(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCanvasImageTracker::m_doingResourcesRemoval'.
    """
    #  reads the data member bool
    #      QCanvasImageTracker::m_doingResourcesRemoval
    return self.uglySide.call(
        'ritual_get_19QCanvasImageTracker23m_doingResourcesRemoval',
    )

  @overload(int)
  def contains(self, key: int) -> bool:
    """
    Calls Qt's 'bool QCanvasImageTracker::contains(qint64 key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvasimagetracker.html#contains

    Parameters
    ----------

    key : int
      Passed on as it is.
    """
    #  bool QCanvasImageTracker::contains(qint64 key) const
    return self.uglySide.call(
        'ritual_ZNK19QCanvasImageTracker8containsEx', key,
    )

  @overload(int)
  def image(self, key: int) -> QCanvasImage:
    """
    Calls Qt's 'QCanvasImage QCanvasImageTracker::image(qint64 key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvasimagetracker.html#image

    Parameters
    ----------

    key : int
      Passed on as it is.

    Returns
    -------

    QCanvasImage
      A new cute QCanvasImage around the copy Qt gave back. Python owns it.
    """
    #  QCanvasImage QCanvasImageTracker::image(qint64 key) const
    address = self.uglySide.call(
        'ritual_ZNK19QCanvasImageTracker5imageEx', key,
    )
    from . import QCanvasImage
    return QCanvasImage._cuteOwning(address)

  @overload(int)
  def textureId(self, key: int) -> int:
    """
    Calls Qt's 'int QCanvasImageTracker::textureId(qint64 key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvasimagetracker.html#textureId

    Parameters
    ----------

    key : int
      Passed on as it is.
    """
    #  int QCanvasImageTracker::textureId(qint64 key) const
    return self.uglySide.call(
        'ritual_ZNK19QCanvasImageTracker9textureIdEx', key,
    )

  def dataAmount(self) -> int:
    """
    Calls Qt's 'qsizetype QCanvasImageTracker::dataAmount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagetracker.html#dataAmount
    """
    #  qsizetype QCanvasImageTracker::dataAmount() const
    return self.uglySide.call(
        'ritual_ZNK19QCanvasImageTracker10dataAmountEv',
    )

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QCanvasImageTracker::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvasimagetracker.html#size
    """
    #  qsizetype QCanvasImageTracker::size() const
    return self.uglySide.call('ritual_ZNK19QCanvasImageTracker4sizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_painterPrivate.SET
  def _setM_painterPrivate(self, value: QCanvasPainterPrivate) -> None:
    """
    Writes Qt's data member 'QCanvasPainterPrivate *
    QCanvasImageTracker::m_painterPrivate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCanvasPainterPrivate
    if not isinstance(value, (QCanvasPainterPrivate, NoneType)):
      raise TypeException(
          'm_painterPrivate', value, QCanvasPainterPrivate, NoneType)
    #  writes the data member QCanvasPainterPrivate *
    #      QCanvasImageTracker::m_painterPrivate
    self.uglySide.call(
        'ritual_set_19QCanvasImageTracker16m_painterPrivate',
        self._addressOf(value),
    )

  @m_data.SET
  def _setM_data(self, value: QHash['qint64', QCanvasImage]) -> None:
    """
    Writes Qt's data member 'QHash<qint64, QCanvasImage>
    QCanvasImageTracker::m_data'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCanvasImage
    if isinstance(value, (list, tuple)):
      value = QHash['qint64', QCanvasImage](value)
    if not isinstance(value, QHash['qint64', QCanvasImage]):
      raise TypeException('m_data', value, QHash['qint64', QCanvasImage])
    #  writes the data member QHash<qint64, QCanvasImage>
    #      QCanvasImageTracker::m_data
    self.uglySide.call(
        'ritual_set_19QCanvasImageTracker6m_data', self._valueOf(value),
    )

  @m_cleanupTextures.SET
  def _setM_cleanupTextures(self, value: QList[QCanvasImage]) -> None:
    """
    Writes Qt's data member 'QList<QCanvasImage>
    QCanvasImageTracker::m_cleanupTextures'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCanvasImage
    if isinstance(value, (list, tuple)):
      value = QList[QCanvasImage](value)
    if not isinstance(value, QList[QCanvasImage]):
      raise TypeException('m_cleanupTextures', value, QList[QCanvasImage])
    #  writes the data member QList<QCanvasImage>
    #      QCanvasImageTracker::m_cleanupTextures
    self.uglySide.call(
        'ritual_set_19QCanvasImageTracker17m_cleanupTextures',
        self._valueOf(value),
    )

  @m_usedTextureIDs.SET
  def _setM_usedTextureIDs(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QCanvasImageTracker::m_usedTextureIDs'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_usedTextureIDs', value, QList[int])
    #  writes the data member QList<int>
    #      QCanvasImageTracker::m_usedTextureIDs
    self.uglySide.call(
        'ritual_set_19QCanvasImageTracker16m_usedTextureIDs',
        self._valueOf(value),
    )

  @m_dataAmount.SET
  def _setM_dataAmount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QCanvasImageTracker::m_dataAmount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dataAmount', value, int)
    #  writes the data member qsizetype QCanvasImageTracker::m_dataAmount
    self.uglySide.call(
        'ritual_set_19QCanvasImageTracker12m_dataAmount', value,
    )

  @m_doingResourcesRemoval.SET
  def _setM_doingResourcesRemoval(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCanvasImageTracker::m_doingResourcesRemoval'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_doingResourcesRemoval', value, bool)
    #  writes the data member bool
    #      QCanvasImageTracker::m_doingResourcesRemoval
    self.uglySide.call(
        'ritual_set_19QCanvasImageTracker23m_doingResourcesRemoval', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanvasImageTracker:
    """
    Gives a new QCanvasImageTracker made by Qt's copy constructor: a C++
    QCanvasImageTracker of its own, which Python owns, holding what this one
    holds.
    """
    return QCanvasImageTracker(self)

  def __deepcopy__(self, memo: dict) -> QCanvasImageTracker:
    """As '__copy__': C++ copies a QCanvasImageTracker whole."""
    return QCanvasImageTracker(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasImageTracker::QCanvasImageTracker()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagetracker.html#QCanvasImageTracker
    """
    #  QCanvasImageTracker::QCanvasImageTracker()
    self._noteCreation(QCanvasImageTracker, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN19QCanvasImageTrackerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCanvasImageTracker) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasImageTracker::QCanvasImageTracker(const QCanvasImageTracker
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagetracker.html#QCanvasImageTracker

    Parameters
    ----------

    other : QCanvasImageTracker
      Passed on as a value: Qt reads the C++ QCanvasImageTracker, which stays
      Python's own.
    """
    #  QCanvasImageTracker::QCanvasImageTracker(const QCanvasImageTracker
    #      &other)
    self._noteCreation(QCanvasImageTracker, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN19QCanvasImageTrackerC1ERKS_',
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

  @overload(int, QCanvasImage)
  def insert(self, key: int, image: QCanvasImage) -> None:
    """
    Calls Qt's 'void QCanvasImageTracker::insert(qint64 key, const
    QCanvasImage &image)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvasimagetracker.html#insert

    Parameters
    ----------

    key : int
      Passed on as it is.

    image : QCanvasImage
      Passed on as a value: Qt reads the C++ QCanvasImage, which stays
      Python's own.
    """
    #  void QCanvasImageTracker::insert(qint64 key, const QCanvasImage
    #      &image)
    self.uglySide.call(
        'ritual_ZN19QCanvasImageTracker6insertExRK12QCanvasImage',
        key, self._valueOf(image),
    )

  def removeTemporaryResources(self) -> None:
    """
    Calls Qt's 'void QCanvasImageTracker::removeTemporaryResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagetracker.html#removeTemporaryResources
    """
    #  void QCanvasImageTracker::removeTemporaryResources()
    self.uglySide.call(
        'ritual_ZN19QCanvasImageTracker24removeTemporaryResourcesEv',
    )

  @overload(int)
  def removeTextureId(self, imageId: int) -> None:
    """
    Calls Qt's 'void QCanvasImageTracker::removeTextureId(int imageId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagetracker.html#removeTextureId

    Parameters
    ----------

    imageId : int
      Passed on as it is.
    """
    #  void QCanvasImageTracker::removeTextureId(int imageId)
    self.uglySide.call(
        'ritual_ZN19QCanvasImageTracker15removeTextureIdEi', imageId,
    )

  @overload(int)
  def markTextureIdUsed(self, imageId: int) -> None:
    """
    Calls Qt's 'void QCanvasImageTracker::markTextureIdUsed(int imageId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasimagetracker.html#markTextureIdUsed

    Parameters
    ----------

    imageId : int
      Passed on as it is.
    """
    #  void QCanvasImageTracker::markTextureIdUsed(int imageId)
    self.uglySide.call(
        'ritual_ZN19QCanvasImageTracker17markTextureIdUsedEi', imageId,
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QCanvasImageTracker::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvasimagetracker.html#clear
    """
    #  void QCanvasImageTracker::clear()
    self.uglySide.call('ritual_ZN19QCanvasImageTracker5clearEv')

  @staticmethod
  def handleRemoveTextures(*__, **_) -> Never:
    """
    Qt's 'void QCanvasImageTracker::handleRemoveTextures()': leans on
    'QCPainterRhiRenderer::renderDeleteTexture(int)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCanvasImageTracker.handleRemoveTextures' has no cute function "
        "yet. Qt's 'void QCanvasImageTracker::handleRemoveTextures()': "
        "leans on 'QCPainterRhiRenderer::renderDeleteTexture(int)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
