"""
TextureHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/texturehelper_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means TextureHelper to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtGui import QOpenGLFunctions

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QSize
  from ..QtGui import QImage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TextureHelper(QOpenGLFunctions):
  """
  The cute side of Qt's TextureHelper: a plain Python object standing in
  front of one C++ TextureHelper.

  It is built on the cute 'QOpenGLFunctions', as Qt's TextureHelper is built
  on Qt's QOpenGLFunctions, and has everything that class has.

  C++ hands a TextureHelper around as a copy, so every C++ TextureHelper
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's TextureHelper that has a ritual and that Python can
  call so far, 5 names in all: 'createCubeMapTexture',
  'createCursorPositionTexture', 'deleteTexture', 'convertToGLFormat',
  'convertToGLFormatHelper'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's TextureHelper that Python can read are
  attributes, 1 in all: 'm_openGlFunctions_2_1'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'TextureHelper::~TextureHelper()': the destructor: Python removes
    its C++ TextureHelper by it, and has no other use for it.
  - Qt's 'QRgb TextureHelper::qt_gl_convertToGLFormatHelper(QRgb src_pixel,
    GLenum texture_format)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  8 of the 16 functions Qt declares: 7 leans on 'Utils; 1 Qt's library has no
  name for it, and its code in Qt's source does not compile apart from its
  file.

  What to expect
  --------------

  - The C++ TextureHelper is created at the first use, not by
    'TextureHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a TextureHelper back gives a copy the ritual made for
    Python, in a new cute TextureHelper.
  - Each name of Qt's TextureHelper that has no cute function yet,
    'create2DTexture', 'create3DTexture', 'createDepthTexture',
    'createDepthTextureFrameBuffer', 'createGradientTexture',
    'createSelectionTexture', 'createUniformTexture', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'TextureHelper'

  #  Qt's '~TextureHelper()'. Naming it makes this a value class: Python owns
  #  every C++ TextureHelper behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13TextureHelperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's TextureHelper, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_openGlFunctions_2_1 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_openGlFunctions_2_1.GET
  def _getM_openGlFunctions_2_1(self) -> Optional[QOpenGLFunctions_2_1]:
    """
    Reads Qt's data member 'QOpenGLFunctions_2_1 *
    TextureHelper::m_openGlFunctions_2_1'.
    """
    #  reads the data member QOpenGLFunctions_2_1 *
    #      TextureHelper::m_openGlFunctions_2_1
    address = self.uglySide.call(
        'ritual_get_13TextureHelper21m_openGlFunctions_2_1',
    )
    from ..QtOpenGL import QOpenGLFunctions_2_1
    return QOpenGLFunctions_2_1._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_openGlFunctions_2_1.SET
  def _setM_openGlFunctions_2_1(self, value: QOpenGLFunctions_2_1) -> None:
    """
    Writes Qt's data member 'QOpenGLFunctions_2_1 *
    TextureHelper::m_openGlFunctions_2_1'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLFunctions_2_1
    if not isinstance(value, (QOpenGLFunctions_2_1, NoneType)):
      raise TypeException(
          'm_openGlFunctions_2_1', value, QOpenGLFunctions_2_1, NoneType)
    #  writes the data member QOpenGLFunctions_2_1 *
    #      TextureHelper::m_openGlFunctions_2_1
    self.uglySide.call(
        'ritual_set_13TextureHelper21m_openGlFunctions_2_1',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TextureHelper:
    """
    Gives a new TextureHelper made by Qt's copy constructor: a C++
    TextureHelper of its own, which Python owns, holding what this one holds.
    """
    return TextureHelper(self)

  def __deepcopy__(self, memo: dict) -> TextureHelper:
    """As '__copy__': C++ copies a TextureHelper whole."""
    return TextureHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: TextureHelper) -> None:
    """
    Notes what was given, for Qt's 'TextureHelper::TextureHelper(const
    TextureHelper &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/texturehelper.html#TextureHelper

    Parameters
    ----------

    other : TextureHelper
      Passed on as a value: Qt reads the C++ TextureHelper, which stays
      Python's own.
    """
    #  TextureHelper::TextureHelper(const TextureHelper &other)
    self._noteCreation(TextureHelper, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN13TextureHelperC1ERKS_',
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

  @overload(QImage)
  @overload(QImage, bool)
  def createCubeMapTexture(
      self,
      image: QImage,
      useTrilinearFiltering: bool = False,
  ) -> int:
    """
    Calls Qt's 'GLuint TextureHelper::createCubeMapTexture(const QImage
    &image, bool useTrilinearFiltering)'.

    Qt's own words:
    https://doc.qt.io/qt-6/texturehelper.html#createCubeMapTexture

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    useTrilinearFiltering : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  GLuint TextureHelper::createCubeMapTexture(const QImage &image, bool
    #      useTrilinearFiltering)
    return self.uglySide.call(
        'ritual_ZN13TextureHelper20createCubeMapTextureERK6QImageb',
        self._valueOf(image), useTrilinearFiltering,
    )

  @overload(QSize, int)
  def createCursorPositionTexture(
      self,
      size: QSize,
      frameBuffer: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'GLuint TextureHelper::createCursorPositionTexture(const QSize
    &size, GLuint &frameBuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/texturehelper.html#createCursorPositionTexture

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    frameBuffer : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'frameBuffer'.
    """
    #  GLuint TextureHelper::createCursorPositionTexture(const QSize &size,
    #      GLuint &frameBuffer)
    frameBuffer = ctypes.c_uint(frameBuffer)
    given = self.uglySide.call(
        'ritual_ZN13TextureHelper27createCursorPositionTextureERK5QSizeRj',
        self._valueOf(size), ctypes.addressof(frameBuffer),
    )
    return given, frameBuffer.value

  def deleteTexture(self) -> int:
    """
    Calls Qt's 'void TextureHelper::deleteTexture(GLuint *texture)'.

    Qt's own words: https://doc.qt.io/qt-6/texturehelper.html#deleteTexture

    Returns
    -------

    int
      What Qt left in 'texture', in that order.
    """
    #  void TextureHelper::deleteTexture(GLuint *texture)
    texture = ctypes.c_uint()
    self.uglySide.call(
        'ritual_ZN13TextureHelper13deleteTextureEPj',
        ctypes.addressof(texture),
    )
    return texture.value

  @overload(QImage)
  def convertToGLFormat(self, srcImage: QImage) -> QImage:
    """
    Calls Qt's 'QImage TextureHelper::convertToGLFormat(const QImage
    &srcImage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/texturehelper.html#convertToGLFormat

    Parameters
    ----------

    srcImage : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage TextureHelper::convertToGLFormat(const QImage &srcImage)
    address = self.uglySide.call(
        'ritual_ZN13TextureHelper17convertToGLFormatERK6QImage',
        self._valueOf(srcImage),
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  @overload(QImage, QImage, int)
  def convertToGLFormatHelper(
      self,
      dstImage: QImage,
      srcImage: QImage,
      texture_format: int,
  ) -> None:
    """
    Calls Qt's 'void TextureHelper::convertToGLFormatHelper(QImage &dstImage,
    const QImage &srcImage, GLenum texture_format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/texturehelper.html#convertToGLFormatHelper

    Parameters
    ----------

    dstImage : QImage
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    srcImage : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    texture_format : int
      Passed on as it is.
    """
    #  void TextureHelper::convertToGLFormatHelper(QImage &dstImage, const
    #      QImage &srcImage, GLenum texture_format)
    self.uglySide.call(
        'ritual_ZN13TextureHelper23convertToGLFormatHelperER6QImageRKS0_j',
        self._addressOf(dstImage), self._valueOf(srcImage), texture_format,
    )

  @staticmethod
  def create2DTexture(*__, **_) -> Never:
    """
    Qt's 'GLuint TextureHelper::create2DTexture(const QImage &image, bool
    useTrilinearFiltering, bool convert, bool smoothScale, bool clampY)':
    leans on 'Utils::isOpenGLES()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'TextureHelper.create2DTexture' has no cute function yet. Qt's "
        "'GLuint TextureHelper::create2DTexture(const QImage &image, bool "
        "useTrilinearFiltering, bool convert, bool smoothScale, bool "
        "clampY)': leans on 'Utils::isOpenGLES()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def create3DTexture(*__, **_) -> Never:
    """
    Qt's 'GLuint TextureHelper::create3DTexture(const QList<uchar> *data, int
    width, int height, int depth, QImage::Format dataFormat)': leans on
    'Utils::isOpenGLES()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'TextureHelper.create3DTexture' has no cute function yet. Qt's "
        "'GLuint TextureHelper::create3DTexture(const QList<uchar> *data, "
        "int width, int height, int depth, QImage::Format dataFormat)': "
        "leans on 'Utils::isOpenGLES()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def createDepthTexture(*__, **_) -> Never:
    """
    Qt's 'GLuint TextureHelper::createDepthTexture(const QSize &size, GLuint
    textureSize)': leans on 'Utils::isOpenGLES()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'TextureHelper.createDepthTexture' has no cute function yet. Qt's "
        "'GLuint TextureHelper::createDepthTexture(const QSize &size, "
        "GLuint textureSize)': leans on 'Utils::isOpenGLES()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def createDepthTextureFrameBuffer(*__, **_) -> Never:
    """
    Qt's 'GLuint TextureHelper::createDepthTextureFrameBuffer(const QSize
    &size, GLuint &frameBuffer, GLuint textureSize)': leans on
    'Utils::isOpenGLES()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'TextureHelper.createDepthTextureFrameBuffer' has no cute function "
        "yet. Qt's 'GLuint "
        "TextureHelper::createDepthTextureFrameBuffer(const QSize &size, "
        "GLuint &frameBuffer, GLuint textureSize)': leans on "
        "'Utils::isOpenGLES()', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def createGradientTexture(*__, **_) -> Never:
    """
    Qt's 'GLuint TextureHelper::createGradientTexture(const QLinearGradient
    &gradient)': leans on 'Utils::isOpenGLES()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'TextureHelper.createGradientTexture' has no cute function yet. "
        "Qt's 'GLuint TextureHelper::createGradientTexture(const "
        "QLinearGradient &gradient)': leans on 'Utils::isOpenGLES()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def createSelectionTexture(*__, **_) -> Never:
    """
    Qt's 'GLuint TextureHelper::createSelectionTexture(const QSize &size,
    GLuint &frameBuffer, GLuint &depthBuffer)': leans on
    'Utils::isOpenGLES()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'TextureHelper.createSelectionTexture' has no cute function yet. "
        "Qt's 'GLuint TextureHelper::createSelectionTexture(const QSize "
        "&size, GLuint &frameBuffer, GLuint &depthBuffer)': leans on "
        "'Utils::isOpenGLES()', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def createUniformTexture(*__, **_) -> Never:
    """
    Qt's 'GLuint TextureHelper::createUniformTexture(const QColor &color)':
    leans on 'Utils::isOpenGLES()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'TextureHelper.createUniformTexture' has no cute function yet. "
        "Qt's 'GLuint TextureHelper::createUniformTexture(const QColor "
        "&color)': leans on 'Utils::isOpenGLES()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
