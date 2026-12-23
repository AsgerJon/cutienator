"""
QPdfDocument binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPdf/qpdfdocument.h, Qt 6.12.0. Changes made here are lost, save 'load',
#  'close', written by hand on 2026-12-15, and '__picture_bytes_ceiling__',
#  '__selection_length_ceiling__', '_refuseNoPage', '_refusePictureSize',
#  '_refusePictureFormat', 'pagePointSize', 'pageLabel', 'render',
#  'getSelection', 'getSelectionAtIndex', 'getAllText', written by hand on
#  2026-12-20, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QObject
from ..QtGui import QImage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QAbstractListModel, QIODevice, QMetaObject, QPointF
  from ..QtCore import QSize, QSizeF, QVariant
  from ..QtGui import QColor
  from . import QPdfDocumentRenderOptions, QPdfSelection
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QIODevice = WAIT['QIODevice']
  QPdfDocumentRenderOptions = WAIT['QPdfDocumentRenderOptions']
  QPointF = WAIT['QPointF']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPdfDocument(QObject):
  """
  The cute side of Qt's QPdfDocument: a plain Python object standing in front
  of one C++ QPdfDocument.

  It is built on the cute 'QObject', as Qt's QPdfDocument is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPdfDocument that has a ritual and that Python can
  call so far, 23 names in all: 'metaObject', 'tr', 'load', 'status',
  'setPassword', 'password', 'metaData', 'error', 'close', 'pageCount',
  'pagePointSize', 'pageLabel', 'pageIndexForLabel', 'pageModel', 'render',
  'getSelection', 'getSelectionAtIndex', 'getAllText', 'passwordChanged',
  'passwordRequired', 'statusChanged', 'pageCountChanged',
  'pageModelChanged'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPdfDocument::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QPdfDocument::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QPdfDocument::~QPdfDocument()': the destructor: Python never
    removes a C++ QPdfDocument.

  What has no ritual
  ------------------

  3 of the 32 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QPdfDocument is created by 'QPdfDocument(...)' at once, as Qt
    watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPdfDocument.
  - Qt tells when it has removed the C++ QPdfDocument. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The enums Qt writes inside QPdfDocument, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Error(CuteNum, scoped=True):
    """
    The enum 'QPdfDocument::Error' of Qt, with the 7 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    NULL = Kee[int](0)
    Unknown = Kee[int](1)
    DataNotYetAvailable = Kee[int](2)
    FileNotFound = Kee[int](3)
    InvalidFileFormat = Kee[int](4)
    IncorrectPassword = Kee[int](5)
    UnsupportedSecurityScheme = Kee[int](6)

  class MetaDataField(CuteNum, scoped=True):
    """
    The enum 'QPdfDocument::MetaDataField' of Qt, with the 8 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Title = Kee[int](0)
    Subject = Kee[int](1)
    Author = Kee[int](2)
    Keywords = Kee[int](3)
    Producer = Kee[int](4)
    Creator = Kee[int](5)
    CreationDate = Kee[int](6)
    ModificationDate = Kee[int](7)

  class PageModelRole(CuteNum, scoped=True):
    """
    The enum 'QPdfDocument::PageModelRole' of Qt, with the 3 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Label = Kee[int](256)
    PointSize = Kee[int](257)
    NRoles = Kee[int](258)

  class Status(CuteNum, scoped=True):
    """
    The enum 'QPdfDocument::Status' of Qt, with the 5 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    Null = Kee[int](0)
    Loading = Kee[int](1)
    Ready = Kee[int](2)
    Unloading = Kee[int](3)
    Error = Kee[int](4)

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
    Calls Qt's 'QString QPdfDocument::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#tr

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
    #  QString QPdfDocument::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtPdf', 'ritual_ZN12QPdfDocument2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPdfDocument'
  #  The signals Qt declares in QPdfDocument, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = (
      'passwordChanged', 'passwordRequired', 'statusChanged',
      'pageCountChanged', 'pageModelChanged',
  )

  #  A C++ QPdfDocument Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPdfDocument'
  #  The most bytes a picture of one page may hold: 654 MB, a Legal page
  #  (8.5 by 14 inches, the longest common paper) drawn at 1200 dots per
  #  inch (QPrinter's high resolution), 4 bytes for each dot: a page is
  #  printed so, as Qt's QWebEngineView.print does. 'render' makes the
  #  whole picture and fills it before it draws, whatever size it is asked
  #  for. A page wanted bigger is drawn in parts, each named by
  #  'QPdfDocumentRenderOptions.setScaledClipRect'. Written by hand on
  #  2026-12-20.
  __picture_bytes_ceiling__ = 4 * 10200 * 16800
  #  The most characters one selection may ask for: 'getSelectionAtIndex'
  #  makes room for 'maxLength' characters, 2 bytes each, and fills it with
  #  zeros before it reads any. A million (2 MB) is far more than a page
  #  holds: a page full of small print holds under 10 000. Written by hand
  #  on 2026-12-20.
  __selection_length_ceiling__ = 1000000

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPdfDocument::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPdfDocument::metaObject() const
    address = self.uglySide.call('ritual_ZNK12QPdfDocument10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def status(self) -> Status:
    """
    Calls Qt's 'Status QPdfDocument::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status QPdfDocument::status() const
    return QPdfDocument.Status(self.uglySide.call(
        'ritual_ZNK12QPdfDocument6statusEv',
    ))

  def password(self) -> str:
    """
    Calls Qt's 'QString QPdfDocument::password() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#password

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPdfDocument::password() const
    return self.uglySide.call('ritual_ZNK12QPdfDocument8passwordEv')

  @overload(MetaDataField)
  def metaData(self, field: MetaDataField) -> QVariant:
    """
    Calls Qt's 'QVariant QPdfDocument::metaData(MetaDataField field) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#metaData

    Parameters
    ----------

    field : MetaDataField
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QPdfDocument::metaData(MetaDataField field) const
    address = self.uglySide.call(
        'ritual_ZNK12QPdfDocument8metaDataENS_13MetaDataFieldE', field.value,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def error(self) -> Error:
    """
    Calls Qt's 'Error QPdfDocument::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#error

    Returns
    -------

    Error
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Error(number)' gives.
    """
    #  Error QPdfDocument::error() const
    return QPdfDocument.Error(self.uglySide.call(
        'ritual_ZNK12QPdfDocument5errorEv',
    ))

  def pageCount(self) -> int:
    """
    Calls Qt's 'int QPdfDocument::pageCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#pageCount
    """
    #  int QPdfDocument::pageCount() const
    return self.uglySide.call('ritual_ZNK12QPdfDocument9pageCountEv')

  @overload(int)
  def pagePointSize(self, page: int) -> QSizeF:
    """
    Calls Qt's 'QSizeF QPdfDocument::pagePointSize(int page) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#pagePointSize

    Parameters
    ----------

    page : int
      Passed on as it is, once it is a page of the document; see
      '_refuseNoPage'.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      'page' is no page of the document; see '_refuseNoPage'.
    """
    #  QSizeF QPdfDocument::pagePointSize(int page) const
    self._refuseNoPage(page, 'pagePointSize')
    address = self.uglySide.call(
        'ritual_ZNK12QPdfDocument13pagePointSizeEi', page,
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setPassword(self, password: str) -> None:
    """
    Calls Qt's 'void QPdfDocument::setPassword(const QString &password)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#setPassword

    Parameters
    ----------

    password : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPdfDocument::setPassword(const QString &password)
    self.uglySide.call(
        'ritual_ZN12QPdfDocument11setPasswordERK7QString', password,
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
    Calls Qt's 'QPdfDocument::QPdfDocument()' at once: Qt watches the object
    from then on.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#QPdfDocument
    """
    #  QPdfDocument::QPdfDocument()
    self._noteCreation(QPdfDocument, lambda: Rituals.callFrom(
        'QtPdf', 'ritual_ZN12QPdfDocumentC1Ev',
    ))

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Calls Qt's 'QPdfDocument::QPdfDocument(QObject *parent)' at once: Qt
    watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#QPdfDocument

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPdfDocument::QPdfDocument(QObject *parent)
    self._noteCreation(QPdfDocument, lambda: Rituals.callFrom(
        'QtPdf', 'ritual_ZN12QPdfDocumentC1EP7QObject',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def load(self, fileName: str) -> Error:
    """
    Calls Qt's 'Error QPdfDocument::load(const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#load

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Error
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Error(number)' gives.
    """
    #  Error QPdfDocument::load(const QString &fileName)
    return QPdfDocument.Error(self.uglySide.call(
        'ritual_ZN12QPdfDocument4loadERK7QString', fileName,
    ))

  @overload(QIODevice)
  @overload(NoneType)
  def load(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QPdfDocument::load(QIODevice *device)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#load

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt goes on reading as
      pages are drawn: it stays Python's own, and the QPdfDocument holds it
      until another one is loaded, or 'close', or goes. None is passed on as
      no object.
    """
    #  void QPdfDocument::load(QIODevice *device)
    self.uglySide.call(
        'ritual_ZN12QPdfDocument4loadEP9QIODevice',
        self._heldAddressOf(device),
    )
    self._holdDevice(device)

  def close(self) -> None:
    """
    Calls Qt's 'void QPdfDocument::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#close
    """
    #  void QPdfDocument::close()
    self.uglySide.call('ritual_ZN12QPdfDocument5closeEv')
    #  Qt reads no device any more.
    self._holdDevice(None)

  def _refuseNoPage(self, page: int, function: str) -> None:
    """
    Refuses a page the document does not have, before 'function' hands it
    to Qt. Written by hand on 2026-12-20: Qt answers such a page with an
    empty result, and 'pageLabel' with a label made up for it ('page + 1').

    Raises
    ------

    IndexError
      'page' is below 0, or not below 'pageCount()'.
    """
    count = QPdfDocument.pageCount(self)
    if not 0 <= page < count:
      infoSpec = """Qt's 'QPdfDocument::%s' was given page %d of a document
      of %d pages, numbered from 0."""
      info = infoSpec % (function, page, count)
      raise IndexError(' '.join(info.split()))

  @classmethod
  def _refusePictureSize(cls, imageSize: QSize, function: str) -> None:
    """
    Refuses a picture of a page holding more than
    '__picture_bytes_ceiling__', before 'function' hands its size to Qt.
    Written by hand on 2026-12-20: Qt makes the picture, 4 bytes for each
    dot, and fills it before it draws the page. A size of no dots passes:
    Qt answers it with an empty QImage.

    Raises
    ------

    ValueError
      The picture would hold more than '__picture_bytes_ceiling__' bytes.
    """
    width, height = imageSize.width(), imageSize.height()
    if width <= 0 or height <= 0:
      return
    if 4 * width * height > cls.__picture_bytes_ceiling__:
      infoSpec = """Qt's '%s' was asked for a picture of %d x %d dots,
      which would hold %d MB; a picture of a page may hold at most %d MB.
      A page wanted bigger is drawn in parts, each named by
      'QPdfDocumentRenderOptions.setScaledClipRect'."""
      info = infoSpec % (
          function, width, height, round(4 * width * height / 2 ** 20),
          round(cls.__picture_bytes_ceiling__ / 2 ** 20))
      raise ValueError(' '.join(info.split()))

  @staticmethod
  def _refusePictureFormat(format: QImage.Format, function: str) -> None:
    """
    Refuses a format of picture the page cannot be drawn into, before
    'function' hands it to Qt. Written by hand on 2026-12-20: PDFium, which
    draws the pages for QtPdf, draws only into a picture of 32 bits for
    each dot, and leaves any other one as Qt filled it, blank.

    Raises
    ------

    ValueError
      'format' has other than 32 bits for each dot.
    """
    bits = QImage.toPixelFormat(format).bitsPerPixel()
    if bits != 32:
      infoSpec = """Qt's '%s' draws a page only into a picture of 32 bits
      for each dot, and leaves any other blank; %s has %d."""
      info = infoSpec % (function, format, bits)
      raise ValueError(' '.join(info.split()))

  @overload(int)
  def pageLabel(self, page: int) -> str:
    """
    Calls Qt's 'QString QPdfDocument::pageLabel(int page)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#pageLabel

    Parameters
    ----------

    page : int
      Passed on as it is, once it is a page of the document; see
      '_refuseNoPage'.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    IndexError
      'page' is no page of the document; see '_refuseNoPage'.
    """
    #  QString QPdfDocument::pageLabel(int page)
    self._refuseNoPage(page, 'pageLabel')
    return self.uglySide.call('ritual_ZN12QPdfDocument9pageLabelEi', page)

  @overload(str)
  def pageIndexForLabel(self, label: str) -> int:
    """
    Calls Qt's 'int QPdfDocument::pageIndexForLabel(const QString &label)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfdocument.html#pageIndexForLabel

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QPdfDocument::pageIndexForLabel(const QString &label)
    return self.uglySide.call(
        'ritual_ZN12QPdfDocument17pageIndexForLabelERK7QString', label,
    )

  def pageModel(self) -> Optional[QAbstractListModel]:
    """
    Calls Qt's 'QAbstractListModel *QPdfDocument::pageModel()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#pageModel

    Returns
    -------

    Optional[QAbstractListModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractListModel *QPdfDocument::pageModel()
    address = self.uglySide.call('ritual_ZN12QPdfDocument9pageModelEv')
    from ..QtCore import QAbstractListModel
    return QAbstractListModel._cuteAt(address)

  @overload(int, QSize)
  @overload(int, QSize, QPdfDocumentRenderOptions)
  @overload(int, QSize, QPdfDocumentRenderOptions, QImage.Format)
  @overload(int, QSize, QPdfDocumentRenderOptions, QImage.Format, QColor)
  def render(
      self,
      page: int,
      imageSize: QSize,
      options: Optional[QPdfDocumentRenderOptions] = None,
      format: QImage.Format = QImage.Format.Format_ARGB32,
      fillColor: Optional[QColor] = None,
  ) -> QImage:
    """
    Calls Qt's 'QImage QPdfDocument::render(int page, QSize imageSize,
    QPdfDocumentRenderOptions options, QImage::Format format, QColor
    fillColor)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#render

    Parameters
    ----------

    page : int
      Passed on as it is, once it is a page of the document; see
      '_refuseNoPage'.

    imageSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
      The picture may hold at most 654 MB, 4 bytes for each dot; see
      '_refusePictureSize'.

    options : Optional[QPdfDocumentRenderOptions]
      Passed on as a value: Qt reads the C++ QPdfDocumentRenderOptions, which
      stays Python's own. May be left out, as in Qt: a new
      'QPdfDocumentRenderOptions()' is then passed on.

    format : QImage.Format
      Passed on as its number. May be left out, as in Qt: it is then
      QImage.Format.Format_ARGB32. A format of 32 bits for each dot; see
      '_refusePictureFormat'.

    fillColor : Optional[QColor]
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own. May be left out, as in Qt: a new
      'QColor(Qt.GlobalColor.transparent)' is then passed on.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      'page' is no page of the document; see '_refuseNoPage'.

    ValueError
      The picture would hold more than 654 MB, or 'format' has other than
      32 bits for each dot.
    """
    #  QImage QPdfDocument::render(int page, QSize imageSize,
    #      QPdfDocumentRenderOptions options, QImage::Format format, QColor
    #      fillColor)
    self._refuseNoPage(page, 'render')
    self._refusePictureSize(imageSize, 'QPdfDocument::render')
    self._refusePictureFormat(format, 'QPdfDocument::render')
    if options is None:
      from . import QPdfDocumentRenderOptions
      options = QPdfDocumentRenderOptions()
    if fillColor is None:
      from ..QtGui import QColor
      fillColor = QColor(Qt.GlobalColor.transparent)
    address = self.uglySide.call(
        'ritual_ZN12QPdfDocument6renderEi5QSize25QPdfDocumentRenderOptionsN'
        '6QImage6FormatE6QColor',
        page, self._valueOf(imageSize), self._valueOf(options), format.value,
        self._valueOf(fillColor),
    )
    return QImage._cuteOwning(address)

  @overload(int, QPointF, QPointF)
  def getSelection(
      self,
      page: int,
      start: QPointF,
      end: QPointF,
  ) -> QPdfSelection:
    """
    Calls Qt's 'QPdfSelection QPdfDocument::getSelection(int page, QPointF
    start, QPointF end)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#getSelection

    Parameters
    ----------

    page : int
      Passed on as it is, once it is a page of the document; see
      '_refuseNoPage'.

    start : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    end : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPdfSelection
      A new cute QPdfSelection around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      'page' is no page of the document; see '_refuseNoPage'.
    """
    #  QPdfSelection QPdfDocument::getSelection(int page, QPointF start,
    #      QPointF end)
    self._refuseNoPage(page, 'getSelection')
    address = self.uglySide.call(
        'ritual_ZN12QPdfDocument12getSelectionEi7QPointFS0_',
        page, self._valueOf(start), self._valueOf(end),
    )
    from . import QPdfSelection
    return QPdfSelection._cuteOwning(address)

  @overload(int, int, int)
  def getSelectionAtIndex(
      self,
      page: int,
      startIndex: int,
      maxLength: int,
  ) -> QPdfSelection:
    """
    Calls Qt's 'QPdfSelection QPdfDocument::getSelectionAtIndex(int page, int
    startIndex, int maxLength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfdocument.html#getSelectionAtIndex

    Parameters
    ----------

    page : int
      Passed on as it is, once it is a page of the document; see
      '_refuseNoPage'.

    startIndex : int
      Passed on as it is, from 0.

    maxLength : int
      Passed on as it is, from 0 to a million: Qt makes room for as many
      characters before it reads any; see '__selection_length_ceiling__'.

    Returns
    -------

    QPdfSelection
      A new cute QPdfSelection around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      'page' is no page of the document; see '_refuseNoPage'.

    ValueError
      'startIndex' or 'maxLength' is below 0 (Qt answers an empty selection
      whose start and end it leaves unset), or 'maxLength' is over a
      million.
    """
    #  QPdfSelection QPdfDocument::getSelectionAtIndex(int page, int
    #      startIndex, int maxLength)
    self._refuseNoPage(page, 'getSelectionAtIndex')
    if startIndex < 0 or maxLength < 0:
      infoSpec = """Qt's 'QPdfDocument::getSelectionAtIndex' takes a
      place and a length from 0, not %d and %d: it answers them with an
      empty selection whose start and end it leaves unset."""
      info = infoSpec % (startIndex, maxLength)
      raise ValueError(' '.join(info.split()))
    if maxLength > self.__selection_length_ceiling__:
      infoSpec = """Qt's 'QPdfDocument::getSelectionAtIndex' makes room
      for 'maxLength' characters, 2 bytes each, before it reads any, and
      was asked for %d; a selection may ask for at most %d, far more than
      a page holds."""
      info = infoSpec % (maxLength, self.__selection_length_ceiling__)
      raise ValueError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN12QPdfDocument19getSelectionAtIndexEiii',
        page, startIndex, maxLength,
    )
    from . import QPdfSelection
    return QPdfSelection._cuteOwning(address)

  @overload(int)
  def getAllText(self, page: int) -> QPdfSelection:
    """
    Calls Qt's 'QPdfSelection QPdfDocument::getAllText(int page)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#getAllText

    Parameters
    ----------

    page : int
      Passed on as it is, once it is a page of the document; see
      '_refuseNoPage'.

    Returns
    -------

    QPdfSelection
      A new cute QPdfSelection around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      'page' is no page of the document; see '_refuseNoPage'.
    """
    #  QPdfSelection QPdfDocument::getAllText(int page)
    self._refuseNoPage(page, 'getAllText')
    address = self.uglySide.call(
        'ritual_ZN12QPdfDocument10getAllTextEi', page,
    )
    from . import QPdfSelection
    return QPdfSelection._cuteOwning(address)

  def passwordChanged(self) -> None:
    """
    Calls Qt's 'void QPdfDocument::passwordChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#passwordChanged
    """
    #  void QPdfDocument::passwordChanged()
    self.uglySide.call('ritual_ZN12QPdfDocument15passwordChangedEv')

  def passwordRequired(self) -> None:
    """
    Calls Qt's 'void QPdfDocument::passwordRequired()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#passwordRequired
    """
    #  void QPdfDocument::passwordRequired()
    self.uglySide.call('ritual_ZN12QPdfDocument16passwordRequiredEv')

  @overload(Status)
  def statusChanged(self, status: Status) -> None:
    """
    Calls Qt's 'void QPdfDocument::statusChanged(QPdfDocument::Status
    status)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#statusChanged

    Parameters
    ----------

    status : Status
      Passed on as its number.
    """
    #  void QPdfDocument::statusChanged(QPdfDocument::Status status)
    self.uglySide.call(
        'ritual_ZN12QPdfDocument13statusChangedENS_6StatusE', status.value,
    )

  @overload(int)
  def pageCountChanged(self, pageCount: int) -> None:
    """
    Calls Qt's 'void QPdfDocument::pageCountChanged(int pageCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#pageCountChanged

    Parameters
    ----------

    pageCount : int
      Passed on as it is.
    """
    #  void QPdfDocument::pageCountChanged(int pageCount)
    self.uglySide.call(
        'ritual_ZN12QPdfDocument16pageCountChangedEi', pageCount,
    )

  def pageModelChanged(self) -> None:
    """
    Calls Qt's 'void QPdfDocument::pageModelChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfdocument.html#pageModelChanged
    """
    #  void QPdfDocument::pageModelChanged()
    self.uglySide.call('ritual_ZN12QPdfDocument16pageModelChangedEv')
