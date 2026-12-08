"""
Qt3DRender::QImageTextureDataFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qtextureimage_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QImageTextureDataFunctor to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QUrl


class QImageTextureDataFunctor(Qt3DRender.QTextureImageDataGenerator):
  """
  The cute side of Qt's Qt3DRender::QImageTextureDataFunctor: a plain Python
  object standing in front of one C++ Qt3DRender::QImageTextureDataFunctor.

  It is built on the cute 'Qt3DRender::QTextureImageDataGenerator', as Qt's
  Qt3DRender::QImageTextureDataFunctor is built on Qt's
  Qt3DRender::QTextureImageDataGenerator, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QImageTextureDataFunctor that has a
  ritual and that Python can call so far, 5 names in all: '__eq__', 'status',
  'id', 'url', 'isMirrored'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  Qt3DRender::QImageTextureDataFunctor that Python can read are attributes, 4
  in all: 'm_url', 'm_lastModified', 'm_status', 'm_mirrored'; see the
  section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 leans on 'Qt3DRender.

  What to expect
  --------------

  - The C++ Qt3DRender::QImageTextureDataFunctor is created at the first use,
    not by 'Qt3DRender::QImageTextureDataFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QImageTextureDataFunctor.
  - Each name of Qt's Qt3DRender::QImageTextureDataFunctor that has no cute
    function yet, '__init__', holds a function that raises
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
  __qt_class__ = 'Qt3DRender::QImageTextureDataFunctor'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QImageTextureDataFunctor, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_url = Field()
  m_lastModified = Field()
  m_status = Field()
  m_mirrored = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_url.GET
  def _getM_url(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl Qt3DRender::QImageTextureDataFunctor::m_url'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QImageTextureDataFunctor. It keeps
    this object alive while it is held.
    """
    #  reads the data member QUrl Qt3DRender::QImageTextureDataFunctor::m_url
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender24QImageTextureDataFunctor5m_url',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_lastModified.GET
  def _getM_lastModified(self) -> QDateTime:
    """
    Reads Qt's data member 'QDateTime
    Qt3DRender::QImageTextureDataFunctor::m_lastModified' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QImageTextureDataFunctor. It keeps this object alive
    while it is held.
    """
    #  reads the data member QDateTime
    #      Qt3DRender::QImageTextureDataFunctor::m_lastModified
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender24QImageTextureDataFunctor14m_lastModified',
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteInside(address, self)

  @m_status.GET
  def _getM_status(self) -> Qt3DRender.QTextureImage.Status:
    """
    Reads Qt's data member 'Qt3DRender::QTextureImage::Status
    Qt3DRender::QImageTextureDataFunctor::m_status'.
    """
    #  reads the data member QTextureImage::Status
    #      Qt3DRender::QImageTextureDataFunctor::m_status
    return Qt3DRender.QTextureImage.Status(self.uglySide.call(
        'ritual_get_10Qt3DRender24QImageTextureDataFunctor8m_status',
    ))

  @m_mirrored.GET
  def _getM_mirrored(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QImageTextureDataFunctor::m_mirrored'.
    """
    #  reads the data member bool
    #      Qt3DRender::QImageTextureDataFunctor::m_mirrored
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QImageTextureDataFunctor10m_mirrored',
    )

  def status(self) -> Qt3DRender.QTextureImage.Status:
    """
    Calls Qt's 'QTextureImage::Status
    Qt3DRender::QImageTextureDataFunctor::status() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qimagetexturedatafunctor.html#status

    Returns
    -------

    Qt3DRender.QTextureImage.Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QTextureImage.Status(number)' gives.
    """
    #  QTextureImage::Status Qt3DRender::QImageTextureDataFunctor::status()
    #      const
    return Qt3DRender.QTextureImage.Status(self.uglySide.call(
        'ritual_ZNK10Qt3DRender24QImageTextureDataFunctor6statusEv',
    ))

  def id(self) -> int:
    """
    Calls Qt's 'qintptr Qt3DRender::QImageTextureDataFunctor::id() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qimagetexturedatafunctor.html#id
    """
    #  qintptr Qt3DRender::QImageTextureDataFunctor::id() const
    ritual = 'ritual_ZNK10Qt3DRender24QImageTextureDataFunctor2idEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10Qt3DRender24QImageTextureDataFunctor2idEv'
    return self.uglySide.call(ritual)

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl Qt3DRender::QImageTextureDataFunctor::url() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qimagetexturedatafunctor.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl Qt3DRender::QImageTextureDataFunctor::url() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender24QImageTextureDataFunctor3urlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def isMirrored(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::QImageTextureDataFunctor::isMirrored()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qimagetexturedatafunctor.html
    """
    #  bool Qt3DRender::QImageTextureDataFunctor::isMirrored() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender24QImageTextureDataFunctor10isMirroredEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_url.SET
  def _setM_url(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DRender::QImageTextureDataFunctor::m_url'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_url', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DRender::QImageTextureDataFunctor::m_url
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QImageTextureDataFunctor5m_url',
        self._valueOf(value),
    )

  @m_lastModified.SET
  def _setM_lastModified(self, value: QDateTime) -> None:
    """
    Writes Qt's data member 'QDateTime
    Qt3DRender::QImageTextureDataFunctor::m_lastModified'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QDateTime
    if not isinstance(value, QDateTime):
      raise TypeException('m_lastModified', value, QDateTime)
    #  writes the data member QDateTime
    #      Qt3DRender::QImageTextureDataFunctor::m_lastModified
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QImageTextureDataFunctor14m_lastModified',
        self._valueOf(value),
    )

  @m_status.SET
  def _setM_status(self, value: Qt3DRender.QTextureImage.Status) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTextureImage::Status
    Qt3DRender::QImageTextureDataFunctor::m_status'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QTextureImage.Status):
      raise TypeException('m_status', value, Qt3DRender.QTextureImage.Status)
    #  writes the data member QTextureImage::Status
    #      Qt3DRender::QImageTextureDataFunctor::m_status
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QImageTextureDataFunctor8m_status',
        value.value,
    )

  @m_mirrored.SET
  def _setM_mirrored(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QImageTextureDataFunctor::m_mirrored'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mirrored', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QImageTextureDataFunctor::m_mirrored
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QImageTextureDataFunctor10m_mirrored',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt3DRender.QTextureImageDataGenerator)
  def __eq__(self, other: Qt3DRender.QTextureImageDataGenerator) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::QImageTextureDataFunctor::operator==(const
    QTextureImageDataGenerator &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qimagetexturedatafunctor.html

    Parameters
    ----------

    other : Qt3DRender.QTextureImageDataGenerator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool Qt3DRender::QImageTextureDataFunctor::operator==(const
    #      QTextureImageDataGenerator &other) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender24QImageTextureDataFunctoreqERKNS_26QTexture'
        'ImageDataGeneratorE',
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
    Qt's
    'Qt3DRender::QImageTextureDataFunctor::QImageTextureDataFunctor(const
    QUrl &url, bool mirrored)': leans on
    'Qt3DRender::TextureLoadingHelper::loadTextureData(QIODevice*, QString
    const&, bool, bool)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DRender.QImageTextureDataFunctor.__init__' has no cute "
        "function yet. Qt's "
        "'Qt3DRender::QImageTextureDataFunctor::QImageTextureDataFunctor(con"
        "st QUrl &url, bool mirrored)': leans on "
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
