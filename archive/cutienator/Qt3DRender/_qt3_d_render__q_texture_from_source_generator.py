"""
Qt3DRender::QTextureFromSourceGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qtexture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::QTextureFromSourceGenerator to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QUrl

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextureFromSourceGenerator(Qt3DRender.QTextureGenerator):
  """
  The cute side of Qt's Qt3DRender::QTextureFromSourceGenerator: a plain
  Python object standing in front of one C++
  Qt3DRender::QTextureFromSourceGenerator.

  It is built on the cute 'Qt3DRender::QTextureGenerator', as Qt's
  Qt3DRender::QTextureFromSourceGenerator is built on Qt's
  Qt3DRender::QTextureGenerator, and has everything that class has. Qt's
  Qt3DRender::QTextureFromSourceGenerator is built on Qt's
  QEnableSharedFromThis<QTextureFromSourceGenerator> as well, which is not
  reflected.

  C++ hands a Qt3DRender::QTextureFromSourceGenerator around as a copy, so
  every C++ Qt3DRender::QTextureFromSourceGenerator behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QTextureFromSourceGenerator that has a
  ritual and that Python can call so far, 6 names in all: '__call__',
  '__eq__', 'status', 'id', 'url', 'isMirrored'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's Qt3DRender::QTextureFromSourceGenerator that
  Python can read are attributes, 7 in all: 'm_url', 'm_status',
  'm_mirrored', 'm_sourceData', 'm_texture', 'm_engine', 'm_format'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::QTextureFromSourceGenerator::~QTextureFromSourceGenerator(
    )': the destructor: Python removes its C++
    Qt3DRender::QTextureFromSourceGenerator by it, and has no other use for
    it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 leans on 'Qt3DRender.

  What to expect
  --------------

  - The C++ Qt3DRender::QTextureFromSourceGenerator is created at the first
    use, not by 'Qt3DRender::QTextureFromSourceGenerator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QTextureFromSourceGenerator back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::QTextureFromSourceGenerator.
  - Each name of Qt's Qt3DRender::QTextureFromSourceGenerator that has no
    cute function yet, '__init__', holds a function that raises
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
  __qt_class__ = 'Qt3DRender::QTextureFromSourceGenerator'

  #  Qt's '~Qt3DRender::QTextureFromSourceGenerator()'. Naming it makes this
  #  a value class: Python owns every C++
  #  Qt3DRender::QTextureFromSourceGenerator behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN10Qt3DRender27QTextureFromSourceGeneratorD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QTextureFromSourceGenerator, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_url = Field()
  m_status = Field()
  m_mirrored = Field()
  m_sourceData = Field()
  m_texture = Field()
  m_engine = Field()
  m_format = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_url.GET
  def _getM_url(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    Qt3DRender::QTextureFromSourceGenerator::m_url' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QTextureFromSourceGenerator. It keeps this object alive while
    it is held.
    """
    #  reads the data member QUrl
    #      Qt3DRender::QTextureFromSourceGenerator::m_url
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender27QTextureFromSourceGenerator5m_url',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_status.GET
  def _getM_status(self) -> Qt3DRender.QAbstractTexture.Status:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::Status
    Qt3DRender::QTextureFromSourceGenerator::m_status'.
    """
    #  reads the data member QAbstractTexture::Status
    #      Qt3DRender::QTextureFromSourceGenerator::m_status
    return Qt3DRender.QAbstractTexture.Status(self.uglySide.call(
        'ritual_get_10Qt3DRender27QTextureFromSourceGenerator8m_status',
    ))

  @m_mirrored.GET
  def _getM_mirrored(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QTextureFromSourceGenerator::m_mirrored'.
    """
    #  reads the data member bool
    #      Qt3DRender::QTextureFromSourceGenerator::m_mirrored
    return self.uglySide.call(
        'ritual_get_10Qt3DRender27QTextureFromSourceGenerator10m_mirrored',
    )

  @m_sourceData.GET
  def _getM_sourceData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QTextureFromSourceGenerator::m_sourceData' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QTextureFromSourceGenerator. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QTextureFromSourceGenerator::m_sourceData
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender27QTextureFromSourceGenerator12m_sourceData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_texture.GET
  def _getM_texture(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QTextureFromSourceGenerator::m_texture' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QTextureFromSourceGenerator. It keeps this object alive
    while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::QTextureFromSourceGenerator::m_texture
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender27QTextureFromSourceGenerator9m_texture',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_engine.GET
  def _getM_engine(self) -> Optional[Qt3DCore.QAspectEngine]:
    """
    Reads Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DRender::QTextureFromSourceGenerator::m_engine'.
    """
    #  reads the data member Qt3DCore::QAspectEngine *
    #      Qt3DRender::QTextureFromSourceGenerator::m_engine
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender27QTextureFromSourceGenerator8m_engine',
    )
    return Qt3DCore.QAspectEngine._cuteAt(address)

  @m_format.GET
  def _getM_format(self) -> Qt3DRender.QAbstractTexture.TextureFormat:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::TextureFormat
    Qt3DRender::QTextureFromSourceGenerator::m_format'.
    """
    #  reads the data member QAbstractTexture::TextureFormat
    #      Qt3DRender::QTextureFromSourceGenerator::m_format
    return Qt3DRender.QAbstractTexture.TextureFormat(self.uglySide.call(
        'ritual_get_10Qt3DRender27QTextureFromSourceGenerator8m_format',
    ))

  def status(self) -> Qt3DRender.QAbstractTexture.Status:
    """
    Calls Qt's 'QAbstractTexture::Status
    Qt3DRender::QTextureFromSourceGenerator::status() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtexturefromsourcegenerator.html#status

    Returns
    -------

    Qt3DRender.QAbstractTexture.Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QAbstractTexture.Status(number)' gives.
    """
    #  QAbstractTexture::Status
    #      Qt3DRender::QTextureFromSourceGenerator::status() const
    return Qt3DRender.QAbstractTexture.Status(self.uglySide.call(
        'ritual_ZNK10Qt3DRender27QTextureFromSourceGenerator6statusEv',
    ))

  def id(self) -> int:
    """
    Calls Qt's 'qintptr Qt3DRender::QTextureFromSourceGenerator::id() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtexturefromsourcegenerator.html#id
    """
    #  qintptr Qt3DRender::QTextureFromSourceGenerator::id() const
    ritual = 'ritual_ZNK10Qt3DRender27QTextureFromSourceGenerator2idEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10Qt3DRender27QTextureFromSourceGenerator2idEv'
    return self.uglySide.call(ritual)

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl Qt3DRender::QTextureFromSourceGenerator::url() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtexturefromsourcegenerator.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl Qt3DRender::QTextureFromSourceGenerator::url() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender27QTextureFromSourceGenerator3urlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def isMirrored(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::QTextureFromSourceGenerator::isMirrored()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtexturefromsourcegenerator.html
    """
    #  bool Qt3DRender::QTextureFromSourceGenerator::isMirrored() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender27QTextureFromSourceGenerator10isMirroredEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_url.SET
  def _setM_url(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DRender::QTextureFromSourceGenerator::m_url'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_url', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DRender::QTextureFromSourceGenerator::m_url
    self.uglySide.call(
        'ritual_set_10Qt3DRender27QTextureFromSourceGenerator5m_url',
        self._valueOf(value),
    )

  @m_status.SET
  def _setM_status(self, value: Qt3DRender.QAbstractTexture.Status) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::Status
    Qt3DRender::QTextureFromSourceGenerator::m_status'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.Status):
      raise TypeException(
          'm_status', value, Qt3DRender.QAbstractTexture.Status)
    #  writes the data member QAbstractTexture::Status
    #      Qt3DRender::QTextureFromSourceGenerator::m_status
    self.uglySide.call(
        'ritual_set_10Qt3DRender27QTextureFromSourceGenerator8m_status',
        value.value,
    )

  @m_mirrored.SET
  def _setM_mirrored(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QTextureFromSourceGenerator::m_mirrored'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mirrored', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QTextureFromSourceGenerator::m_mirrored
    self.uglySide.call(
        'ritual_set_10Qt3DRender27QTextureFromSourceGenerator10m_mirrored',
        value,
    )

  @m_sourceData.SET
  def _setM_sourceData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QTextureFromSourceGenerator::m_sourceData'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_sourceData', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QTextureFromSourceGenerator::m_sourceData
    self.uglySide.call(
        'ritual_set_10Qt3DRender27QTextureFromSourceGenerator12m_sourceData',
        self._valueOf(value),
    )

  @m_texture.SET
  def _setM_texture(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QTextureFromSourceGenerator::m_texture'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_texture', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::QTextureFromSourceGenerator::m_texture
    self.uglySide.call(
        'ritual_set_10Qt3DRender27QTextureFromSourceGenerator9m_texture',
        self._valueOf(value),
    )

  @m_engine.SET
  def _setM_engine(self, value: Qt3DCore.QAspectEngine) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DRender::QTextureFromSourceGenerator::m_engine'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAspectEngine, NoneType)):
      raise TypeException(
          'm_engine', value, Qt3DCore.QAspectEngine, NoneType)
    #  writes the data member Qt3DCore::QAspectEngine *
    #      Qt3DRender::QTextureFromSourceGenerator::m_engine
    self.uglySide.call(
        'ritual_set_10Qt3DRender27QTextureFromSourceGenerator8m_engine',
        self._addressOf(value),
    )

  @m_format.SET
  def _setM_format(
      self,
      value: Qt3DRender.QAbstractTexture.TextureFormat,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::TextureFormat
    Qt3DRender::QTextureFromSourceGenerator::m_format'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.TextureFormat):
      raise TypeException(
          'm_format', value, Qt3DRender.QAbstractTexture.TextureFormat)
    #  writes the data member QAbstractTexture::TextureFormat
    #      Qt3DRender::QTextureFromSourceGenerator::m_format
    self.uglySide.call(
        'ritual_set_10Qt3DRender27QTextureFromSourceGenerator8m_format',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __call__(self) -> Optional[Qt3DRender.QTextureData]:
    """
    Calls Qt's 'QTextureDataPtr
    Qt3DRender::QTextureFromSourceGenerator::operator()()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtexturefromsourcegenerator.html

    Returns
    -------

    Optional[Qt3DRender.QTextureData]
      The cute object the QSharedPointer<Qt3DRender::QTextureData> Qt gave
      back points at, which holds a copy of it, so the object lives as long
      as Python holds it; None when it points at none.
    """
    #  QTextureDataPtr Qt3DRender::QTextureFromSourceGenerator::operator()()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender27QTextureFromSourceGeneratorclEv',
    )
    return Qt3DRender.QTextureData._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QTextureFromSourceGenerator__qsp_Qt3DRender_QTextu'
            'reData'))

  @overload(Qt3DRender.QTextureGenerator)
  def __eq__(self, other: Qt3DRender.QTextureGenerator) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::QTextureFromSourceGenerator::operator==(const
    QTextureGenerator &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtexturefromsourcegenerator.html

    Parameters
    ----------

    other : Qt3DRender.QTextureGenerator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool Qt3DRender::QTextureFromSourceGenerator::operator==(const
    #      QTextureGenerator &other) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender27QTextureFromSourceGeneratoreqERKNS_17QText'
        'ureGeneratorE',
        self._addressOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's
      'Qt3DRender::QTextureFromSourceGenerator::QTextureFromSourceGenerator(
      QTextureLoader *textureLoader, Qt3DCore::QAspectEngine *engine,
      Qt3DCore::QNodeId textureId)': leans on
      'Qt3DRender::TextureLoadingHelper::loadTextureData(QIODevice*, QString
      const&, bool, bool)', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    - Qt's
      'Qt3DRender::QTextureFromSourceGenerator::QTextureFromSourceGenerator(
      const QTextureFromSourceGenerator &other)': leans on
      'Qt3DRender::TextureLoadingHelper::loadTextureData(QIODevice*, QString
      const&, bool, bool)', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DRender.QTextureFromSourceGenerator.__init__' has no cute "
        "function yet. Qt's "
        "'Qt3DRender::QTextureFromSourceGenerator::QTextureFromSourceGenerat"
        "or(QTextureLoader *textureLoader, Qt3DCore::QAspectEngine *engine, "
        "Qt3DCore::QNodeId textureId)': leans on "
        "'Qt3DRender::TextureLoadingHelper::loadTextureData(QIODevice*, "
        "QString const&, bool, bool)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken. Qt's "
        "'Qt3DRender::QTextureFromSourceGenerator::QTextureFromSourceGenerat"
        "or(const QTextureFromSourceGenerator &other)': leans on "
        "'Qt3DRender::TextureLoadingHelper::loadTextureData(QIODevice*, "
        "QString const&, bool, bool)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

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
