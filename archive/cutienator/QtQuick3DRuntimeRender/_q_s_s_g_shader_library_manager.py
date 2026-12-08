"""
QSSGShaderLibraryManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderlibrarymanager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderLibraryManager to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QSet
from ..QtQuick3DUtils import QQsbCollection
from . import QSSGShaderCache

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QByteArray
  from . import QSSGCustomShaderMetaData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QSSGCustomShaderMetaData = WAIT['QSSGCustomShaderMetaData']


class QSSGShaderLibraryManager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderLibraryManager: a plain Python object
  standing in front of one C++ QSSGShaderLibraryManager.

  What exists
  -----------

  Every function of Qt's QSSGShaderLibraryManager that has a ritual and that
  Python can call so far, 8 names in all: 'getShaderCodeLibraryDirectory',
  'getParticleShaderEntries', 'setShaderSource',
  'loadPregeneratedShaderInfo', 'resolveIncludeFiles', 'getIncludeContents',
  'getShaderSource', 'getShaderMetaData'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QSSGShaderLibraryManager that
  Python can read are attributes, 5 in all: 'm_expandedFiles', 'm_metadata',
  'm_vertShader', 'm_fragShader', 'm_preGeneratedShaderEntries'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderLibraryManager::~QSSGShaderLibraryManager()': the
    destructor: Python never removes a C++ QSSGShaderLibraryManager.
  - Qt's 'bool QSSGShaderLibraryManager::compare(const
    QSSGShaderDefaultMaterialKey &key1, const QSSGShaderDefaultMaterialKey
    &key2)': names 'QSSGShaderDefaultMaterialKey', which has no cute class
    yet.

  What has no ritual
  ------------------

  3 of the 14 functions Qt declares: 2 forbidden; 1 cannot be called and
  cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QSSGShaderLibraryManager is created at the first use, not by
    'QSSGShaderLibraryManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGShaderLibraryManager.
  - Each name of Qt's QSSGShaderLibraryManager that has no cute function yet,
    'compare', 'setShaderCodeLibraryVersion', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def getShaderCodeLibraryDirectory() -> str:
    """
    Calls Qt's 'QString
    QSSGShaderLibraryManager::getShaderCodeLibraryDirectory()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlibrarymanager.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSSGShaderLibraryManager::getShaderCodeLibraryDirectory()
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN24QSSGShaderLibraryManager29getShaderCodeLibraryDirectory'
        'Ev',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderLibraryManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGShaderLibraryManager, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_expandedFiles = Field()
  m_metadata = Field()
  m_vertShader = Field()
  m_fragShader = Field()
  m_preGeneratedShaderEntries = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_expandedFiles.GET
  def _getM_expandedFiles(self) -> QHash[QByteArray, QByteArray]:
    """
    Reads Qt's data member 'QSSGShaderLibraryManager::TPathDataMap
    QSSGShaderLibraryManager::m_expandedFiles' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGShaderLibraryManager. It keeps this object alive while it is held.
    """
    #  reads the data member TPathDataMap
    #      QSSGShaderLibraryManager::m_expandedFiles
    address = self.uglySide.call(
        'ritual_get_24QSSGShaderLibraryManager15m_expandedFiles',
    )
    from ..QtCore import QByteArray
    return QHash[QByteArray, QByteArray]._cuteInside(address, self)

  @m_metadata.GET
  def _getM_metadata(self) -> QHash[QByteArray, QSSGCustomShaderMetaData]:
    """
    Reads Qt's data member 'QHash<QByteArray, QSSGCustomShaderMetaData>
    QSSGShaderLibraryManager::m_metadata' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGShaderLibraryManager. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QByteArray, QSSGCustomShaderMetaData>
    #      QSSGShaderLibraryManager::m_metadata
    address = self.uglySide.call(
        'ritual_get_24QSSGShaderLibraryManager10m_metadata',
    )
    from . import QSSGCustomShaderMetaData
    return QHash[QByteArray, QSSGCustomShaderMetaData]._cuteInside(address, self)

  @m_vertShader.GET
  def _getM_vertShader(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGShaderLibraryManager::m_vertShader' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGShaderLibraryManager. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QSSGShaderLibraryManager::m_vertShader
    address = self.uglySide.call(
        'ritual_get_24QSSGShaderLibraryManager12m_vertShader',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_fragShader.GET
  def _getM_fragShader(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGShaderLibraryManager::m_fragShader' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGShaderLibraryManager. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QSSGShaderLibraryManager::m_fragShader
    address = self.uglySide.call(
        'ritual_get_24QSSGShaderLibraryManager12m_fragShader',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_preGeneratedShaderEntries.GET
  def _getM_preGeneratedShaderEntries(self) -> QSet[QQsbCollection.Entry]:
    """
    Reads Qt's data member 'QQsbCollection::EntryMap
    QSSGShaderLibraryManager::m_preGeneratedShaderEntries' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGShaderLibraryManager. It keeps this object alive while it is
    held.
    """
    #  reads the data member QQsbCollection::EntryMap
    #      QSSGShaderLibraryManager::m_preGeneratedShaderEntries
    address = self.uglySide.call(
        'ritual_get_24QSSGShaderLibraryManager27m_preGeneratedShaderEntries',
    )
    return QSet[QQsbCollection.Entry]._cuteInside(address, self)

  def getParticleShaderEntries(self) -> QSet[QQsbCollection.Entry]:
    """
    Calls Qt's 'QQsbCollection::EntryMap
    QSSGShaderLibraryManager::getParticleShaderEntries() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlibrarymanager.html

    Returns
    -------

    QSet[QQsbCollection.Entry]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QQsbCollection::EntryMap
    #      QSSGShaderLibraryManager::getParticleShaderEntries() const
    address = self.uglySide.call(
        'ritual_ZNK24QSSGShaderLibraryManager24getParticleShaderEntriesEv',
    )
    return QSet[QQsbCollection.Entry]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_expandedFiles.SET
  def _setM_expandedFiles(
      self,
      value: QHash[QByteArray, QByteArray],
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderLibraryManager::TPathDataMap
    QSSGShaderLibraryManager::m_expandedFiles'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QHash[QByteArray, QByteArray](value)
    if not isinstance(value, QHash[QByteArray, QByteArray]):
      raise TypeException(
          'm_expandedFiles', value, QHash[QByteArray, QByteArray])
    #  writes the data member TPathDataMap
    #      QSSGShaderLibraryManager::m_expandedFiles
    self.uglySide.call(
        'ritual_set_24QSSGShaderLibraryManager15m_expandedFiles',
        self._valueOf(value),
    )

  @m_metadata.SET
  def _setM_metadata(
      self,
      value: QHash[QByteArray, QSSGCustomShaderMetaData],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QByteArray, QSSGCustomShaderMetaData>
    QSSGShaderLibraryManager::m_metadata'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGCustomShaderMetaData
    if isinstance(value, (list, tuple)):
      value = QHash[QByteArray, QSSGCustomShaderMetaData](value)
    if not isinstance(value, QHash[QByteArray, QSSGCustomShaderMetaData]):
      raise TypeException(
          'm_metadata', value, QHash[QByteArray, QSSGCustomShaderMetaData])
    #  writes the data member QHash<QByteArray, QSSGCustomShaderMetaData>
    #      QSSGShaderLibraryManager::m_metadata
    self.uglySide.call(
        'ritual_set_24QSSGShaderLibraryManager10m_metadata',
        self._valueOf(value),
    )

  @m_vertShader.SET
  def _setM_vertShader(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGShaderLibraryManager::m_vertShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_vertShader', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGShaderLibraryManager::m_vertShader
    self.uglySide.call(
        'ritual_set_24QSSGShaderLibraryManager12m_vertShader',
        self._valueOf(value),
    )

  @m_fragShader.SET
  def _setM_fragShader(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGShaderLibraryManager::m_fragShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_fragShader', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGShaderLibraryManager::m_fragShader
    self.uglySide.call(
        'ritual_set_24QSSGShaderLibraryManager12m_fragShader',
        self._valueOf(value),
    )

  @m_preGeneratedShaderEntries.SET
  def _setM_preGeneratedShaderEntries(
      self,
      value: QSet[QQsbCollection.Entry],
  ) -> None:
    """
    Writes Qt's data member 'QQsbCollection::EntryMap
    QSSGShaderLibraryManager::m_preGeneratedShaderEntries'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QQsbCollection.Entry](value)
    if not isinstance(value, QSet[QQsbCollection.Entry]):
      raise TypeException(
          'm_preGeneratedShaderEntries', value, QSet[QQsbCollection.Entry])
    #  writes the data member QQsbCollection::EntryMap
    #      QSSGShaderLibraryManager::m_preGeneratedShaderEntries
    self.uglySide.call(
        'ritual_set_24QSSGShaderLibraryManager27m_preGeneratedShaderEntries',
        self._valueOf(value),
    )

  @overload(
      QByteArray, QSSGShaderCache.ShaderType, QByteArray,
      QSSGCustomShaderMetaData,
  )
  def setShaderSource(
      self,
      inShaderPathKey: QByteArray,
      type: QSSGShaderCache.ShaderType,
      inSource: QByteArray,
      meta: QSSGCustomShaderMetaData,
  ) -> None:
    """
    Calls Qt's 'void QSSGShaderLibraryManager::setShaderSource(const
    QByteArray &inShaderPathKey, QSSGShaderCache::ShaderType type, const
    QByteArray &inSource, const QSSGCustomShaderMetaData &meta)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlibrarymanager.html#setShaderSource

    Parameters
    ----------

    inShaderPathKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QSSGShaderCache.ShaderType
      Passed on as its number.

    inSource : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    meta : QSSGCustomShaderMetaData
      Passed on as a value: Qt reads the C++ QSSGCustomShaderMetaData, which
      stays Python's own.
    """
    #  void QSSGShaderLibraryManager::setShaderSource(const QByteArray
    #      &inShaderPathKey, QSSGShaderCache::ShaderType type, const
    #      QByteArray &inSource, const QSSGCustomShaderMetaData &meta)
    self.uglySide.call(
        'ritual_ZN24QSSGShaderLibraryManager15setShaderSourceERK10QByteArra'
        'yN15QSSGShaderCache10ShaderTypeES2_RK24QSSGCustomShaderMetaData',
        self._valueOf(inShaderPathKey), type.value, self._valueOf(inSource),
        self._valueOf(meta),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderLibraryManager::QSSGShaderLibraryManager()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlibrarymanager.html
    """
    #  QSSGShaderLibraryManager::QSSGShaderLibraryManager()
    self._noteCreation(QSSGShaderLibraryManager, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN24QSSGShaderLibraryManagerC1Ev',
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

  def loadPregeneratedShaderInfo(self) -> None:
    """
    Calls Qt's 'void QSSGShaderLibraryManager::loadPregeneratedShaderInfo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlibrarymanager.html
    """
    #  void QSSGShaderLibraryManager::loadPregeneratedShaderInfo()
    self.uglySide.call(
        'ritual_ZN24QSSGShaderLibraryManager26loadPregeneratedShaderInfoEv',
    )

  @overload(QByteArray, QByteArray)
  def resolveIncludeFiles(
      self,
      theReadBuffer: QByteArray,
      inMaterialInfoString: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QSSGShaderLibraryManager::resolveIncludeFiles(QByteArray
    &theReadBuffer, const QByteArray &inMaterialInfoString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlibrarymanager.html#resolveIncludeFiles

    Parameters
    ----------

    theReadBuffer : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inMaterialInfoString : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGShaderLibraryManager::resolveIncludeFiles(QByteArray
    #      &theReadBuffer, const QByteArray &inMaterialInfoString)
    self.uglySide.call(
        'ritual_ZN24QSSGShaderLibraryManager19resolveIncludeFilesER10QByteA'
        'rrayRKS0_',
        self._addressOf(theReadBuffer), self._valueOf(inMaterialInfoString),
    )

  @overload(QByteArray)
  def getIncludeContents(self, inShaderPathKey: QByteArray) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSSGShaderLibraryManager::getIncludeContents(const
    QByteArray &inShaderPathKey)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlibrarymanager.html#getIncludeContents

    Parameters
    ----------

    inShaderPathKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSSGShaderLibraryManager::getIncludeContents(const
    #      QByteArray &inShaderPathKey)
    address = self.uglySide.call(
        'ritual_ZN24QSSGShaderLibraryManager18getIncludeContentsERK10QByteA'
        'rray',
        self._valueOf(inShaderPathKey),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QByteArray, QSSGShaderCache.ShaderType)
  def getShaderSource(
      self,
      inShaderPathKey: QByteArray,
      type: QSSGShaderCache.ShaderType,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSSGShaderLibraryManager::getShaderSource(const
    QByteArray &inShaderPathKey, QSSGShaderCache::ShaderType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlibrarymanager.html#getShaderSource

    Parameters
    ----------

    inShaderPathKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QSSGShaderCache.ShaderType
      Passed on as its number.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSSGShaderLibraryManager::getShaderSource(const QByteArray
    #      &inShaderPathKey, QSSGShaderCache::ShaderType type)
    address = self.uglySide.call(
        'ritual_ZN24QSSGShaderLibraryManager15getShaderSourceERK10QByteArra'
        'yN15QSSGShaderCache10ShaderTypeE',
        self._valueOf(inShaderPathKey), type.value,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QByteArray, QSSGShaderCache.ShaderType)
  def getShaderMetaData(
      self,
      inShaderPathKey: QByteArray,
      type: QSSGShaderCache.ShaderType,
  ) -> QSSGCustomShaderMetaData:
    """
    Calls Qt's 'QSSGCustomShaderMetaData
    QSSGShaderLibraryManager::getShaderMetaData(const QByteArray
    &inShaderPathKey, QSSGShaderCache::ShaderType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlibrarymanager.html#getShaderMetaData

    Parameters
    ----------

    inShaderPathKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QSSGShaderCache.ShaderType
      Passed on as its number.

    Returns
    -------

    QSSGCustomShaderMetaData
      A new cute QSSGCustomShaderMetaData around the copy Qt gave back.
      Python owns it.
    """
    #  QSSGCustomShaderMetaData
    #      QSSGShaderLibraryManager::getShaderMetaData(const QByteArray
    #      &inShaderPathKey, QSSGShaderCache::ShaderType type)
    address = self.uglySide.call(
        'ritual_ZN24QSSGShaderLibraryManager17getShaderMetaDataERK10QByteAr'
        'rayN15QSSGShaderCache10ShaderTypeE',
        self._valueOf(inShaderPathKey), type.value,
    )
    from . import QSSGCustomShaderMetaData
    return QSSGCustomShaderMetaData._cuteOwning(address)

  @staticmethod
  def compare(*__, **_) -> Never:
    """
    Qt's 'bool QSSGShaderLibraryManager::compare(const
    QSSGShaderDefaultMaterialKey &key1, const QSSGShaderDefaultMaterialKey
    &key2)': names 'QSSGShaderDefaultMaterialKey', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QSSGShaderLibraryManager.compare' has no cute function yet. Qt's "
        "'bool QSSGShaderLibraryManager::compare(const "
        "QSSGShaderDefaultMaterialKey &key1, const "
        "QSSGShaderDefaultMaterialKey &key2)': names "
        "'QSSGShaderDefaultMaterialKey', which has no cute class yet.")

  @staticmethod
  def setShaderCodeLibraryVersion(*__, **_) -> Never:
    """
    Qt's 'void QSSGShaderLibraryManager::setShaderCodeLibraryVersion(const
    QByteArray &version)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSSGShaderLibraryManager.setShaderCodeLibraryVersion' has no cute "
        "function yet. Qt's 'void "
        "QSSGShaderLibraryManager::setShaderCodeLibraryVersion(const "
        "QByteArray &version)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
