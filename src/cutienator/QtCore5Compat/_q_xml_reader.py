"""
QXmlReader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/qxml.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QXmlContentHandler, QXmlDTDHandler, QXmlDeclHandler
  from . import QXmlEntityResolver, QXmlErrorHandler, QXmlInputSource
  from . import QXmlLexicalHandler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlContentHandler = WAIT['QXmlContentHandler']
  QXmlDTDHandler = WAIT['QXmlDTDHandler']
  QXmlDeclHandler = WAIT['QXmlDeclHandler']
  QXmlEntityResolver = WAIT['QXmlEntityResolver']
  QXmlErrorHandler = WAIT['QXmlErrorHandler']
  QXmlInputSource = WAIT['QXmlInputSource']
  QXmlLexicalHandler = WAIT['QXmlLexicalHandler']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QXmlReader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QXmlReader: a plain Python object standing in front
  of one C++ QXmlReader.

  What exists
  -----------

  Every function of Qt's QXmlReader that has a ritual and that Python can
  call so far, 19 names in all: 'feature', 'setFeature', 'hasFeature',
  'property', 'setProperty', 'hasProperty', 'setEntityResolver',
  'entityResolver', 'setDTDHandler', 'DTDHandler', 'setContentHandler',
  'contentHandler', 'setErrorHandler', 'errorHandler', 'setLexicalHandler',
  'lexicalHandler', 'setDeclHandler', 'declHandler', 'parse'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlReader::~QXmlReader()': the destructor: Python never removes a
    C++ QXmlReader.

  What to expect
  --------------

  - The C++ QXmlReader is created at the first use, not by 'QXmlReader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QXmlReader.
  - A class of a program built on QXmlReader writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXmlReader'

  #  A C++ QXmlReader Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QXmlReader'

  #  The functions Qt calls itself that QXmlReader is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'feature': (
          ('_ZNK10QXmlReader7featureERK7QStringPb',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'setFeature': (
          ('_ZN10QXmlReader10setFeatureERK7QStringb',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('bool', 'number', ''),
           )),
      ),
      'hasFeature': (
          ('_ZNK10QXmlReader10hasFeatureERK7QString',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'property': (
          ('_ZNK10QXmlReader8propertyERK7QStringPb',
           ('address', 'memory', ''),
           (
               ('address', 'text', ''),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'setProperty': (
          ('_ZN10QXmlReader11setPropertyERK7QStringPv',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'memory', ''),
           )),
      ),
      'hasProperty': (
          ('_ZNK10QXmlReader11hasPropertyERK7QString',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'setEntityResolver': (
          ('_ZN10QXmlReader17setEntityResolverEP18QXmlEntityResolver',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore5Compat:QXmlEntityResolver'),
           )),
      ),
      'entityResolver': (
          ('_ZNK10QXmlReader14entityResolverEv',
           ('address', 'address', 'QtCore5Compat:QXmlEntityResolver'),
           ()),
      ),
      'setDTDHandler': (
          ('_ZN10QXmlReader13setDTDHandlerEP14QXmlDTDHandler',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore5Compat:QXmlDTDHandler'),
           )),
      ),
      'DTDHandler': (
          ('_ZNK10QXmlReader10DTDHandlerEv',
           ('address', 'address', 'QtCore5Compat:QXmlDTDHandler'),
           ()),
      ),
      'setContentHandler': (
          ('_ZN10QXmlReader17setContentHandlerEP18QXmlContentHandler',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore5Compat:QXmlContentHandler'),
           )),
      ),
      'contentHandler': (
          ('_ZNK10QXmlReader14contentHandlerEv',
           ('address', 'address', 'QtCore5Compat:QXmlContentHandler'),
           ()),
      ),
      'setErrorHandler': (
          ('_ZN10QXmlReader15setErrorHandlerEP16QXmlErrorHandler',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore5Compat:QXmlErrorHandler'),
           )),
      ),
      'errorHandler': (
          ('_ZNK10QXmlReader12errorHandlerEv',
           ('address', 'address', 'QtCore5Compat:QXmlErrorHandler'),
           ()),
      ),
      'setLexicalHandler': (
          ('_ZN10QXmlReader17setLexicalHandlerEP18QXmlLexicalHandler',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore5Compat:QXmlLexicalHandler'),
           )),
      ),
      'lexicalHandler': (
          ('_ZNK10QXmlReader14lexicalHandlerEv',
           ('address', 'address', 'QtCore5Compat:QXmlLexicalHandler'),
           ()),
      ),
      'setDeclHandler': (
          ('_ZN10QXmlReader14setDeclHandlerEP15QXmlDeclHandler',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore5Compat:QXmlDeclHandler'),
           )),
      ),
      'declHandler': (
          ('_ZNK10QXmlReader11declHandlerEv',
           ('address', 'address', 'QtCore5Compat:QXmlDeclHandler'),
           ()),
      ),
      'parse': (
          ('_ZN10QXmlReader5parseERK15QXmlInputSource',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore5Compat:QXmlInputSource'),
           )),
          ('_ZN10QXmlReader5parseEPK15QXmlInputSource',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore5Compat:QXmlInputSource'),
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

  @overload(str)
  @abstract
  def feature(self, name: str) -> Tuple[bool, bool]:
    """
    Qt's 'bool QXmlReader::feature(const QString &name, bool *ok) const', an
    abstract method: a class built on QXmlReader writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#feature

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[bool, bool]
      The result Qt takes, then the number Qt takes back for 'ok', written
      nowhere where Qt hands no place for it.
    """

  @overload(str)
  @abstract
  def hasFeature(self, name: str) -> bool:
    """
    Qt's 'bool QXmlReader::hasFeature(const QString &name) const', an
    abstract method: a class built on QXmlReader writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#hasFeature

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str)
  @abstract
  def property(self, name: str) -> Tuple[Optional[int], bool]:
    """
    Qt's 'void *QXmlReader::property(const QString &name, bool *ok) const',
    an abstract method: a class built on QXmlReader writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#property

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[Optional[int], bool]
      The result Qt takes, then the number Qt takes back for 'ok', written
      nowhere where Qt hands no place for it.
    """

  @overload(str)
  @abstract
  def hasProperty(self, name: str) -> bool:
    """
    Qt's 'bool QXmlReader::hasProperty(const QString &name) const', an
    abstract method: a class built on QXmlReader writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#hasProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """

  @abstract
  def entityResolver(self) -> Optional[QXmlEntityResolver]:
    """
    Qt's 'QXmlEntityResolver *QXmlReader::entityResolver() const', an
    abstract method: a class built on QXmlReader writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#entityResolver

    Returns
    -------

    Optional[QXmlEntityResolver]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def DTDHandler(self) -> Optional[QXmlDTDHandler]:
    """
    Qt's 'QXmlDTDHandler *QXmlReader::DTDHandler() const', an abstract
    method: a class built on QXmlReader writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#DTDHandler

    Returns
    -------

    Optional[QXmlDTDHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def contentHandler(self) -> Optional[QXmlContentHandler]:
    """
    Qt's 'QXmlContentHandler *QXmlReader::contentHandler() const', an
    abstract method: a class built on QXmlReader writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#contentHandler

    Returns
    -------

    Optional[QXmlContentHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def errorHandler(self) -> Optional[QXmlErrorHandler]:
    """
    Qt's 'QXmlErrorHandler *QXmlReader::errorHandler() const', an abstract
    method: a class built on QXmlReader writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#errorHandler

    Returns
    -------

    Optional[QXmlErrorHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def lexicalHandler(self) -> Optional[QXmlLexicalHandler]:
    """
    Qt's 'QXmlLexicalHandler *QXmlReader::lexicalHandler() const', an
    abstract method: a class built on QXmlReader writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#lexicalHandler

    Returns
    -------

    Optional[QXmlLexicalHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def declHandler(self) -> Optional[QXmlDeclHandler]:
    """
    Qt's 'QXmlDeclHandler *QXmlReader::declHandler() const', an abstract
    method: a class built on QXmlReader writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#declHandler

    Returns
    -------

    Optional[QXmlDeclHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, bool)
  @abstract
  def setFeature(self, name: str, value: bool) -> None:
    """
    Qt's 'void QXmlReader::setFeature(const QString &name, bool value)', an
    abstract method: a class built on QXmlReader writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#setFeature

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : bool
      Passed on as it is.
    """

  @overload(str, object)
  @abstract
  def setProperty(self, name: str, value: Optional[int]) -> None:
    """
    Qt's 'void QXmlReader::setProperty(const QString &name, void *value)', an
    abstract method: a class built on QXmlReader writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#setProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.
    """

  @overload(QXmlEntityResolver)
  @overload(NoneType)
  @abstract
  def setEntityResolver(self, handler: Optional[QXmlEntityResolver]) -> None:
    """
    Qt's 'void QXmlReader::setEntityResolver(QXmlEntityResolver *handler)',
    an abstract method: a class built on QXmlReader writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#setEntityResolver

    Parameters
    ----------

    handler : Optional[QXmlEntityResolver]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QXmlDTDHandler)
  @overload(NoneType)
  @abstract
  def setDTDHandler(self, handler: Optional[QXmlDTDHandler]) -> None:
    """
    Qt's 'void QXmlReader::setDTDHandler(QXmlDTDHandler *handler)', an
    abstract method: a class built on QXmlReader writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#setDTDHandler

    Parameters
    ----------

    handler : Optional[QXmlDTDHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QXmlContentHandler)
  @overload(NoneType)
  @abstract
  def setContentHandler(self, handler: Optional[QXmlContentHandler]) -> None:
    """
    Qt's 'void QXmlReader::setContentHandler(QXmlContentHandler *handler)',
    an abstract method: a class built on QXmlReader writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#setContentHandler

    Parameters
    ----------

    handler : Optional[QXmlContentHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QXmlErrorHandler)
  @overload(NoneType)
  @abstract
  def setErrorHandler(self, handler: Optional[QXmlErrorHandler]) -> None:
    """
    Qt's 'void QXmlReader::setErrorHandler(QXmlErrorHandler *handler)', an
    abstract method: a class built on QXmlReader writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#setErrorHandler

    Parameters
    ----------

    handler : Optional[QXmlErrorHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QXmlLexicalHandler)
  @overload(NoneType)
  @abstract
  def setLexicalHandler(self, handler: Optional[QXmlLexicalHandler]) -> None:
    """
    Qt's 'void QXmlReader::setLexicalHandler(QXmlLexicalHandler *handler)',
    an abstract method: a class built on QXmlReader writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#setLexicalHandler

    Parameters
    ----------

    handler : Optional[QXmlLexicalHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QXmlDeclHandler)
  @overload(NoneType)
  @abstract
  def setDeclHandler(self, handler: Optional[QXmlDeclHandler]) -> None:
    """
    Qt's 'void QXmlReader::setDeclHandler(QXmlDeclHandler *handler)', an
    abstract method: a class built on QXmlReader writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#setDeclHandler

    Parameters
    ----------

    handler : Optional[QXmlDeclHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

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
    Notes what was given, for Qt's 'QXmlReader::QXmlReader()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#QXmlReader
    """
    #  QXmlReader::QXmlReader()
    self._noteCreation(QXmlReader, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN10QXmlReaderC1Ev',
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

  @overload(QXmlInputSource)
  @abstract
  def parse(self, input: QXmlInputSource) -> bool:
    """
    Qt's 'bool QXmlReader::parse(const QXmlInputSource &input)', an abstract
    method: a class built on QXmlReader writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#parse

    Parameters
    ----------

    input : QXmlInputSource
      Passed on as a value: Qt reads the C++ QXmlInputSource, which stays
      Python's own.
    """

  @overload(NoneType)
  @abstract
  def parse(self, input: Optional[QXmlInputSource]) -> bool:
    """
    Qt's 'bool QXmlReader::parse(const QXmlInputSource *input)', an abstract
    method: a class built on QXmlReader writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#parse

    Parameters
    ----------

    input : Optional[QXmlInputSource]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
