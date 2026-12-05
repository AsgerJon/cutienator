"""
QPdfEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpdf_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPdfEnginePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList
from . import QFontEngine, QPaintEnginePrivate, QPdfEngine

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QByteArrayView, QDateTime, QIODevice
  from ..QtCore import QPointF
  from . import QBrush, QColor, QFontSubset, QGradient, QImage
  from . import QLinearGradient, QRadialGradient, QTextItemInt, QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QColor = WAIT['QColor']
  QDateTime = WAIT['QDateTime']
  QFontSubset = WAIT['QFontSubset']
  QGradient = WAIT['QGradient']
  QIODevice = WAIT['QIODevice']
  QImage = WAIT['QImage']
  QLinearGradient = WAIT['QLinearGradient']
  QPointF = WAIT['QPointF']
  QRadialGradient = WAIT['QRadialGradient']
  QTextItemInt = WAIT['QTextItemInt']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPdfEnginePrivate(QPaintEnginePrivate):
  """
  The cute side of Qt's QPdfEnginePrivate: a plain Python object standing in
  front of one C++ QPdfEnginePrivate.

  It is built on the cute 'QPaintEnginePrivate', as Qt's QPdfEnginePrivate is
  built on Qt's QPaintEnginePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPdfEnginePrivate that has a ritual and that Python
  can call so far, 33 names in all: 'q_func', 'requestObject', 'writeHeader',
  'writeTail', 'addImage', 'addConstantAlphaObject', 'addBrushPattern',
  'drawTextItem', 'pageMatrix', 'newPage', 'gradientBrush',
  'generateGradientShader', 'generateLinearGradientShader',
  'generateRadialGradientShader', 'createShadingFunction',
  'colorModelForColor', 'writeColor', 'writeInfo',
  'writeXmpDocumentMetaData', 'writeOutputIntent', 'writePageRoot',
  'writeDestsRoot', 'writeAttachmentRoot', 'writeNamesRoot', 'writeFonts',
  'embedFont', 'calcUserUnit', 'writeImage', 'writePage', 'addXrefEntry',
  'printString', 'write', 'writeCompressed'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QPdfEnginePrivate that Python
  can read are attributes, 45 in all: 'currentObject', 'currentPage',
  'brushOrigin', 'brush', 'pen', 'clips', 'clipEnabled', 'allClipped',
  'hasPen', 'hasBrush', 'simplePen', 'needsTransform', 'opacity',
  'pdfVersion', 'colorModel', 'fonts', 'pdev', 'outDevice', 'ownsDevice',
  'outputFileName', 'title', 'creator', 'author', 'documentId', 'embedFonts',
  'resolution', 'outputIntent', 'm_pageLayout', 'xrefPositions', 'stream',
  'streampos', 'pageRoot', 'namesRoot', 'destsRoot', 'attachmentsRoot',
  'catalog', 'info', 'graphicsState', 'patternColorSpaceRGB',
  'patternColorSpaceGrayscale', 'patternColorSpaceCMYK', 'pages',
  'destCache', 'fileCache', 'xmpDocumentMetadata'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPdfEngine *QPdfEnginePrivate::q_func() const': takes in
    Python what 'QPdfEngine *QPdfEnginePrivate::q_func()' takes.
  - Qt's 'QPdfEnginePrivate::~QPdfEnginePrivate()': the destructor: Python
    never removes a C++ QPdfEnginePrivate.

  What has no ritual
  ------------------

  1 of the 39 functions Qt declares: 1 takes any number of arguments.

  What to expect
  --------------

  - The C++ QPdfEnginePrivate is created at the first use, not by
    'QPdfEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPdfEnginePrivate.
  - Each name of Qt's QPdfEnginePrivate that has no cute function yet,
    'xprintf', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QPdfEnginePrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ColorDomain(CuteNum, scoped=True):
    """
    The enum 'QPdfEnginePrivate::ColorDomain' of Qt, with the 3 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Stroking = Kee[int](0)
    NonStroking = Kee[int](1)
    NonStrokingPattern = Kee[int](2)

  class WriteImageOption(CuteNum, scoped=True):
    """
    The enum 'QPdfEnginePrivate::WriteImageOption' of Qt, with the 4 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Monochrome = Kee[int](0)
    Grayscale = Kee[int](1)
    RGB = Kee[int](2)
    CMYK = Kee[int](3)

  #  The classes Qt writes inside QPdfEnginePrivate, each a class in here as
  #  in C++.

  class AttachmentInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPdfEnginePrivate::AttachmentInfo: a plain Python
    object standing in front of one C++ QPdfEnginePrivate::AttachmentInfo.

    C++ hands a QPdfEnginePrivate::AttachmentInfo around as a copy, so every
    C++ QPdfEnginePrivate::AttachmentInfo behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QPdfEnginePrivate::AttachmentInfo yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QPdfEnginePrivate::AttachmentInfo that Python can read are attributes, 3
    in all: 'fileName', 'data', 'mimeType'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPdfEnginePrivate::AttachmentInfo::~AttachmentInfo()': the
      destructor: Python removes its C++ QPdfEnginePrivate::AttachmentInfo by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QPdfEnginePrivate::AttachmentInfo is created at the first use,
      not by 'QPdfEnginePrivate::AttachmentInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPdfEnginePrivate::AttachmentInfo back gives a copy
      the ritual made for Python, in a new cute
      QPdfEnginePrivate::AttachmentInfo.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QByteArray = WAIT['QByteArray']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPdfEnginePrivate::AttachmentInfo'

    #  Qt's '~QPdfEnginePrivate::AttachmentInfo()'. Naming it makes this a
    #  value class: Python owns every C++ QPdfEnginePrivate::AttachmentInfo
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QPdfEnginePrivate14AttachmentInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPdfEnginePrivate::AttachmentInfo, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    fileName = Field()
    data = Field()
    mimeType = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @fileName.GET
    def _getFileName(self) -> str:
      """
      Reads Qt's data member 'QString
      QPdfEnginePrivate::AttachmentInfo::fileName'.
      """
      #  reads the data member QString
      #      QPdfEnginePrivate::AttachmentInfo::fileName
      return self.uglySide.call(
          'ritual_get_17QPdfEnginePrivate14AttachmentInfo8fileName',
      )

    @data.GET
    def _getData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QPdfEnginePrivate::AttachmentInfo::data' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QPdfEnginePrivate::AttachmentInfo. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QPdfEnginePrivate::AttachmentInfo::data
      address = self.uglySide.call(
          'ritual_get_17QPdfEnginePrivate14AttachmentInfo4data',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @mimeType.GET
    def _getMimeType(self) -> str:
      """
      Reads Qt's data member 'QString
      QPdfEnginePrivate::AttachmentInfo::mimeType'.
      """
      #  reads the data member QString
      #      QPdfEnginePrivate::AttachmentInfo::mimeType
      return self.uglySide.call(
          'ritual_get_17QPdfEnginePrivate14AttachmentInfo8mimeType',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @fileName.SET
    def _setFileName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QPdfEnginePrivate::AttachmentInfo::fileName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('fileName', value, str)
      #  writes the data member QString
      #      QPdfEnginePrivate::AttachmentInfo::fileName
      self.uglySide.call(
          'ritual_set_17QPdfEnginePrivate14AttachmentInfo8fileName', value,
      )

    @data.SET
    def _setData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QPdfEnginePrivate::AttachmentInfo::data'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('data', value, QByteArray)
      #  writes the data member QByteArray
      #      QPdfEnginePrivate::AttachmentInfo::data
      self.uglySide.call(
          'ritual_set_17QPdfEnginePrivate14AttachmentInfo4data',
          self._valueOf(value),
      )

    @mimeType.SET
    def _setMimeType(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QPdfEnginePrivate::AttachmentInfo::mimeType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('mimeType', value, str)
      #  writes the data member QString
      #      QPdfEnginePrivate::AttachmentInfo::mimeType
      self.uglySide.call(
          'ritual_set_17QPdfEnginePrivate14AttachmentInfo8mimeType', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AttachmentInfo:
      """
      Gives a new QPdfEnginePrivate::AttachmentInfo made by Qt's copy
      constructor: a C++ QPdfEnginePrivate::AttachmentInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QPdfEnginePrivate.AttachmentInfo(self)

    def __deepcopy__(self, memo: dict) -> AttachmentInfo:
      """As '__copy__': C++ copies a QPdfEnginePrivate::AttachmentInfo whole."""
      return QPdfEnginePrivate.AttachmentInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(str, QByteArray, str)
    def __init__(
        self,
        fileName: str,
        data: QByteArray,
        mimeType: str,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QPdfEnginePrivate::AttachmentInfo::AttachmentInfo(const QString
      &fileName, const QByteArray &data, const QString &mimeType)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpdfengineprivate-attachmentinfo.html

      Parameters
      ----------

      fileName : str
        Passed on as it is: a QString is made of it for the call.

      data : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.

      mimeType : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  QPdfEnginePrivate::AttachmentInfo::AttachmentInfo(const QString
      #      &fileName, const QByteArray &data, const QString &mimeType)
      self._noteCreation(
          QPdfEnginePrivate.AttachmentInfo, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN17QPdfEnginePrivate14AttachmentInfoC1ERK7QStringRK1'
              '0QByteArrayS3_',
              fileName, self._valueOf(data), mimeType,
          ))

    @overload(THIS)
    def __init__(self, other: QPdfEnginePrivate.AttachmentInfo) -> None:
      """
      Notes what was given, for Qt's
      'QPdfEnginePrivate::AttachmentInfo::AttachmentInfo(const
      QPdfEnginePrivate::AttachmentInfo &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpdfengineprivate-attachmentinfo.html

      Parameters
      ----------

      other : QPdfEnginePrivate.AttachmentInfo
        Passed on as a value: Qt reads the C++
        QPdfEnginePrivate::AttachmentInfo, which stays Python's own.
      """
      #  QPdfEnginePrivate::AttachmentInfo::AttachmentInfo(const
      #      QPdfEnginePrivate::AttachmentInfo &other)
      self._noteCreation(
          QPdfEnginePrivate.AttachmentInfo, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN17QPdfEnginePrivate14AttachmentInfoC1ERKS0_',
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

  #  Qt's 'QList<QPdfEnginePrivate::AttachmentInfo>': the list of
  #  QPdfEnginePrivate::AttachmentInfo, which 'QList[AttachmentInfo]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QPdfEnginePrivate::AttachmentInfo.
  QList.createSpecialization(
      AttachmentInfo, 'value',
      make='ritual_list_make_QPdfEnginePrivate__AttachmentInfo',
      add='ritual_list_add_QPdfEnginePrivate__AttachmentInfo',
      size='ritual_list_size_QPdfEnginePrivate__AttachmentInfo',
      at='ritual_list_at_QPdfEnginePrivate__AttachmentInfo',
      drop='ritual_list_drop_QPdfEnginePrivate__AttachmentInfo',
  )

  class DestInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPdfEnginePrivate::DestInfo: a plain Python object
    standing in front of one C++ QPdfEnginePrivate::DestInfo.

    C++ hands a QPdfEnginePrivate::DestInfo around as a copy, so every C++
    QPdfEnginePrivate::DestInfo behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QPdfEnginePrivate::DestInfo yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QPdfEnginePrivate::DestInfo that Python can read are attributes, 3 in
    all: 'anchor', 'pageObj', 'coords'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPdfEnginePrivate::DestInfo::~DestInfo()': the destructor: Python
      removes its C++ QPdfEnginePrivate::DestInfo by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QPdfEnginePrivate::DestInfo is created at the first use, not by
      'QPdfEnginePrivate::DestInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPdfEnginePrivate::DestInfo back gives a copy the
      ritual made for Python, in a new cute QPdfEnginePrivate::DestInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPdfEnginePrivate::DestInfo'

    #  Qt's '~QPdfEnginePrivate::DestInfo()'. Naming it makes this a value
    #  class: Python owns every C++ QPdfEnginePrivate::DestInfo behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QPdfEnginePrivate8DestInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPdfEnginePrivate::DestInfo, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    anchor = Field()
    pageObj = Field()
    coords = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @anchor.GET
    def _getAnchor(self) -> str:
      """
      Reads Qt's data member 'QString QPdfEnginePrivate::DestInfo::anchor'.
      """
      #  reads the data member QString QPdfEnginePrivate::DestInfo::anchor
      return self.uglySide.call(
          'ritual_get_17QPdfEnginePrivate8DestInfo6anchor',
      )

    @pageObj.GET
    def _getPageObj(self) -> int:
      """
      Reads Qt's data member 'uint QPdfEnginePrivate::DestInfo::pageObj'.
      """
      #  reads the data member uint QPdfEnginePrivate::DestInfo::pageObj
      return self.uglySide.call(
          'ritual_get_17QPdfEnginePrivate8DestInfo7pageObj',
      )

    @coords.GET
    def _getCoords(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF QPdfEnginePrivate::DestInfo::coords' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QPdfEnginePrivate::DestInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF QPdfEnginePrivate::DestInfo::coords
      address = self.uglySide.call(
          'ritual_get_17QPdfEnginePrivate8DestInfo6coords',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @anchor.SET
    def _setAnchor(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QPdfEnginePrivate::DestInfo::anchor'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('anchor', value, str)
      #  writes the data member QString QPdfEnginePrivate::DestInfo::anchor
      self.uglySide.call(
          'ritual_set_17QPdfEnginePrivate8DestInfo6anchor', value,
      )

    @pageObj.SET
    def _setPageObj(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QPdfEnginePrivate::DestInfo::pageObj'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pageObj', value, int)
      #  writes the data member uint QPdfEnginePrivate::DestInfo::pageObj
      self.uglySide.call(
          'ritual_set_17QPdfEnginePrivate8DestInfo7pageObj', value,
      )

    @coords.SET
    def _setCoords(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF QPdfEnginePrivate::DestInfo::coords'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('coords', value, QPointF)
      #  writes the data member QPointF QPdfEnginePrivate::DestInfo::coords
      self.uglySide.call(
          'ritual_set_17QPdfEnginePrivate8DestInfo6coords',
          self._valueOf(value, 'QPointF'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DestInfo:
      """
      Gives a new QPdfEnginePrivate::DestInfo made by Qt's copy constructor:
      a C++ QPdfEnginePrivate::DestInfo of its own, which Python owns,
      holding what this one holds.
      """
      return QPdfEnginePrivate.DestInfo(self)

    def __deepcopy__(self, memo: dict) -> DestInfo:
      """As '__copy__': C++ copies a QPdfEnginePrivate::DestInfo whole."""
      return QPdfEnginePrivate.DestInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QPdfEnginePrivate::DestInfo::DestInfo()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpdfengineprivate-destinfo.html#DestInfo
      """
      #  QPdfEnginePrivate::DestInfo::DestInfo()
      self._noteCreation(
          QPdfEnginePrivate.DestInfo, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN17QPdfEnginePrivate8DestInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QPdfEnginePrivate.DestInfo) -> None:
      """
      Notes what was given, for Qt's
      'QPdfEnginePrivate::DestInfo::DestInfo(const
      QPdfEnginePrivate::DestInfo &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpdfengineprivate-destinfo.html#DestInfo

      Parameters
      ----------

      other : QPdfEnginePrivate.DestInfo
        Passed on as a value: Qt reads the C++ QPdfEnginePrivate::DestInfo,
        which stays Python's own.
      """
      #  QPdfEnginePrivate::DestInfo::DestInfo(const
      #      QPdfEnginePrivate::DestInfo &other)
      self._noteCreation(
          QPdfEnginePrivate.DestInfo, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN17QPdfEnginePrivate8DestInfoC1ERKS0_',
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

  #  Qt's 'QList<QPdfEnginePrivate::DestInfo>': the list of
  #  QPdfEnginePrivate::DestInfo, which 'QList[DestInfo]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QPdfEnginePrivate::DestInfo.
  QList.createSpecialization(
      DestInfo, 'value',
      make='ritual_list_make_QPdfEnginePrivate__DestInfo',
      add='ritual_list_add_QPdfEnginePrivate__DestInfo',
      size='ritual_list_size_QPdfEnginePrivate__DestInfo',
      at='ritual_list_at_QPdfEnginePrivate__DestInfo',
      drop='ritual_list_drop_QPdfEnginePrivate__DestInfo',
  )

  class ShadingFunctionResult(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPdfEnginePrivate::ShadingFunctionResult: a plain
    Python object standing in front of one C++
    QPdfEnginePrivate::ShadingFunctionResult.

    C++ hands a QPdfEnginePrivate::ShadingFunctionResult around as a copy, so
    every C++ QPdfEnginePrivate::ShadingFunctionResult behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QPdfEnginePrivate::ShadingFunctionResult yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QPdfEnginePrivate::ShadingFunctionResult that Python can read are
    attributes, 2 in all: 'function', 'colorModel'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QPdfEnginePrivate::ShadingFunctionResult::~ShadingFunctionResult()':
      the destructor: Python removes its C++
      QPdfEnginePrivate::ShadingFunctionResult by it, and has no other use
      for it.

    What has no ritual
    ------------------

    1 of the 4 functions Qt declares: 1 leans on 'QPdf.

    What to expect
    --------------

    - The C++ QPdfEnginePrivate::ShadingFunctionResult is created at the
      first use, not by 'QPdfEnginePrivate::ShadingFunctionResult(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPdfEnginePrivate::ShadingFunctionResult back gives
      a copy the ritual made for Python, in a new cute
      QPdfEnginePrivate::ShadingFunctionResult.
    - Each name of Qt's QPdfEnginePrivate::ShadingFunctionResult that has no
      cute function yet, 'writeColorSpace', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPdfEnginePrivate::ShadingFunctionResult'

    #  Qt's '~QPdfEnginePrivate::ShadingFunctionResult()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QPdfEnginePrivate::ShadingFunctionResult behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN17QPdfEnginePrivate21ShadingFunctionResultD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPdfEnginePrivate::ShadingFunctionResult,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    function = Field()
    colorModel = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @function.GET
    def _getFunction(self) -> int:
      """
      Reads Qt's data member 'int
      QPdfEnginePrivate::ShadingFunctionResult::function'.
      """
      #  reads the data member int
      #      QPdfEnginePrivate::ShadingFunctionResult::function
      return self.uglySide.call(
          'ritual_get_17QPdfEnginePrivate21ShadingFunctionResult8function',
      )

    @colorModel.GET
    def _getColorModel(self) -> QPdfEngine.ColorModel:
      """
      Reads Qt's data member 'QPdfEngine::ColorModel
      QPdfEnginePrivate::ShadingFunctionResult::colorModel'.
      """
      #  reads the data member QPdfEngine::ColorModel
      #      QPdfEnginePrivate::ShadingFunctionResult::colorModel
      return QPdfEngine.ColorModel(self.uglySide.call(
          'ritual_get_17QPdfEnginePrivate21ShadingFunctionResult10colorMode'
          'l',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @function.SET
    def _setFunction(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QPdfEnginePrivate::ShadingFunctionResult::function'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('function', value, int)
      #  writes the data member int
      #      QPdfEnginePrivate::ShadingFunctionResult::function
      self.uglySide.call(
          'ritual_set_17QPdfEnginePrivate21ShadingFunctionResult8function',
          value,
      )

    @colorModel.SET
    def _setColorModel(self, value: QPdfEngine.ColorModel) -> None:
      """
      Writes Qt's data member 'QPdfEngine::ColorModel
      QPdfEnginePrivate::ShadingFunctionResult::colorModel'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QPdfEngine.ColorModel):
        raise TypeException('colorModel', value, QPdfEngine.ColorModel)
      #  writes the data member QPdfEngine::ColorModel
      #      QPdfEnginePrivate::ShadingFunctionResult::colorModel
      self.uglySide.call(
          'ritual_set_17QPdfEnginePrivate21ShadingFunctionResult10colorMode'
          'l',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ShadingFunctionResult:
      """
      Gives a new QPdfEnginePrivate::ShadingFunctionResult made by Qt's copy
      constructor: a C++ QPdfEnginePrivate::ShadingFunctionResult of its own,
      which Python owns, holding what this one holds.
      """
      return QPdfEnginePrivate.ShadingFunctionResult(self)

    def __deepcopy__(self, memo: dict) -> ShadingFunctionResult:
      """As '__copy__': C++ copies a QPdfEnginePrivate::ShadingFunctionResult whole."""
      return QPdfEnginePrivate.ShadingFunctionResult(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QPdfEnginePrivate::ShadingFunctionResult::ShadingFunctionResult()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpdfengineprivate-shadingfunctionresult.html
      """
      #  QPdfEnginePrivate::ShadingFunctionResult::ShadingFunctionResult()
      self._noteCreation(
          QPdfEnginePrivate.ShadingFunctionResult, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN17QPdfEnginePrivate21ShadingFunctionResultC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QPdfEnginePrivate.ShadingFunctionResult,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QPdfEnginePrivate::ShadingFunctionResult::ShadingFunctionResult(const
      QPdfEnginePrivate::ShadingFunctionResult &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpdfengineprivate-shadingfunctionresult.html

      Parameters
      ----------

      other : QPdfEnginePrivate.ShadingFunctionResult
        Passed on as a value: Qt reads the C++
        QPdfEnginePrivate::ShadingFunctionResult, which stays Python's own.
      """
      #  QPdfEnginePrivate::ShadingFunctionResult::ShadingFunctionResult(
      #      const QPdfEnginePrivate::ShadingFunctionResult &other)
      self._noteCreation(
          QPdfEnginePrivate.ShadingFunctionResult, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN17QPdfEnginePrivate21ShadingFunctionResultC1ERKS0_',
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

    @staticmethod
    def writeColorSpace(*__, **_) -> Never:
      """
      Qt's 'void
      QPdfEnginePrivate::ShadingFunctionResult::writeColorSpace(QPdf::
      ByteStream *stream) const': leans on 'QPdf::ByteStream::operator<<(char
      const*)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QPdfEnginePrivate.ShadingFunctionResult.writeColorSpace' has no "
          "cute function yet. Qt's 'void "
          "QPdfEnginePrivate::ShadingFunctionResult::writeColorSpace(QPdf::B"
          "yteStream *stream) const': leans on "
          "'QPdf::ByteStream::operator<<(char const*)', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPdfEnginePrivate'

  #  A C++ QPdfEnginePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPdfEnginePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPdfEnginePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  currentObject = Field()
  currentPage = Field()
  brushOrigin = Field()
  brush = Field()
  pen = Field()
  clips = Field()
  clipEnabled = Field()
  allClipped = Field()
  hasPen = Field()
  hasBrush = Field()
  simplePen = Field()
  needsTransform = Field()
  opacity = Field()
  pdfVersion = Field()
  colorModel = Field()
  fonts = Field()
  pdev = Field()
  outDevice = Field()
  ownsDevice = Field()
  outputFileName = Field()
  title = Field()
  creator = Field()
  author = Field()
  documentId = Field()
  embedFonts = Field()
  resolution = Field()
  outputIntent = Field()
  m_pageLayout = Field()
  xrefPositions = Field()
  stream = Field()
  streampos = Field()
  pageRoot = Field()
  namesRoot = Field()
  destsRoot = Field()
  attachmentsRoot = Field()
  catalog = Field()
  info = Field()
  graphicsState = Field()
  patternColorSpaceRGB = Field()
  patternColorSpaceGrayscale = Field()
  patternColorSpaceCMYK = Field()
  pages = Field()
  destCache = Field()
  fileCache = Field()
  xmpDocumentMetadata = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentObject.GET
  def _getCurrentObject(self) -> int:
    """
    Reads Qt's data member 'int QPdfEnginePrivate::currentObject'.
    """
    #  reads the data member int QPdfEnginePrivate::currentObject
    return self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate13currentObject',
    )

  @currentPage.GET
  def _getCurrentPage(self) -> Optional[QPdfPage]:
    """
    Reads Qt's data member 'QPdfPage * QPdfEnginePrivate::currentPage'.
    """
    #  reads the data member QPdfPage * QPdfEnginePrivate::currentPage
    address = self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate11currentPage',
    )
    from . import QPdfPage
    return QPdfPage._cuteAt(address)

  @brushOrigin.GET
  def _getBrushOrigin(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QPdfEnginePrivate::brushOrigin' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPdfEnginePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QPdfEnginePrivate::brushOrigin
    address = self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate11brushOrigin',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @brush.GET
  def _getBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QPdfEnginePrivate::brush' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPdfEnginePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QBrush QPdfEnginePrivate::brush
    address = self.uglySide.call('ritual_get_17QPdfEnginePrivate5brush')
    from . import QBrush
    return QBrush._cuteInside(address, self)

  @pen.GET
  def _getPen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QPdfEnginePrivate::pen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPdfEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPen QPdfEnginePrivate::pen
    address = self.uglySide.call('ritual_get_17QPdfEnginePrivate3pen')
    from . import QPen
    return QPen._cuteInside(address, self)

  @clips.GET
  def _getClips(self) -> QList[QPainterPath]:
    """
    Reads Qt's data member 'QList<QPainterPath> QPdfEnginePrivate::clips' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPdfEnginePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QPainterPath> QPdfEnginePrivate::clips
    address = self.uglySide.call('ritual_get_17QPdfEnginePrivate5clips')
    from . import QPainterPath
    return QList[QPainterPath]._cuteInside(address, self)

  @clipEnabled.GET
  def _getClipEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QPdfEnginePrivate::clipEnabled'.
    """
    #  reads the data member bool QPdfEnginePrivate::clipEnabled
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate11clipEnabled')

  @allClipped.GET
  def _getAllClipped(self) -> bool:
    """
    Reads Qt's data member 'bool QPdfEnginePrivate::allClipped'.
    """
    #  reads the data member bool QPdfEnginePrivate::allClipped
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate10allClipped')

  @hasPen.GET
  def _getHasPen(self) -> bool:
    """
    Reads Qt's data member 'bool QPdfEnginePrivate::hasPen'.
    """
    #  reads the data member bool QPdfEnginePrivate::hasPen
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate6hasPen')

  @hasBrush.GET
  def _getHasBrush(self) -> bool:
    """
    Reads Qt's data member 'bool QPdfEnginePrivate::hasBrush'.
    """
    #  reads the data member bool QPdfEnginePrivate::hasBrush
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate8hasBrush')

  @simplePen.GET
  def _getSimplePen(self) -> bool:
    """
    Reads Qt's data member 'bool QPdfEnginePrivate::simplePen'.
    """
    #  reads the data member bool QPdfEnginePrivate::simplePen
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate9simplePen')

  @needsTransform.GET
  def _getNeedsTransform(self) -> bool:
    """
    Reads Qt's data member 'bool QPdfEnginePrivate::needsTransform'.
    """
    #  reads the data member bool QPdfEnginePrivate::needsTransform
    return self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate14needsTransform',
    )

  @opacity.GET
  def _getOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QPdfEnginePrivate::opacity'.
    """
    #  reads the data member qreal QPdfEnginePrivate::opacity
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate7opacity')

  @pdfVersion.GET
  def _getPdfVersion(self) -> QPdfEngine.PdfVersion:
    """
    Reads Qt's data member 'QPdfEngine::PdfVersion
    QPdfEnginePrivate::pdfVersion'.
    """
    #  reads the data member QPdfEngine::PdfVersion
    #      QPdfEnginePrivate::pdfVersion
    return QPdfEngine.PdfVersion(self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate10pdfVersion',
    ))

  @colorModel.GET
  def _getColorModel(self) -> QPdfEngine.ColorModel:
    """
    Reads Qt's data member 'QPdfEngine::ColorModel
    QPdfEnginePrivate::colorModel'.
    """
    #  reads the data member QPdfEngine::ColorModel
    #      QPdfEnginePrivate::colorModel
    return QPdfEngine.ColorModel(self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate10colorModel',
    ))

  @fonts.GET
  def _getFonts(self) -> QHash[QFontEngine.FaceId, QFontSubset]:
    """
    Reads Qt's data member 'QHash<QFontEngine::FaceId, QFontSubset *>
    QPdfEnginePrivate::fonts' in place: what it gives stands for the member
    itself, and a change made through it changes this QPdfEnginePrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QHash<QFontEngine::FaceId, QFontSubset *>
    #      QPdfEnginePrivate::fonts
    address = self.uglySide.call('ritual_get_17QPdfEnginePrivate5fonts')
    from . import QFontSubset
    return QHash[QFontEngine.FaceId, QFontSubset]._cuteInside(address, self)

  @pdev.GET
  def _getPdev(self) -> Optional[QPaintDevice]:
    """
    Reads Qt's data member 'QPaintDevice * QPdfEnginePrivate::pdev'.
    """
    #  reads the data member QPaintDevice * QPdfEnginePrivate::pdev
    address = self.uglySide.call('ritual_get_17QPdfEnginePrivate4pdev')
    from . import QPaintDevice
    return QPaintDevice._cuteAt(address)

  @outDevice.GET
  def _getOutDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice * QPdfEnginePrivate::outDevice'.
    """
    #  reads the data member QIODevice * QPdfEnginePrivate::outDevice
    address = self.uglySide.call('ritual_get_17QPdfEnginePrivate9outDevice')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @ownsDevice.GET
  def _getOwnsDevice(self) -> bool:
    """
    Reads Qt's data member 'bool QPdfEnginePrivate::ownsDevice'.
    """
    #  reads the data member bool QPdfEnginePrivate::ownsDevice
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate10ownsDevice')

  @outputFileName.GET
  def _getOutputFileName(self) -> str:
    """
    Reads Qt's data member 'QString QPdfEnginePrivate::outputFileName'.
    """
    #  reads the data member QString QPdfEnginePrivate::outputFileName
    return self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate14outputFileName',
    )

  @title.GET
  def _getTitle(self) -> str:
    """
    Reads Qt's data member 'QString QPdfEnginePrivate::title'.
    """
    #  reads the data member QString QPdfEnginePrivate::title
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate5title')

  @creator.GET
  def _getCreator(self) -> str:
    """
    Reads Qt's data member 'QString QPdfEnginePrivate::creator'.
    """
    #  reads the data member QString QPdfEnginePrivate::creator
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate7creator')

  @author.GET
  def _getAuthor(self) -> str:
    """
    Reads Qt's data member 'QString QPdfEnginePrivate::author'.
    """
    #  reads the data member QString QPdfEnginePrivate::author
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate6author')

  @documentId.GET
  def _getDocumentId(self) -> QUuid:
    """
    Reads Qt's data member 'QUuid QPdfEnginePrivate::documentId' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPdfEnginePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUuid QPdfEnginePrivate::documentId
    address = self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate10documentId',
    )
    from ..QtCore import QUuid
    return QUuid._cuteInside(address, self)

  @embedFonts.GET
  def _getEmbedFonts(self) -> bool:
    """
    Reads Qt's data member 'bool QPdfEnginePrivate::embedFonts'.
    """
    #  reads the data member bool QPdfEnginePrivate::embedFonts
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate10embedFonts')

  @resolution.GET
  def _getResolution(self) -> int:
    """
    Reads Qt's data member 'int QPdfEnginePrivate::resolution'.
    """
    #  reads the data member int QPdfEnginePrivate::resolution
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate10resolution')

  @outputIntent.GET
  def _getOutputIntent(self) -> QPdfOutputIntent:
    """
    Reads Qt's data member 'QPdfOutputIntent QPdfEnginePrivate::outputIntent'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPdfEnginePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPdfOutputIntent QPdfEnginePrivate::outputIntent
    address = self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate12outputIntent',
    )
    from . import QPdfOutputIntent
    return QPdfOutputIntent._cuteInside(address, self)

  @m_pageLayout.GET
  def _getM_pageLayout(self) -> QPageLayout:
    """
    Reads Qt's data member 'QPageLayout QPdfEnginePrivate::m_pageLayout' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPdfEnginePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPageLayout QPdfEnginePrivate::m_pageLayout
    address = self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate12m_pageLayout',
    )
    from . import QPageLayout
    return QPageLayout._cuteInside(address, self)

  @xrefPositions.GET
  def _getXrefPositions(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QPdfEnginePrivate::xrefPositions' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPdfEnginePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<int> QPdfEnginePrivate::xrefPositions
    address = self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate13xrefPositions',
    )
    return QList[int]._cuteInside(address, self)

  @stream.GET
  def _getStream(self) -> Optional[QDataStream]:
    """
    Reads Qt's data member 'QDataStream * QPdfEnginePrivate::stream'.
    """
    #  reads the data member QDataStream * QPdfEnginePrivate::stream
    address = self.uglySide.call('ritual_get_17QPdfEnginePrivate6stream')
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @streampos.GET
  def _getStreampos(self) -> int:
    """
    Reads Qt's data member 'int QPdfEnginePrivate::streampos'.
    """
    #  reads the data member int QPdfEnginePrivate::streampos
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate9streampos')

  @pageRoot.GET
  def _getPageRoot(self) -> int:
    """
    Reads Qt's data member 'int QPdfEnginePrivate::pageRoot'.
    """
    #  reads the data member int QPdfEnginePrivate::pageRoot
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate8pageRoot')

  @namesRoot.GET
  def _getNamesRoot(self) -> int:
    """
    Reads Qt's data member 'int QPdfEnginePrivate::namesRoot'.
    """
    #  reads the data member int QPdfEnginePrivate::namesRoot
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate9namesRoot')

  @destsRoot.GET
  def _getDestsRoot(self) -> int:
    """
    Reads Qt's data member 'int QPdfEnginePrivate::destsRoot'.
    """
    #  reads the data member int QPdfEnginePrivate::destsRoot
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate9destsRoot')

  @attachmentsRoot.GET
  def _getAttachmentsRoot(self) -> int:
    """
    Reads Qt's data member 'int QPdfEnginePrivate::attachmentsRoot'.
    """
    #  reads the data member int QPdfEnginePrivate::attachmentsRoot
    return self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate15attachmentsRoot',
    )

  @catalog.GET
  def _getCatalog(self) -> int:
    """
    Reads Qt's data member 'int QPdfEnginePrivate::catalog'.
    """
    #  reads the data member int QPdfEnginePrivate::catalog
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate7catalog')

  @info.GET
  def _getInfo(self) -> int:
    """
    Reads Qt's data member 'int QPdfEnginePrivate::info'.
    """
    #  reads the data member int QPdfEnginePrivate::info
    return self.uglySide.call('ritual_get_17QPdfEnginePrivate4info')

  @graphicsState.GET
  def _getGraphicsState(self) -> int:
    """
    Reads Qt's data member 'int QPdfEnginePrivate::graphicsState'.
    """
    #  reads the data member int QPdfEnginePrivate::graphicsState
    return self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate13graphicsState',
    )

  @patternColorSpaceRGB.GET
  def _getPatternColorSpaceRGB(self) -> int:
    """
    Reads Qt's data member 'int QPdfEnginePrivate::patternColorSpaceRGB'.
    """
    #  reads the data member int QPdfEnginePrivate::patternColorSpaceRGB
    return self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate20patternColorSpaceRGB',
    )

  @patternColorSpaceGrayscale.GET
  def _getPatternColorSpaceGrayscale(self) -> int:
    """
    Reads Qt's data member 'int
    QPdfEnginePrivate::patternColorSpaceGrayscale'.
    """
    #  reads the data member int
    #      QPdfEnginePrivate::patternColorSpaceGrayscale
    return self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate26patternColorSpaceGrayscale',
    )

  @patternColorSpaceCMYK.GET
  def _getPatternColorSpaceCMYK(self) -> int:
    """
    Reads Qt's data member 'int QPdfEnginePrivate::patternColorSpaceCMYK'.
    """
    #  reads the data member int QPdfEnginePrivate::patternColorSpaceCMYK
    return self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate21patternColorSpaceCMYK',
    )

  @pages.GET
  def _getPages(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<uint> QPdfEnginePrivate::pages' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPdfEnginePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<uint> QPdfEnginePrivate::pages
    address = self.uglySide.call('ritual_get_17QPdfEnginePrivate5pages')
    return QList['quint32']._cuteInside(address, self)

  @destCache.GET
  def _getDestCache(self) -> QList[DestInfo]:
    """
    Reads Qt's data member 'QList<QPdfEnginePrivate::DestInfo>
    QPdfEnginePrivate::destCache' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QPdfEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DestInfo> QPdfEnginePrivate::destCache
    address = self.uglySide.call('ritual_get_17QPdfEnginePrivate9destCache')
    return QList[QPdfEnginePrivate.DestInfo]._cuteInside(address, self)

  @fileCache.GET
  def _getFileCache(self) -> QList[AttachmentInfo]:
    """
    Reads Qt's data member 'QList<QPdfEnginePrivate::AttachmentInfo>
    QPdfEnginePrivate::fileCache' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QPdfEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<AttachmentInfo>
    #      QPdfEnginePrivate::fileCache
    address = self.uglySide.call('ritual_get_17QPdfEnginePrivate9fileCache')
    return QList[QPdfEnginePrivate.AttachmentInfo]._cuteInside(address, self)

  @xmpDocumentMetadata.GET
  def _getXmpDocumentMetadata(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QPdfEnginePrivate::xmpDocumentMetadata' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QPdfEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QPdfEnginePrivate::xmpDocumentMetadata
    address = self.uglySide.call(
        'ritual_get_17QPdfEnginePrivate19xmpDocumentMetadata',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  def pageMatrix(self) -> QTransform:
    """
    Calls Qt's 'QTransform QPdfEnginePrivate::pageMatrix() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#pageMatrix

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QPdfEnginePrivate::pageMatrix() const
    address = self.uglySide.call(
        'ritual_ZNK17QPdfEnginePrivate10pageMatrixEv',
    )
    from . import QTransform
    return QTransform._cuteOwning(address)

  @overload(QColor)
  def colorModelForColor(self, color: QColor) -> QPdfEngine.ColorModel:
    """
    Calls Qt's 'QPdfEngine::ColorModel
    QPdfEnginePrivate::colorModelForColor(const QColor &color) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#colorModelForColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    Returns
    -------

    QPdfEngine.ColorModel
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QPdfEngine.ColorModel(number)' gives.
    """
    #  QPdfEngine::ColorModel QPdfEnginePrivate::colorModelForColor(const
    #      QColor &color) const
    return QPdfEngine.ColorModel(self.uglySide.call(
        'ritual_ZNK17QPdfEnginePrivate18colorModelForColorERK6QColor',
        self._valueOf(color),
    ))

  def calcUserUnit(self) -> float:
    """
    Calls Qt's 'qreal QPdfEnginePrivate::calcUserUnit() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#calcUserUnit
    """
    #  qreal QPdfEnginePrivate::calcUserUnit() const
    return self.uglySide.call(
        'ritual_ZNK17QPdfEnginePrivate12calcUserUnitEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentObject.SET
  def _setCurrentObject(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfEnginePrivate::currentObject'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentObject', value, int)
    #  writes the data member int QPdfEnginePrivate::currentObject
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate13currentObject', value,
    )

  @currentPage.SET
  def _setCurrentPage(self, value: QPdfPage) -> None:
    """
    Writes Qt's data member 'QPdfPage * QPdfEnginePrivate::currentPage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPdfPage
    if not isinstance(value, (QPdfPage, NoneType)):
      raise TypeException('currentPage', value, QPdfPage, NoneType)
    #  writes the data member QPdfPage * QPdfEnginePrivate::currentPage
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate11currentPage',
        self._addressOf(value),
    )

  @brushOrigin.SET
  def _setBrushOrigin(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QPdfEnginePrivate::brushOrigin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('brushOrigin', value, QPointF)
    #  writes the data member QPointF QPdfEnginePrivate::brushOrigin
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate11brushOrigin',
        self._valueOf(value, 'QPointF'),
    )

  @brush.SET
  def _setBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QPdfEnginePrivate::brush'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('brush', value, QBrush)
    #  writes the data member QBrush QPdfEnginePrivate::brush
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate5brush', self._valueOf(value),
    )

  @pen.SET
  def _setPen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QPdfEnginePrivate::pen'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QPen
    if not isinstance(value, QPen):
      raise TypeException('pen', value, QPen)
    #  writes the data member QPen QPdfEnginePrivate::pen
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate3pen', self._valueOf(value),
    )

  @clips.SET
  def _setClips(self, value: QList[QPainterPath]) -> None:
    """
    Writes Qt's data member 'QList<QPainterPath> QPdfEnginePrivate::clips'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPainterPath
    if isinstance(value, (list, tuple)):
      value = QList[QPainterPath](value)
    if not isinstance(value, QList[QPainterPath]):
      raise TypeException('clips', value, QList[QPainterPath])
    #  writes the data member QList<QPainterPath> QPdfEnginePrivate::clips
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate5clips', self._valueOf(value),
    )

  @clipEnabled.SET
  def _setClipEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdfEnginePrivate::clipEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('clipEnabled', value, bool)
    #  writes the data member bool QPdfEnginePrivate::clipEnabled
    self.uglySide.call('ritual_set_17QPdfEnginePrivate11clipEnabled', value)

  @allClipped.SET
  def _setAllClipped(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdfEnginePrivate::allClipped'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allClipped', value, bool)
    #  writes the data member bool QPdfEnginePrivate::allClipped
    self.uglySide.call('ritual_set_17QPdfEnginePrivate10allClipped', value)

  @hasPen.SET
  def _setHasPen(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdfEnginePrivate::hasPen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasPen', value, bool)
    #  writes the data member bool QPdfEnginePrivate::hasPen
    self.uglySide.call('ritual_set_17QPdfEnginePrivate6hasPen', value)

  @hasBrush.SET
  def _setHasBrush(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdfEnginePrivate::hasBrush'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasBrush', value, bool)
    #  writes the data member bool QPdfEnginePrivate::hasBrush
    self.uglySide.call('ritual_set_17QPdfEnginePrivate8hasBrush', value)

  @simplePen.SET
  def _setSimplePen(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdfEnginePrivate::simplePen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('simplePen', value, bool)
    #  writes the data member bool QPdfEnginePrivate::simplePen
    self.uglySide.call('ritual_set_17QPdfEnginePrivate9simplePen', value)

  @needsTransform.SET
  def _setNeedsTransform(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdfEnginePrivate::needsTransform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsTransform', value, bool)
    #  writes the data member bool QPdfEnginePrivate::needsTransform
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate14needsTransform', value,
    )

  @opacity.SET
  def _setOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPdfEnginePrivate::opacity'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('opacity', value, int, float)
    #  writes the data member qreal QPdfEnginePrivate::opacity
    self.uglySide.call('ritual_set_17QPdfEnginePrivate7opacity', value)

  @pdfVersion.SET
  def _setPdfVersion(self, value: QPdfEngine.PdfVersion) -> None:
    """
    Writes Qt's data member 'QPdfEngine::PdfVersion
    QPdfEnginePrivate::pdfVersion'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPdfEngine.PdfVersion):
      raise TypeException('pdfVersion', value, QPdfEngine.PdfVersion)
    #  writes the data member QPdfEngine::PdfVersion
    #      QPdfEnginePrivate::pdfVersion
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate10pdfVersion', value.value,
    )

  @colorModel.SET
  def _setColorModel(self, value: QPdfEngine.ColorModel) -> None:
    """
    Writes Qt's data member 'QPdfEngine::ColorModel
    QPdfEnginePrivate::colorModel'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPdfEngine.ColorModel):
      raise TypeException('colorModel', value, QPdfEngine.ColorModel)
    #  writes the data member QPdfEngine::ColorModel
    #      QPdfEnginePrivate::colorModel
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate10colorModel', value.value,
    )

  @fonts.SET
  def _setFonts(self, value: QHash[QFontEngine.FaceId, QFontSubset]) -> None:
    """
    Writes Qt's data member 'QHash<QFontEngine::FaceId, QFontSubset *>
    QPdfEnginePrivate::fonts'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QFontSubset
    if isinstance(value, (list, tuple)):
      value = QHash[QFontEngine.FaceId, QFontSubset](value)
    if not isinstance(value, QHash[QFontEngine.FaceId, QFontSubset]):
      raise TypeException(
          'fonts', value, QHash[QFontEngine.FaceId, QFontSubset])
    #  writes the data member QHash<QFontEngine::FaceId, QFontSubset *>
    #      QPdfEnginePrivate::fonts
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate5fonts', self._valueOf(value),
    )

  @pdev.SET
  def _setPdev(self, value: QPaintDevice) -> None:
    """
    Writes Qt's data member 'QPaintDevice * QPdfEnginePrivate::pdev'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPaintDevice
    if not isinstance(value, (QPaintDevice, NoneType)):
      raise TypeException('pdev', value, QPaintDevice, NoneType)
    #  writes the data member QPaintDevice * QPdfEnginePrivate::pdev
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate4pdev',
        self._addressOf(value, 'QPaintDevice'),
    )

  @outDevice.SET
  def _setOutDevice(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice * QPdfEnginePrivate::outDevice'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('outDevice', value, QIODevice, NoneType)
    #  writes the data member QIODevice * QPdfEnginePrivate::outDevice
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate9outDevice', self._addressOf(value),
    )

  @ownsDevice.SET
  def _setOwnsDevice(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdfEnginePrivate::ownsDevice'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ownsDevice', value, bool)
    #  writes the data member bool QPdfEnginePrivate::ownsDevice
    self.uglySide.call('ritual_set_17QPdfEnginePrivate10ownsDevice', value)

  @outputFileName.SET
  def _setOutputFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPdfEnginePrivate::outputFileName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('outputFileName', value, str)
    #  writes the data member QString QPdfEnginePrivate::outputFileName
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate14outputFileName', value,
    )

  @title.SET
  def _setTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPdfEnginePrivate::title'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('title', value, str)
    #  writes the data member QString QPdfEnginePrivate::title
    self.uglySide.call('ritual_set_17QPdfEnginePrivate5title', value)

  @creator.SET
  def _setCreator(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPdfEnginePrivate::creator'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('creator', value, str)
    #  writes the data member QString QPdfEnginePrivate::creator
    self.uglySide.call('ritual_set_17QPdfEnginePrivate7creator', value)

  @author.SET
  def _setAuthor(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPdfEnginePrivate::author'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('author', value, str)
    #  writes the data member QString QPdfEnginePrivate::author
    self.uglySide.call('ritual_set_17QPdfEnginePrivate6author', value)

  @documentId.SET
  def _setDocumentId(self, value: QUuid) -> None:
    """
    Writes Qt's data member 'QUuid QPdfEnginePrivate::documentId'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUuid
    if not isinstance(value, QUuid):
      raise TypeException('documentId', value, QUuid)
    #  writes the data member QUuid QPdfEnginePrivate::documentId
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate10documentId', self._valueOf(value),
    )

  @embedFonts.SET
  def _setEmbedFonts(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdfEnginePrivate::embedFonts'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('embedFonts', value, bool)
    #  writes the data member bool QPdfEnginePrivate::embedFonts
    self.uglySide.call('ritual_set_17QPdfEnginePrivate10embedFonts', value)

  @resolution.SET
  def _setResolution(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfEnginePrivate::resolution'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('resolution', value, int)
    #  writes the data member int QPdfEnginePrivate::resolution
    self.uglySide.call('ritual_set_17QPdfEnginePrivate10resolution', value)

  @outputIntent.SET
  def _setOutputIntent(self, value: QPdfOutputIntent) -> None:
    """
    Writes Qt's data member 'QPdfOutputIntent
    QPdfEnginePrivate::outputIntent'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPdfOutputIntent
    if not isinstance(value, QPdfOutputIntent):
      raise TypeException('outputIntent', value, QPdfOutputIntent)
    #  writes the data member QPdfOutputIntent
    #      QPdfEnginePrivate::outputIntent
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate12outputIntent', self._valueOf(value),
    )

  @m_pageLayout.SET
  def _setM_pageLayout(self, value: QPageLayout) -> None:
    """
    Writes Qt's data member 'QPageLayout QPdfEnginePrivate::m_pageLayout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPageLayout
    if not isinstance(value, QPageLayout):
      raise TypeException('m_pageLayout', value, QPageLayout)
    #  writes the data member QPageLayout QPdfEnginePrivate::m_pageLayout
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate12m_pageLayout', self._valueOf(value),
    )

  @xrefPositions.SET
  def _setXrefPositions(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QPdfEnginePrivate::xrefPositions'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('xrefPositions', value, QList[int])
    #  writes the data member QList<int> QPdfEnginePrivate::xrefPositions
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate13xrefPositions',
        self._valueOf(value),
    )

  @stream.SET
  def _setStream(self, value: QDataStream) -> None:
    """
    Writes Qt's data member 'QDataStream * QPdfEnginePrivate::stream'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QDataStream
    if not isinstance(value, (QDataStream, NoneType)):
      raise TypeException('stream', value, QDataStream, NoneType)
    #  writes the data member QDataStream * QPdfEnginePrivate::stream
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate6stream', self._addressOf(value),
    )

  @streampos.SET
  def _setStreampos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfEnginePrivate::streampos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('streampos', value, int)
    #  writes the data member int QPdfEnginePrivate::streampos
    self.uglySide.call('ritual_set_17QPdfEnginePrivate9streampos', value)

  @pageRoot.SET
  def _setPageRoot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfEnginePrivate::pageRoot'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pageRoot', value, int)
    #  writes the data member int QPdfEnginePrivate::pageRoot
    self.uglySide.call('ritual_set_17QPdfEnginePrivate8pageRoot', value)

  @namesRoot.SET
  def _setNamesRoot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfEnginePrivate::namesRoot'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('namesRoot', value, int)
    #  writes the data member int QPdfEnginePrivate::namesRoot
    self.uglySide.call('ritual_set_17QPdfEnginePrivate9namesRoot', value)

  @destsRoot.SET
  def _setDestsRoot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfEnginePrivate::destsRoot'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('destsRoot', value, int)
    #  writes the data member int QPdfEnginePrivate::destsRoot
    self.uglySide.call('ritual_set_17QPdfEnginePrivate9destsRoot', value)

  @attachmentsRoot.SET
  def _setAttachmentsRoot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfEnginePrivate::attachmentsRoot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('attachmentsRoot', value, int)
    #  writes the data member int QPdfEnginePrivate::attachmentsRoot
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate15attachmentsRoot', value,
    )

  @catalog.SET
  def _setCatalog(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfEnginePrivate::catalog'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('catalog', value, int)
    #  writes the data member int QPdfEnginePrivate::catalog
    self.uglySide.call('ritual_set_17QPdfEnginePrivate7catalog', value)

  @info.SET
  def _setInfo(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfEnginePrivate::info'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('info', value, int)
    #  writes the data member int QPdfEnginePrivate::info
    self.uglySide.call('ritual_set_17QPdfEnginePrivate4info', value)

  @graphicsState.SET
  def _setGraphicsState(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfEnginePrivate::graphicsState'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('graphicsState', value, int)
    #  writes the data member int QPdfEnginePrivate::graphicsState
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate13graphicsState', value,
    )

  @patternColorSpaceRGB.SET
  def _setPatternColorSpaceRGB(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfEnginePrivate::patternColorSpaceRGB'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('patternColorSpaceRGB', value, int)
    #  writes the data member int QPdfEnginePrivate::patternColorSpaceRGB
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate20patternColorSpaceRGB', value,
    )

  @patternColorSpaceGrayscale.SET
  def _setPatternColorSpaceGrayscale(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QPdfEnginePrivate::patternColorSpaceGrayscale'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('patternColorSpaceGrayscale', value, int)
    #  writes the data member int
    #      QPdfEnginePrivate::patternColorSpaceGrayscale
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate26patternColorSpaceGrayscale', value,
    )

  @patternColorSpaceCMYK.SET
  def _setPatternColorSpaceCMYK(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfEnginePrivate::patternColorSpaceCMYK'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('patternColorSpaceCMYK', value, int)
    #  writes the data member int QPdfEnginePrivate::patternColorSpaceCMYK
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate21patternColorSpaceCMYK', value,
    )

  @pages.SET
  def _setPages(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<uint> QPdfEnginePrivate::pages'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('pages', value, QList['quint32'])
    #  writes the data member QList<uint> QPdfEnginePrivate::pages
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate5pages', self._valueOf(value),
    )

  @destCache.SET
  def _setDestCache(self, value: QList[DestInfo]) -> None:
    """
    Writes Qt's data member 'QList<QPdfEnginePrivate::DestInfo>
    QPdfEnginePrivate::destCache'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QPdfEnginePrivate.DestInfo](value)
    if not isinstance(value, QList[QPdfEnginePrivate.DestInfo]):
      raise TypeException(
          'destCache', value, QList[QPdfEnginePrivate.DestInfo])
    #  writes the data member QList<DestInfo> QPdfEnginePrivate::destCache
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate9destCache', self._valueOf(value),
    )

  @fileCache.SET
  def _setFileCache(self, value: QList[AttachmentInfo]) -> None:
    """
    Writes Qt's data member 'QList<QPdfEnginePrivate::AttachmentInfo>
    QPdfEnginePrivate::fileCache'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QPdfEnginePrivate.AttachmentInfo](value)
    if not isinstance(value, QList[QPdfEnginePrivate.AttachmentInfo]):
      raise TypeException(
          'fileCache', value, QList[QPdfEnginePrivate.AttachmentInfo])
    #  writes the data member QList<AttachmentInfo>
    #      QPdfEnginePrivate::fileCache
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate9fileCache', self._valueOf(value),
    )

  @xmpDocumentMetadata.SET
  def _setXmpDocumentMetadata(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QPdfEnginePrivate::xmpDocumentMetadata'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('xmpDocumentMetadata', value, QByteArray)
    #  writes the data member QByteArray
    #      QPdfEnginePrivate::xmpDocumentMetadata
    self.uglySide.call(
        'ritual_set_17QPdfEnginePrivate19xmpDocumentMetadata',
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPdfEnginePrivate::QPdfEnginePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#QPdfEnginePrivate
    """
    #  QPdfEnginePrivate::QPdfEnginePrivate()
    self._noteCreation(QPdfEnginePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QPdfEnginePrivateC1Ev',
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

  def q_func(self) -> Optional[QPdfEngine]:
    """
    Calls Qt's 'QPdfEngine *QPdfEnginePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#q_func

    Returns
    -------

    Optional[QPdfEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPdfEngine *QPdfEnginePrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QPdfEnginePrivate6q_funcEv')
    return QPdfEngine._cuteAt(address)

  def requestObject(self) -> int:
    """
    Calls Qt's 'uint QPdfEnginePrivate::requestObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#requestObject
    """
    #  uint QPdfEnginePrivate::requestObject()
    return self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate13requestObjectEv',
    )

  def writeHeader(self) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::writeHeader()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#writeHeader
    """
    #  void QPdfEnginePrivate::writeHeader()
    self.uglySide.call('ritual_ZN17QPdfEnginePrivate11writeHeaderEv')

  def writeTail(self) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::writeTail()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#writeTail
    """
    #  void QPdfEnginePrivate::writeTail()
    self.uglySide.call('ritual_ZN17QPdfEnginePrivate9writeTailEv')

  @overload(QImage, bool, int)
  def addImage(
      self,
      image: QImage,
      lossless: bool,
      serial_no: int,
  ) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QPdfEnginePrivate::addImage(const QImage &image, bool
    *bitmap, bool lossless, qint64 serial_no)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#addImage

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    lossless : bool
      Passed on as it is.

    serial_no : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'bitmap'.
    """
    #  int QPdfEnginePrivate::addImage(const QImage &image, bool *bitmap,
    #      bool lossless, qint64 serial_no)
    bitmap = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate8addImageERK6QImagePbbx',
        self._valueOf(image), ctypes.addressof(bitmap), lossless, serial_no,
    )
    return given, bitmap.value

  @overload(int)
  @overload(int, int)
  def addConstantAlphaObject(
      self,
      brushAlpha: int,
      penAlpha: int = 255,
  ) -> int:
    """
    Calls Qt's 'int QPdfEnginePrivate::addConstantAlphaObject(int brushAlpha,
    int penAlpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#addConstantAlphaObject

    Parameters
    ----------

    brushAlpha : int
      Passed on as it is.

    penAlpha : int
      Passed on as it is. May be left out, as in Qt: it is then 255.
    """
    #  int QPdfEnginePrivate::addConstantAlphaObject(int brushAlpha, int
    #      penAlpha)
    return self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate22addConstantAlphaObjectEii',
        brushAlpha, penAlpha,
    )

  @overload(QTransform)
  def addBrushPattern(self, matrix: QTransform) -> Tuple[int, bool, int]:
    """
    Calls Qt's 'int QPdfEnginePrivate::addBrushPattern(const QTransform
    &matrix, bool *specifyColor, int *gStateObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#addBrushPattern

    Parameters
    ----------

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    Tuple[int, bool, int]
      What Qt gave back. Then what Qt left in 'specifyColor' and
      'gStateObject'.
    """
    #  int QPdfEnginePrivate::addBrushPattern(const QTransform &matrix, bool
    #      *specifyColor, int *gStateObject)
    specifyColor = ctypes.c_bool()
    gStateObject = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate15addBrushPatternERK10QTransformPbPi',
        self._valueOf(matrix), ctypes.addressof(specifyColor),
        ctypes.addressof(gStateObject),
    )
    return given, specifyColor.value, gStateObject.value

  @overload(QPointF, QTextItemInt)
  def drawTextItem(self, p: QPointF, ti: QTextItemInt) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::drawTextItem(const QPointF &p, const
    QTextItemInt &ti)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#drawTextItem

    Parameters
    ----------

    p : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    ti : QTextItemInt
      Passed on as a value: Qt reads the C++ QTextItemInt, which stays
      Python's own.
    """
    #  void QPdfEnginePrivate::drawTextItem(const QPointF &p, const
    #      QTextItemInt &ti)
    self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate12drawTextItemERK7QPointFRK12QTextItem'
        'Int',
        self._valueOf(p, 'QPointF'), self._valueOf(ti),
    )

  def newPage(self) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::newPage()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#newPage
    """
    #  void QPdfEnginePrivate::newPage()
    self.uglySide.call('ritual_ZN17QPdfEnginePrivate7newPageEv')

  @overload(QBrush, QTransform)
  def gradientBrush(self, b: QBrush, matrix: QTransform) -> Tuple[int, int]:
    """
    Calls Qt's 'int QPdfEnginePrivate::gradientBrush(const QBrush &b, const
    QTransform &matrix, int *gStateObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#gradientBrush

    Parameters
    ----------

    b : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'gStateObject'.
    """
    #  int QPdfEnginePrivate::gradientBrush(const QBrush &b, const QTransform
    #      &matrix, int *gStateObject)
    gStateObject = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate13gradientBrushERK6QBrushRK10QTransfor'
        'mPi',
        self._valueOf(b), self._valueOf(matrix),
        ctypes.addressof(gStateObject),
    )
    return given, gStateObject.value

  @overload(QGradient, QTransform)
  @overload(NoneType, QTransform)
  @overload(QGradient, QTransform, bool)
  @overload(NoneType, QTransform, bool)
  def generateGradientShader(
      self,
      gradient: Optional[QGradient],
      matrix: QTransform,
      alpha: bool = False,
  ) -> int:
    """
    Calls Qt's 'int QPdfEnginePrivate::generateGradientShader(const QGradient
    *gradient, const QTransform &matrix, bool alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#generateGradientShader

    Parameters
    ----------

    gradient : Optional[QGradient]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    alpha : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  int QPdfEnginePrivate::generateGradientShader(const QGradient
    #      *gradient, const QTransform &matrix, bool alpha)
    return self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate22generateGradientShaderEPK9QGradientR'
        'K10QTransformb',
        self._addressOf(gradient), self._valueOf(matrix), alpha,
    )

  @overload(QLinearGradient, QTransform, bool)
  @overload(NoneType, QTransform, bool)
  def generateLinearGradientShader(
      self,
      lg: Optional[QLinearGradient],
      matrix: QTransform,
      alpha: bool,
  ) -> int:
    """
    Calls Qt's 'int QPdfEnginePrivate::generateLinearGradientShader(const
    QLinearGradient *lg, const QTransform &matrix, bool alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html

    Parameters
    ----------

    lg : Optional[QLinearGradient]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    alpha : bool
      Passed on as it is.
    """
    #  int QPdfEnginePrivate::generateLinearGradientShader(const
    #      QLinearGradient *lg, const QTransform &matrix, bool alpha)
    return self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate28generateLinearGradientShaderEPK15QLi'
        'nearGradientRK10QTransformb',
        self._addressOf(lg), self._valueOf(matrix), alpha,
    )

  @overload(QRadialGradient, QTransform, bool)
  @overload(NoneType, QTransform, bool)
  def generateRadialGradientShader(
      self,
      gradient: Optional[QRadialGradient],
      matrix: QTransform,
      alpha: bool,
  ) -> int:
    """
    Calls Qt's 'int QPdfEnginePrivate::generateRadialGradientShader(const
    QRadialGradient *gradient, const QTransform &matrix, bool alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html

    Parameters
    ----------

    gradient : Optional[QRadialGradient]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    alpha : bool
      Passed on as it is.
    """
    #  int QPdfEnginePrivate::generateRadialGradientShader(const
    #      QRadialGradient *gradient, const QTransform &matrix, bool alpha)
    return self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate28generateRadialGradientShaderEPK15QRa'
        'dialGradientRK10QTransformb',
        self._addressOf(gradient), self._valueOf(matrix), alpha,
    )

  @overload(QGradient, int, int, bool, bool)
  @overload(NoneType, int, int, bool, bool)
  def createShadingFunction(
      self,
      gradient: Optional[QGradient],
      from_: int,
      to: int,
      reflect: bool,
      alpha: bool,
  ) -> ShadingFunctionResult:
    """
    Calls Qt's 'ShadingFunctionResult
    QPdfEnginePrivate::createShadingFunction(const QGradient *gradient, int
    from, int to, bool reflect, bool alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#createShadingFunction

    Parameters
    ----------

    gradient : Optional[QGradient]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    from_ : int
      Passed on as it is.

    to : int
      Passed on as it is.

    reflect : bool
      Passed on as it is.

    alpha : bool
      Passed on as it is.

    Returns
    -------

    ShadingFunctionResult
      A new cute QPdfEnginePrivate::ShadingFunctionResult around the copy Qt
      gave back. Python owns it.
    """
    #  ShadingFunctionResult QPdfEnginePrivate::createShadingFunction(const
    #      QGradient *gradient, int from, int to, bool reflect, bool alpha)
    address = self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate21createShadingFunctionEPK9QGradientii'
        'bb',
        self._addressOf(gradient), from_, to, reflect, alpha,
    )
    return QPdfEnginePrivate.ShadingFunctionResult._cuteOwning(address)

  @overload(ColorDomain, QColor)
  def writeColor(self, domain: ColorDomain, color: QColor) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::writeColor(ColorDomain domain, const
    QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#writeColor

    Parameters
    ----------

    domain : ColorDomain
      Passed on as its number.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QPdfEnginePrivate::writeColor(ColorDomain domain, const QColor
    #      &color)
    self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate10writeColorENS_11ColorDomainERK6QColo'
        'r',
        domain.value, self._valueOf(color),
    )

  @overload(QDateTime)
  def writeInfo(self, date: QDateTime) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::writeInfo(const QDateTime &date)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#writeInfo

    Parameters
    ----------

    date : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  void QPdfEnginePrivate::writeInfo(const QDateTime &date)
    self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate9writeInfoERK9QDateTime',
        self._valueOf(date),
    )

  @overload(QDateTime)
  def writeXmpDocumentMetaData(self, date: QDateTime) -> int:
    """
    Calls Qt's 'int QPdfEnginePrivate::writeXmpDocumentMetaData(const
    QDateTime &date)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#writeXmpDocumentMetaData

    Parameters
    ----------

    date : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  int QPdfEnginePrivate::writeXmpDocumentMetaData(const QDateTime &date)
    return self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate24writeXmpDocumentMetaDataERK9QDateTim'
        'e',
        self._valueOf(date),
    )

  def writeOutputIntent(self) -> int:
    """
    Calls Qt's 'int QPdfEnginePrivate::writeOutputIntent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#writeOutputIntent
    """
    #  int QPdfEnginePrivate::writeOutputIntent()
    return self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate17writeOutputIntentEv',
    )

  def writePageRoot(self) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::writePageRoot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#writePageRoot
    """
    #  void QPdfEnginePrivate::writePageRoot()
    self.uglySide.call('ritual_ZN17QPdfEnginePrivate13writePageRootEv')

  def writeDestsRoot(self) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::writeDestsRoot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#writeDestsRoot
    """
    #  void QPdfEnginePrivate::writeDestsRoot()
    self.uglySide.call('ritual_ZN17QPdfEnginePrivate14writeDestsRootEv')

  def writeAttachmentRoot(self) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::writeAttachmentRoot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#writeAttachmentRoot
    """
    #  void QPdfEnginePrivate::writeAttachmentRoot()
    self.uglySide.call('ritual_ZN17QPdfEnginePrivate19writeAttachmentRootEv')

  def writeNamesRoot(self) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::writeNamesRoot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#writeNamesRoot
    """
    #  void QPdfEnginePrivate::writeNamesRoot()
    self.uglySide.call('ritual_ZN17QPdfEnginePrivate14writeNamesRootEv')

  def writeFonts(self) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::writeFonts()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#writeFonts
    """
    #  void QPdfEnginePrivate::writeFonts()
    self.uglySide.call('ritual_ZN17QPdfEnginePrivate10writeFontsEv')

  @overload(QFontSubset)
  @overload(NoneType)
  def embedFont(self, font: Optional[QFontSubset]) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::embedFont(QFontSubset *font)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#embedFont

    Parameters
    ----------

    font : Optional[QFontSubset]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPdfEnginePrivate::embedFont(QFontSubset *font)
    self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate9embedFontEP11QFontSubset',
        self._addressOf(font),
    )

  @overload(QByteArray, int, int, WriteImageOption, int, int)
  @overload(QByteArray, int, int, WriteImageOption, int, int, bool)
  @overload(QByteArray, int, int, WriteImageOption, int, int, bool, bool)
  def writeImage(
      self,
      data: QByteArray,
      width: int,
      height: int,
      option: WriteImageOption,
      maskObject: int,
      softMaskObject: int,
      dct: bool = False,
      isMono: bool = False,
  ) -> int:
    """
    Calls Qt's 'int QPdfEnginePrivate::writeImage(const QByteArray &data, int
    width, int height, WriteImageOption option, int maskObject, int
    softMaskObject, bool dct, bool isMono)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#writeImage

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    option : WriteImageOption
      Passed on as its number.

    maskObject : int
      Passed on as it is.

    softMaskObject : int
      Passed on as it is.

    dct : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    isMono : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  int QPdfEnginePrivate::writeImage(const QByteArray &data, int width,
    #      int height, WriteImageOption option, int maskObject, int
    #      softMaskObject, bool dct, bool isMono)
    return self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate10writeImageERK10QByteArrayiiNS_16Writ'
        'eImageOptionEiibb',
        self._valueOf(data), width, height, option.value, maskObject,
        softMaskObject, dct, isMono,
    )

  def writePage(self) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::writePage()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#writePage
    """
    #  void QPdfEnginePrivate::writePage()
    self.uglySide.call('ritual_ZN17QPdfEnginePrivate9writePageEv')

  @overload(int)
  @overload(int, bool)
  def addXrefEntry(self, object: int, printostr: bool = True) -> int:
    """
    Calls Qt's 'int QPdfEnginePrivate::addXrefEntry(int object, bool
    printostr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#addXrefEntry

    Parameters
    ----------

    object : int
      Passed on as it is.

    printostr : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  int QPdfEnginePrivate::addXrefEntry(int object, bool printostr)
    return self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate12addXrefEntryEib', object, printostr,
    )

  @overload(str)
  def printString(self, string: str) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::printString(QStringView string)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#printString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPdfEnginePrivate::printString(QStringView string)
    self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate11printStringE11QStringView', string,
    )

  @overload(QByteArrayView)
  def write(self, data: QByteArrayView) -> None:
    """
    Calls Qt's 'void QPdfEnginePrivate::write(QByteArrayView data)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfengineprivate.html#write

    Parameters
    ----------

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  void QPdfEnginePrivate::write(QByteArrayView data)
    self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate5writeE14QByteArrayView',
        self._valueOf(data),
    )

  @overload(bytes)
  def writeCompressed(self, src: bytes) -> int:
    """
    Calls Qt's 'int QPdfEnginePrivate::writeCompressed(const char *src, int
    len)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#writeCompressed

    Parameters
    ----------

    src : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  int QPdfEnginePrivate::writeCompressed(const char *src, int len)
    return self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate15writeCompressedEPKci', src, len(src),
    )

  @overload(QByteArray)
  def writeCompressed(self, data: QByteArray) -> int:
    """
    Calls Qt's 'int QPdfEnginePrivate::writeCompressed(const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#writeCompressed

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  int QPdfEnginePrivate::writeCompressed(const QByteArray &data)
    return self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate15writeCompressedERK10QByteArray',
        self._valueOf(data),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def writeCompressed(self, dev: Optional[QIODevice]) -> int:
    """
    Calls Qt's 'int QPdfEnginePrivate::writeCompressed(QIODevice *dev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfengineprivate.html#writeCompressed

    Parameters
    ----------

    dev : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QPdfEnginePrivate::writeCompressed(QIODevice *dev)
    return self.uglySide.call(
        'ritual_ZN17QPdfEnginePrivate15writeCompressedEP9QIODevice',
        self._addressOf(dev),
    )

  @staticmethod
  def xprintf(*__, **_) -> Never:
    """
    Qt's 'void QPdfEnginePrivate::xprintf(const char *fmt)': takes any number
    of arguments.
    """
    raise NotImplementedError(
        "'QPdfEnginePrivate.xprintf' has no cute function yet. Qt's 'void "
        "QPdfEnginePrivate::xprintf(const char *fmt)': takes any number of "
        "arguments.")
