"""
QWindowsMimeConverter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qwindowsmimeconverter.h, Qt 6.12.0. Changes made here are lost,
#  save '__init__', 'canConvertFromMime', 'convertFromMime',
#  'formatsForMime', 'mimeForFormat', '_handFormatsToQt',
#  '_createTakenCall', '__virtual_functions__', '__doc__', written by hand
#  on 2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt. Taken
#  out by hand on 2026-12-12: '__virtual_left_out__', which held
#  canConvertFromMime, convertFromMime, formatsForMime and mimeForFormat,
#  now among the virtual functions.
from __future__ import annotations

from typing import TYPE_CHECKING
from worktoy.waitaminute import TypeException

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Optional, Tuple

  from ..QtCore import QMetaType, QMimeData, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWindowsMimeConverter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWindowsMimeConverter: a plain Python object standing
  in front of one C++ QWindowsMimeConverter.

  What exists
  -----------

  Every function of Qt's QWindowsMimeConverter that has a ritual and that
  Python can call so far, 7 names in all: 'registerMimeType',
  'canConvertFromMime', 'convertFromMime', 'formatsForMime',
  'canConvertToMime', 'convertToMime', 'mimeForFormat'. Six of them are
  abstract methods, which a class built on QWindowsMimeConverter writes and
  Qt calls. An object of such a class can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWindowsMimeConverter::~QWindowsMimeConverter()': the destructor:
    Python never removes a C++ QWindowsMimeConverter.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QWindowsMimeConverter is made by '__init__' at once, not at the
    first use: Qt's constructor registers it.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWindowsMimeConverter, and Qt does not
    either. Qt registers it as it is made; Qt's documentation says Qt
    removes a converter made on the heap as the QGuiApplication ends, but
    in Qt 6.12 the registry of Qt's platform plugin removes only the
    converters of its own. So the converter stays registered until the
    program ends, and Qt calls it at every use of the clipboard or of drag
    and drop: the object of the program has to be kept that long, as an
    attribute of the main window or of a module. Where Python let go of
    it, Qt's call raises 'RuntimeError' where Python was; see
    'CuteMixin._findTaker'.
  - The class is of Windows alone, as is the C++ class; its rituals are in
    the target file of Windows alone, and Qt's platform plugins for
    Windows, 'windows' and 'direct2d', are the ones a converter is made
    for.
  - Windows' FORMATETC, which Qt hands and takes, is 'bytes' in Python, as
    many as C++'s 'sizeof(FORMATETC)' (32 on Windows of 64 bits): the
    whole struct, as 'ctypes' or 'struct' read and make it. Windows'
    STGMEDIUM to fill, and IDataObject, are an address, a whole number.
  - A class of a program built on QWindowsMimeConverter writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
    'formatsForMime' gives a list of the bytes of each FORMATETC, which
    '_handFormatsToQt' turns into Qt's QList<FORMATETC>; see
    '_createTakenCall'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def registerMimeType(mimeType: str) -> int:
    """
    Calls Qt's 'int QWindowsMimeConverter::registerMimeType(const QString
    &mimeType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsmimeconverter.html#registerMimeType

    Parameters
    ----------

    mimeType : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QWindowsMimeConverter::registerMimeType(const QString &mimeType)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN21QWindowsMimeConverter16registerMimeTypeERK7QString',
        mimeType,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWindowsMimeConverter'

  #  A C++ QWindowsMimeConverter Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWindowsMimeConverter'

  #  The functions Qt calls itself that QWindowsMimeConverter is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  #  Written by hand on 2026-12-12: each FORMATETC crosses as bytes, the
  #  Cute++ class handing its size after it; 'formatsForMime' is called
  #  through '_handFormatsToQt', which gives the address of the
  #  QList<FORMATETC> made of the bytes the program's function gives; see
  #  '_createTakenCall'.
  __virtual_functions__ = {
      'canConvertFromMime': (
          ('_ZNK21QWindowsMimeConverter18canConvertFromMimeERK12tagFORMATET'
           'CPK9QMimeData',
           ('bool', 'number', ''),
           (
               ('address', 'bytes', '1'),
               ('long long', 'length', ''),
               ('address', 'address', 'QtCore:QMimeData'),
           )),
      ),
      'convertFromMime': (
          ('_ZNK21QWindowsMimeConverter15convertFromMimeERK12tagFORMATETCPK'
           '9QMimeDataP12tagSTGMEDIUM',
           ('bool', 'number', ''),
           (
               ('address', 'bytes', '1'),
               ('long long', 'length', ''),
               ('address', 'address', 'QtCore:QMimeData'),
               ('address', 'memory', ''),
           )),
      ),
      'formatsForMime': (
          ('_ZNK21QWindowsMimeConverter14formatsForMimeERK7QStringPK9QMimeD'
           'ata',
           ('address', 'memory', ''),
           (
               ('address', 'text', ''),
               ('address', 'address', 'QtCore:QMimeData'),
           )),
      ),
      'canConvertToMime': (
          ('_ZNK21QWindowsMimeConverter16canConvertToMimeERK7QStringP11IDat'
           'aObject',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
               ('address', 'memory', ''),
           )),
      ),
      'convertToMime': (
          ('_ZNK21QWindowsMimeConverter13convertToMimeERK7QStringP11IDataOb'
           'ject9QMetaType',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'text', ''),
               ('address', 'memory', ''),
               ('address', 'value', 'QtCore:QMetaType'),
           )),
      ),
      'mimeForFormat': (
          ('_ZNK21QWindowsMimeConverter13mimeForFormatERK12tagFORMATETC',
           ('address', 'text', ''),
           (
               ('address', 'bytes', '1'),
               ('long long', 'length', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, int)
  @overload(str, NoneType)
  @AbstractCute
  def canConvertToMime(self, mimeType: str, pDataObj: Optional[int]) -> bool:
    """
    Qt's 'bool QWindowsMimeConverter::canConvertToMime(const QString
    &mimeType, IDataObject *pDataObj) const', an abstract method: a class
    built on QWindowsMimeConverter writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsmimeconverter.html#canConvertToMime

    Parameters
    ----------

    mimeType : str
      Passed on as it is: a QString is made of it for the call.

    pDataObj : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QWindowsMimeConverter, as 'super().canConvertToMime(mimeType,
      pDataObj)': Qt has no 'canConvertToMime' of its own to run.
    """
    #  bool QWindowsMimeConverter::canConvertToMime(const QString &mimeType,
    #      IDataObject *pDataObj) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QWindowsMimeConverter has no 'canConvertToMime'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK21QWindowsMimeConverter16canConvertToMimeERK7QStringP11I'
        'DataObject',
        mimeType, pDataObj,
    )

  @overload(str, int, object)
  @overload(str, NoneType, object)
  @AbstractCute
  def convertToMime(
      self,
      mimeType: str,
      pDataObj: Optional[int],
      preferredType: QMetaType,
  ) -> QVariant:
    """
    Qt's 'QVariant QWindowsMimeConverter::convertToMime(const QString
    &mimeType, IDataObject *pDataObj, QMetaType preferredType) const', an
    abstract method: a class built on QWindowsMimeConverter writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsmimeconverter.html#convertToMime

    Parameters
    ----------

    mimeType : str
      Passed on as it is: a QString is made of it for the call.

    pDataObj : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.

    preferredType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QWindowsMimeConverter, as 'super().convertToMime(mimeType, pDataObj,
      preferredType)': Qt has no 'convertToMime' of its own to run.
    """
    #  QVariant QWindowsMimeConverter::convertToMime(const QString &mimeType,
    #      IDataObject *pDataObj, QMetaType preferredType) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QWindowsMimeConverter has no 'convertToMime' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK21QWindowsMimeConverter13convertToMimeERK7QStringP11IDat'
        'aObject9QMetaType',
        mimeType, pDataObj, self._valueOf(preferredType),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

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

  @overload()
  def __init__(self) -> None:
    """
    Makes the C++ QWindowsMimeConverter at once, by Qt's
    'QWindowsMimeConverter::QWindowsMimeConverter()', which registers it
    with Qt's platform plugin for Windows: from then on Qt calls the
    functions the class wrote, as it converts data of the clipboard or of
    a drag and drop. Written by hand on 2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsmimeconverter.html#QWindowsMimeConverter

    QWindowsMimeConverter has abstract methods, so worktoy refuses
    'QWindowsMimeConverter()' itself with 'MissingImplementation': only an
    object of a class built on it that writes all six is made, and its
    C++ object is of the Cute++ class, which calls them. Qt reads the
    platform plugin as it makes one, and C++ has no converter without it,
    so the call is refused before C++ where the QGuiApplication runs on
    another plugin, as 'offscreen' or 'minimal' on Windows, or on another
    system. Qt's two plugins for Windows take it: 'windows', and
    'direct2d', whose platform is built on that of 'windows'. Neither
    Python nor Qt removes the converter; see the class docstring.

    Raises
    ------

    RuntimeError
      There is no QGuiApplication yet, or its platform plugin is not one
      of Qt's plugins for Windows, 'windows' or 'direct2d'.
    """
    from . import QGuiApplication
    from ..QtCore import QCoreApplication
    if not isinstance(QCoreApplication.instance(), QGuiApplication):
      infoSpec = """A QWindowsMimeConverter is made after the
      QGuiApplication, as Qt says: Qt's constructor registers it with the
      platform plugin of the application, and there is none yet."""
      raise RuntimeError(' '.join(infoSpec.split()))
    #  Qt's plugins whose platform is a QWindowsIntegration, which Qt's
    #  constructor registers the converter with: 'direct2d' builds its
    #  QWindowsDirect2DIntegration on that of 'windows'.
    platform = QGuiApplication.platformName()
    if platform not in ('windows', 'direct2d'):
      infoSpec = """A QWindowsMimeConverter is registered with Qt's
      platform plugin for Windows, 'windows' or 'direct2d', and the
      QGuiApplication runs on '%s', which takes none."""
      raise RuntimeError(' '.join((infoSpec % platform).split()))
    #  QWindowsMimeConverter::QWindowsMimeConverter()
    self._noteCreation(QWindowsMimeConverter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QWindowsMimeConverterC1Ev'))
    self._getUglySide()

  def _handFormatsToQt(
      self,
      mimeType: str,
      mimeData: Optional[QMimeData],
  ) -> int:
    """
    Calls the 'formatsForMime' a class of a program wrote, which Qt calls
    through the Cute++ class, and gives the address of a new
    QList<FORMATETC> made of what it gave, which the Cute++ class takes
    over and removes; see '_createTakenCall'. Written by hand on
    2026-12-12, on the hand rituals
    'ritual_cute_windows_mime_formatetc_size',
    'ritual_cute_windows_mime_formats_make' and
    'ritual_cute_windows_mime_formats_add'.

    What the function wrote gives is read whole before C++ sees any of
    it: an iterable, as a list, a tuple or a generator, of the bytes of
    each FORMATETC, a 'bytes', 'bytearray' or 'memoryview' each, as many
    as C++'s 'sizeof(FORMATETC)'.

    Parameters
    ----------

    mimeType : str
      The text Qt hands, handed on to the function written.

    mimeData : Optional[QMimeData]
      The QMimeData Qt hands, handed on to the function written.

    Returns
    -------

    int
      The address of the new list.

    Raises
    ------

    TypeException
      What the function wrote gave is no iterable of bytes.

    ValueError
      Bytes of another length than C++'s 'sizeof(FORMATETC)'.
    """
    given = self.formatsForMime(mimeType, mimeData)
    try:
      items = list(given)
    except TypeError as reason:
      raise TypeException('formatsForMime', given, list) from reason
    formats = []  # type: List[bytes]
    for item in items:
      if not isinstance(item, (bytes, bytearray, memoryview)):
        raise TypeException('formatsForMime', item, bytes)
      formats.append(bytes(item))
    size = Rituals.callFrom(
        'QtGui', 'ritual_cute_windows_mime_formatetc_size')
    for data in formats:
      if len(data) != size:
        infoSpec = """'formatsForMime' gave a FORMATETC of %d bytes, and
        Windows' FORMATETC has %d."""
        raise ValueError(' '.join((infoSpec % (len(data), size)).split()))
    made = Rituals.callFrom('QtGui', 'ritual_cute_windows_mime_formats_make')
    try:
      for data in formats:
        Rituals.callFrom(
            'QtGui', 'ritual_cute_windows_mime_formats_add', made, data)
    except BaseException:
      Rituals.callFrom(
          'QtGui', 'ritual_drop_QWindowsMimeConverter__QList_FORMATETC',
          made)
      raise
    return made

  @classmethod
  def _createTakenCall(
      cls,
      name: str,
      gives: Tuple[str, str, str],
      takes: Tuple[Tuple[str, str, str], ...],
  ) -> Any:
    """
    Makes the function C++ calls in the place of a function of Qt that a
    class of a program built on QWindowsMimeConverter wrote anew, as
    'CuteMixin._createTakenCall' makes it, with one difference, for
    'formatsForMime': Qt takes back a QList<FORMATETC>, which no cute
    class holds, and the function the program wrote gives a list of bytes,
    as its cute function says. So the function C++ calls in its place
    calls '_handFormatsToQt', which calls the program's 'formatsForMime'
    and gives the address of the list of C++ made of what it gave, as the
    'memory' that '__virtual_functions__' names for it. Written by hand on
    2026-12-12: 'CuteMixin' turns what a function of a program gives into
    what C++ takes back by the kind of it alone, and has no kind for a
    list of a struct of Windows.
    """
    if name == 'formatsForMime':
      name = '_handFormatsToQt'
    return super(QWindowsMimeConverter, cls)._createTakenCall(
        name, gives, takes)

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

  #  Written by hand on 2026-12-12, with 'object' in the place of the
  #  QMimeData: a signature naming the waiting QMimeData would hide the
  #  declaration from worktoy's 'ABCMeta' as the class is made, and no
  #  object would be refused; see QAbstractNativeEventFilter.
  @overload(bytes, object)
  @AbstractCute
  def canConvertFromMime(
      self,
      formatetc: bytes,
      mimeData: Optional[QMimeData],
  ) -> bool:
    """
    Qt's 'bool QWindowsMimeConverter::canConvertFromMime(const FORMATETC
    &formatetc, const QMimeData *mimeData) const', an abstract method: a
    class built on QWindowsMimeConverter writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten. Written by hand on 2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsmimeconverter.html#canConvertFromMime

    Parameters
    ----------

    formatetc : bytes
      Windows' FORMATETC Qt hands, a copy of the whole struct, as many
      bytes as C++'s 'sizeof(FORMATETC)'.

    mimeData : Optional[QMimeData]
      The cute object standing for the QMimeData Qt hands, which Qt keeps
      owning. None where Qt hands none.

    Returns
    -------

    bool
      Whether the converter can convert the data to the format.
    """
    #  Written by hand on 2026-12-13.
    infoSpec = """cutienator has no call to Qt's 'canConvertFromMime'
    written yet, for an object Qt made, and '%s' has none of Python's."""
    info = infoSpec % type(self).__name__
    raise NotImplementedError(' '.join(info.split()))

  @overload(bytes, object, int)
  @overload(bytes, object, NoneType)
  @AbstractCute
  def convertFromMime(
      self,
      formatetc: bytes,
      mimeData: Optional[QMimeData],
      pmedium: Optional[int],
  ) -> bool:
    """
    Qt's 'bool QWindowsMimeConverter::convertFromMime(const FORMATETC
    &formatetc, const QMimeData *mimeData, STGMEDIUM *pmedium) const', an
    abstract method: a class built on QWindowsMimeConverter writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten. Written by hand on 2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsmimeconverter.html#convertFromMime

    Parameters
    ----------

    formatetc : bytes
      Windows' FORMATETC Qt hands, a copy of the whole struct, as many
      bytes as C++'s 'sizeof(FORMATETC)'.

    mimeData : Optional[QMimeData]
      The cute object standing for the QMimeData Qt hands, which Qt keeps
      owning. None where Qt hands none.

    pmedium : Optional[int]
      The address of Windows' STGMEDIUM Qt hands to fill, a whole number,
      as a 'c_void_p' of ctypes holds it: the function writes the data it
      converted there itself, as C++ does. None where Qt hands no address.

    Returns
    -------

    bool
      Whether the conversion was made.
    """
    #  Written by hand on 2026-12-13.
    infoSpec = """cutienator has no call to Qt's 'convertFromMime'
    written yet, for an object Qt made, and '%s' has none of Python's."""
    info = infoSpec % type(self).__name__
    raise NotImplementedError(' '.join(info.split()))

  @overload(str, object)
  @AbstractCute
  def formatsForMime(
      self,
      mimeType: str,
      mimeData: Optional[QMimeData],
  ) -> List[bytes]:
    """
    Qt's 'QList<FORMATETC> QWindowsMimeConverter::formatsForMime(const
    QString &mimeType, const QMimeData *mimeData) const', an abstract
    method: a class built on QWindowsMimeConverter writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten. Written by hand on 2026-12-12: no cute class holds
    Windows' FORMATETC, so the function gives a list of the bytes of each,
    which '_handFormatsToQt' makes Qt's QList<FORMATETC> of.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsmimeconverter.html#formatsForMime

    Parameters
    ----------

    mimeType : str
      The text Qt hands.

    mimeData : Optional[QMimeData]
      The cute object standing for the QMimeData Qt hands, which Qt keeps
      owning. None where Qt hands none.

    Returns
    -------

    List[bytes]
      For each format of Windows the data can be given in, the bytes of
      its FORMATETC, as many as C++'s 'sizeof(FORMATETC)'; any iterable of
      'bytes', 'bytearray' or 'memoryview' is taken. An empty list for
      none.
    """
    #  Written by hand on 2026-12-13.
    infoSpec = """cutienator has no call to Qt's 'formatsForMime'
    written yet, for an object Qt made, and '%s' has none of Python's."""
    info = infoSpec % type(self).__name__
    raise NotImplementedError(' '.join(info.split()))

  @overload(bytes)
  @AbstractCute
  def mimeForFormat(self, formatetc: bytes) -> str:
    """
    Qt's 'QString QWindowsMimeConverter::mimeForFormat(const FORMATETC
    &formatetc) const', an abstract method: a class built on
    QWindowsMimeConverter writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.
    Written by hand on 2026-12-12.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsmimeconverter.html#mimeForFormat

    Parameters
    ----------

    formatetc : bytes
      Windows' FORMATETC Qt hands, a copy of the whole struct, as many
      bytes as C++'s 'sizeof(FORMATETC)'.

    Returns
    -------

    str
      The MIME type made of the format, or an empty text where the
      converter does not take the format.
    """
    #  Written by hand on 2026-12-13.
    infoSpec = """cutienator has no call to Qt's 'mimeForFormat'
    written yet, for an object Qt made, and '%s' has none of Python's."""
    info = infoSpec % type(self).__name__
    raise NotImplementedError(' '.join(info.split()))
