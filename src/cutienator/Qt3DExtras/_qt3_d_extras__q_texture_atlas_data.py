"""
Qt3DExtras::QTextureAtlasData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qtextureatlas_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QTextureAtlasData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QImage
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray


class QTextureAtlasData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DExtras::QTextureAtlasData: a plain Python object
  standing in front of one C++ Qt3DExtras::QTextureAtlasData.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QTextureAtlasData that has a ritual and
  that Python can call so far, 4 names in all: 'width', 'height', 'addImage',
  'createUpdatedImageData'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Qt3DExtras::QTextureAtlasData that
  Python can read are attributes, 2 in all: 'm_image', 'm_updates'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DExtras::QTextureAtlasData::~QTextureAtlasData()': the
    destructor: Python never removes a C++ Qt3DExtras::QTextureAtlasData.

  What to expect
  --------------

  - The C++ Qt3DExtras::QTextureAtlasData is created at the first use, not by
    'Qt3DExtras::QTextureAtlasData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QTextureAtlasData.
  """

  #  The classes Qt writes inside Qt3DExtras::QTextureAtlasData, each a class
  #  in here as in C++.

  class Update(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DExtras::QTextureAtlasData::Update: a plain
    Python object standing in front of one C++
    Qt3DExtras::QTextureAtlasData::Update.

    C++ hands a Qt3DExtras::QTextureAtlasData::Update around as a copy, so
    every C++ Qt3DExtras::QTextureAtlasData::Update behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DExtras::QTextureAtlasData::Update yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    Qt3DExtras::QTextureAtlasData::Update that Python can read are
    attributes, 2 in all: 'textureInfo', 'image'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DExtras::QTextureAtlasData::Update::~Update()': the
      destructor: Python removes its C++
      Qt3DExtras::QTextureAtlasData::Update by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ Qt3DExtras::QTextureAtlasData::Update is created at the first
      use, not by 'Qt3DExtras::QTextureAtlasData::Update(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DExtras::QTextureAtlasData::Update back gives a
      copy the ritual made for Python, in a new cute
      Qt3DExtras::QTextureAtlasData::Update.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DExtras::QTextureAtlasData::Update'

    #  Qt's '~Qt3DExtras::QTextureAtlasData::Update()'. Naming it makes this
    #  a value class: Python owns every C++
    #  Qt3DExtras::QTextureAtlasData::Update behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN10Qt3DExtras17QTextureAtlasData6UpdateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DExtras::QTextureAtlasData::Update, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    textureInfo = Field()
    image = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @textureInfo.GET
    def _getTextureInfo(self) -> Qt3DExtras.AtlasTexture:
      """
      Reads Qt's data member 'Qt3DExtras::AtlasTexture
      Qt3DExtras::QTextureAtlasData::Update::textureInfo' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DExtras::QTextureAtlasData::Update. It keeps this
      object alive while it is held.
      """
      #  reads the data member AtlasTexture
      #      Qt3DExtras::QTextureAtlasData::Update::textureInfo
      address = self.uglySide.call(
          'ritual_get_10Qt3DExtras17QTextureAtlasData6Update11textureInfo',
      )
      return Qt3DExtras.AtlasTexture._cuteInside(address, self)

    @image.GET
    def _getImage(self) -> QImage:
      """
      Reads Qt's data member 'QImage
      Qt3DExtras::QTextureAtlasData::Update::image' in place: what it gives
      stands for the member itself, and a change made through it changes this
      Qt3DExtras::QTextureAtlasData::Update. It keeps this object alive while
      it is held.
      """
      #  reads the data member QImage
      #      Qt3DExtras::QTextureAtlasData::Update::image
      address = self.uglySide.call(
          'ritual_get_10Qt3DExtras17QTextureAtlasData6Update5image',
      )
      from ..QtGui import QImage
      return QImage._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @textureInfo.SET
    def _setTextureInfo(self, value: Qt3DExtras.AtlasTexture) -> None:
      """
      Writes Qt's data member 'Qt3DExtras::AtlasTexture
      Qt3DExtras::QTextureAtlasData::Update::textureInfo'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DExtras.AtlasTexture):
        raise TypeException('textureInfo', value, Qt3DExtras.AtlasTexture)
      #  writes the data member AtlasTexture
      #      Qt3DExtras::QTextureAtlasData::Update::textureInfo
      self.uglySide.call(
          'ritual_set_10Qt3DExtras17QTextureAtlasData6Update11textureInfo',
          self._valueOf(value),
      )

    @image.SET
    def _setImage(self, value: QImage) -> None:
      """
      Writes Qt's data member 'QImage
      Qt3DExtras::QTextureAtlasData::Update::image'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QImage
      if not isinstance(value, QImage):
        raise TypeException('image', value, QImage)
      #  writes the data member QImage
      #      Qt3DExtras::QTextureAtlasData::Update::image
      self.uglySide.call(
          'ritual_set_10Qt3DExtras17QTextureAtlasData6Update5image',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Update:
      """
      Gives a new Qt3DExtras::QTextureAtlasData::Update made by Qt's copy
      constructor: a C++ Qt3DExtras::QTextureAtlasData::Update of its own,
      which Python owns, holding what this one holds.
      """
      return QTextureAtlasData.Update(self)

    def __deepcopy__(self, memo: dict) -> Update:
      """As '__copy__': C++ copies a Qt3DExtras::QTextureAtlasData::Update whole."""
      return QTextureAtlasData.Update(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DExtras::QTextureAtlasData::Update::Update()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dextras-qtextureatlasdata-update.html#Update
      """
      #  Qt3DExtras::QTextureAtlasData::Update::Update()
      self._noteCreation(QTextureAtlasData.Update, lambda: Rituals.callFrom(
          'Qt3DExtras',
          'ritual_ZN10Qt3DExtras17QTextureAtlasData6UpdateC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QTextureAtlasData.Update) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DExtras::QTextureAtlasData::Update::Update(const
      Qt3DExtras::QTextureAtlasData::Update &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dextras-qtextureatlasdata-update.html#Update

      Parameters
      ----------

      other : QTextureAtlasData.Update
        Passed on as a value: Qt reads the C++
        Qt3DExtras::QTextureAtlasData::Update, which stays Python's own.
      """
      #  Qt3DExtras::QTextureAtlasData::Update::Update(const
      #      Qt3DExtras::QTextureAtlasData::Update &other)
      self._noteCreation(QTextureAtlasData.Update, lambda: Rituals.callFrom(
          'Qt3DExtras',
          'ritual_ZN10Qt3DExtras17QTextureAtlasData6UpdateC1ERKS1_',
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

  #  Qt's 'QList<Qt3DExtras::QTextureAtlasData::Update>': the list of
  #  Qt3DExtras::QTextureAtlasData::Update, which 'QList[Update]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  Qt3DExtras::QTextureAtlasData::Update.
  QList.createSpecialization(
      Update, 'value',
      make='ritual_list_make_Qt3DExtras__QTextureAtlasData__Update',
      add='ritual_list_add_Qt3DExtras__QTextureAtlasData__Update',
      size='ritual_list_size_Qt3DExtras__QTextureAtlasData__Update',
      at='ritual_list_at_Qt3DExtras__QTextureAtlasData__Update',
      drop='ritual_list_drop_Qt3DExtras__QTextureAtlasData__Update',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QTextureAtlasData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QTextureAtlasData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_image = Field()
  m_updates = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_image.GET
  def _getM_image(self) -> QImage:
    """
    Reads Qt's data member 'QImage Qt3DExtras::QTextureAtlasData::m_image' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DExtras::QTextureAtlasData. It keeps this
    object alive while it is held.
    """
    #  reads the data member QImage Qt3DExtras::QTextureAtlasData::m_image
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras17QTextureAtlasData7m_image',
    )
    return QImage._cuteInside(address, self)

  @m_updates.GET
  def _getM_updates(self) -> QList[Update]:
    """
    Reads Qt's data member 'QList<Qt3DExtras::QTextureAtlasData::Update>
    Qt3DExtras::QTextureAtlasData::m_updates' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DExtras::QTextureAtlasData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Update>
    #      Qt3DExtras::QTextureAtlasData::m_updates
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras17QTextureAtlasData9m_updates',
    )
    return QList[Qt3DExtras.QTextureAtlasData.Update]._cuteInside(address, self)

  def width(self) -> int:
    """
    Calls Qt's 'int Qt3DExtras::QTextureAtlasData::width() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtextureatlasdata.html#width
    """
    #  int Qt3DExtras::QTextureAtlasData::width() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DExtras17QTextureAtlasData5widthEv',
    )

  def height(self) -> int:
    """
    Calls Qt's 'int Qt3DExtras::QTextureAtlasData::height() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtextureatlasdata.html#height
    """
    #  int Qt3DExtras::QTextureAtlasData::height() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DExtras17QTextureAtlasData6heightEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_image.SET
  def _setM_image(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage Qt3DExtras::QTextureAtlasData::m_image'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QImage):
      raise TypeException('m_image', value, QImage)
    #  writes the data member QImage Qt3DExtras::QTextureAtlasData::m_image
    self.uglySide.call(
        'ritual_set_10Qt3DExtras17QTextureAtlasData7m_image',
        self._valueOf(value),
    )

  @m_updates.SET
  def _setM_updates(self, value: QList[Update]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DExtras::QTextureAtlasData::Update>
    Qt3DExtras::QTextureAtlasData::m_updates'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DExtras.QTextureAtlasData.Update](value)
    if not isinstance(value, QList[Qt3DExtras.QTextureAtlasData.Update]):
      raise TypeException(
          'm_updates', value, QList[Qt3DExtras.QTextureAtlasData.Update])
    #  writes the data member QList<Update>
    #      Qt3DExtras::QTextureAtlasData::m_updates
    self.uglySide.call(
        'ritual_set_10Qt3DExtras17QTextureAtlasData9m_updates',
        self._valueOf(value),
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

  @overload(int, int, QImage.Format)
  def __init__(self, w: int, h: int, fmt: QImage.Format) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::QTextureAtlasData::QTextureAtlasData(int w, int h,
    QImage::Format fmt)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtextureatlasdata.html

    Parameters
    ----------

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    fmt : QImage.Format
      Passed on as its number.
    """
    #  Qt3DExtras::QTextureAtlasData::QTextureAtlasData(int w, int h,
    #      QImage::Format fmt)
    self._noteCreation(QTextureAtlasData, lambda: Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras17QTextureAtlasDataC1EiiN6QImage6FormatE',
        w, h, fmt.value,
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

  @overload(WAIT['Qt3DExtras.AtlasTexture'], QImage)
  def addImage(
      self,
      texture: Qt3DExtras.AtlasTexture,
      image: QImage,
  ) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QTextureAtlasData::addImage(const
    AtlasTexture &texture, const QImage &image)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtextureatlasdata.html#addImage

    Parameters
    ----------

    texture : Qt3DExtras.AtlasTexture
      Passed on as a value: Qt reads the C++ Qt3DExtras::AtlasTexture, which
      stays Python's own.

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void Qt3DExtras::QTextureAtlasData::addImage(const AtlasTexture
    #      &texture, const QImage &image)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras17QTextureAtlasData8addImageERKNS_12AtlasText'
        'ureERK6QImage',
        self._valueOf(texture), self._valueOf(image),
    )

  def createUpdatedImageData(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    Qt3DExtras::QTextureAtlasData::createUpdatedImageData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtextureatlasdata.html

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray Qt3DExtras::QTextureAtlasData::createUpdatedImageData()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras17QTextureAtlasData22createUpdatedImageDataEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)
