"""
QXmlReader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/qxml.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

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
  'lexicalHandler', 'setDeclHandler', 'declHandler', 'parse'. None can be
  made from Python: one comes out of a function of another class that gives
  one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlReader::~QXmlReader()': the destructor: Python never removes a
    C++ QXmlReader.

  What has no ritual
  ------------------

  1 of the 22 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the C++ class of ours does not fill in every function it
  leaves open.

  What to expect
  --------------

  - The C++ QXmlReader is created at the first use, not by 'QXmlReader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QXmlReader.
  - Each name of Qt's QXmlReader that has no cute function yet, '__init__',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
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

  #  A C++ QXmlReader Python makes is of a C++ class of ours, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QXmlReader'

  #  The functions Qt calls itself that QXmlReader is the first to declare
  #  and that cannot be handed to Python yet, each as Qt declares it. A class
  #  of a program that writes one of them anew is refused, since Qt would
  #  never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'feature': (
          'bool QXmlReader::feature(const QString &, bool *) const',
      ),
      'property': (
          'void *QXmlReader::property(const QString &, bool *) const',
      ),
      'setProperty': (
          'void QXmlReader::setProperty(const QString &, void *)',
      ),
  }

  #  The functions Qt calls itself that QXmlReader is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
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
  def feature(self, name: str) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool QXmlReader::feature(const QString &name, bool *ok)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#feature

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  bool QXmlReader::feature(const QString &name, bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK10QXmlReader7featureERK7QStringPb',
        name, ctypes.addressof(ok),
    )
    return given, ok.value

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
  def property(self, name: str) -> Tuple[Optional[int], bool]:
    """
    Calls Qt's 'void *QXmlReader::property(const QString &name, bool *ok)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlreader.html#property

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[Optional[int], bool]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address. Then what Qt left in 'ok'.
    """
    #  void *QXmlReader::property(const QString &name, bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK10QXmlReader8propertyERK7QStringPb',
        name, ctypes.addressof(ok),
    )
    return given, ok.value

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
  def setProperty(self, name: str, value: object) -> None:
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

    value : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QXmlReader::QXmlReader()': the class is abstract, so C++ cannot
    make one, and the C++ class of ours does not fill in every function it
    leaves open.
    """
    raise NotImplementedError(
        "'QXmlReader.__init__' has no cute function yet. Qt's "
        "'QXmlReader::QXmlReader()': the class is abstract, so C++ cannot "
        "make one, and the C++ class of ours does not fill in every "
        "function it leaves open.")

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
