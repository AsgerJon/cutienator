"""
QScxmlCompiler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/qscxmlcompiler.h, Qt 6.12.0. Changes made here are lost, save
#  'Loader.__doc__', 'Loader.__virtual_functions__', 'Loader.load', written
#  by hand on 2026-12-12, and '__init__', '__copy__', '__deepcopy__', written
#  by hand on 2026-12-15 and 2026-12-16, and '__has_reader__', '__init__' and
#  'compile', written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Taken out by hand on 2026-12-12:
#  'Loader.__virtual_left_out__', which held 'load' alone, now among the
#  virtual functions: the 'QStringList *errors' Qt hands it is a cute
#  QList[str] standing on Qt's own list.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QXmlStreamReader
  from . import QScxmlError, QScxmlStateMachine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlCompiler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlCompiler: a plain Python object standing in
  front of one C++ QScxmlCompiler.

  C++ hands a QScxmlCompiler around as a copy, so every C++ QScxmlCompiler
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QScxmlCompiler that has a ritual and that Python can
  call so far, 6 names in all: 'fileName', 'setFileName', 'loader',
  'setLoader', 'compile', 'errors'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlCompiler::~QScxmlCompiler()': the destructor: Python removes
    its C++ QScxmlCompiler by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QScxmlCompiler is created at the first use, not by
    'QScxmlCompiler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A QScxmlCompiler cannot be copied: 'copy.copy(x)', 'copy.deepcopy(x)'
    and 'QScxmlCompiler(x)' raise 'TypeError'. Qt writes no copy constructor
    for it, and the one C++ writes itself ends the program; see '__copy__'.
    Written by hand.
  """

  #  The classes Qt writes inside QScxmlCompiler, each a class in here as in
  #  C++.

  class Loader(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QScxmlCompiler::Loader: a plain Python object
    standing in front of one C++ QScxmlCompiler::Loader.

    What exists
    -----------

    Every function of Qt's QScxmlCompiler::Loader that has a ritual and that
    Python can call so far, 1 name in all: 'load'. It can be made from
    Python, in 1 way; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QScxmlCompiler::Loader::~Loader()': the destructor: Python never
      removes a C++ QScxmlCompiler::Loader.

    What to expect
    --------------

    - The C++ QScxmlCompiler::Loader is created at the first use, not by
      'QScxmlCompiler::Loader(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QScxmlCompiler::Loader.
    - A class of a program built on QScxmlCompiler::Loader writes 'load' in
      the shape of the cute function of the name, 'load(self, name,
      baseDir, errors)', and Qt calls it for each file a document names,
      as the 'src' of an '<invoke>' or a '<script>'. 'errors' is a cute
      'QList[str]' standing on the list Qt hands the function, None where
      Qt hands none: what the function appends to it Qt reads as errors
      once the function returns. It is Qt's for the call alone, so a
      program keeps a copy of it, never the list itself. (By hand,
      2026-12-12: 'load' was left out before.)
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QScxmlCompiler::Loader'

    #  A C++ QScxmlCompiler::Loader Python makes is of a Cute++ class, in
    #  which Python can take functions over. This ritual hands one over; see
    #  'CuteMixin._takeOver'.
    __take_ritual__ = 'ritual_take_QScxmlCompiler_Loader'

    #  The functions Qt calls itself that QScxmlCompiler::Loader is the first
    #  to declare. A class of a program built on it can write one anew, and
    #  Qt then calls that. For each name: the key C++ knows the function by,
    #  what it gives, and what it takes. Written by hand on 2026-12-12: the
    #  'QStringList *errors' of 'load' is handed as the cute QList[str]
    #  standing on Qt's own list, which the function appends its errors to.
    __virtual_functions__ = {
        'load': (
            ('_ZN14QScxmlCompiler6Loader4loadERK7QStringS3_P5QListIS1_E',
             ('address', 'value', 'QtCore:QByteArray'),
             (
                 ('address', 'text', ''),
                 ('address', 'text', ''),
                 ('address', 'list', 'QList|text'),
             )),
        ),
    }

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QScxmlCompiler::Loader::Loader()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlcompiler-loader.html#Loader
      """
      #  QScxmlCompiler::Loader::Loader()
      self._noteCreation(QScxmlCompiler.Loader, lambda: Rituals.callFrom(
          'QtScxml', 'ritual_ZN14QScxmlCompiler6LoaderC1Ev',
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

    @overload(str, str, QList[str])
    @overload(str, str, NoneType)
    @AbstractCute
    def load(
        self,
        name: str,
        baseDir: str,
        errors: Optional[QList[str]],
    ) -> QByteArray:
      """
      Qt's 'QByteArray QScxmlCompiler::Loader::load(const QString &name,
      const QString &baseDir, QStringList *errors)', an abstract method: a
      class built on QScxmlCompiler.Loader writes it, and Qt calls what it
      wrote. worktoy's '@abstract' makes no object of a class that leaves it
      unwritten. Written by hand on 2026-12-12: 'errors' is the cute
      QList[str] standing on the list Qt hands, see '__virtual_functions__'.

      Qt's own words: https://doc.qt.io/qt-6/qscxmlcompiler-loader.html#load

      Parameters
      ----------

      name : str
        The name of the file the document names, as its 'src' has it.

      baseDir : str
        The folder of the document being compiled, '' where it has no file
        name.

      errors : Optional[QList[str]]
        The cute QList[str] standing on the 'QStringList' Qt hands the
        function, for the call alone: each text appended to it is an error
        Qt reports for the file, and the file counts as not loaded when
        any is there. None where Qt hands no list.

      Returns
      -------

      QByteArray
        What the file holds, which Qt compiles, as a QByteArray: anything
        else, 'bytes' among it, is refused with TypeError where Python
        called Qt, so 'QByteArray(data)' is given in its place.

      Called on a loader Qt made, as 'compiler.loader()' gives Qt's own, it
      calls Qt's, which reads the file: what it could not read is added to
      'errors', and the QByteArray it gives is a copy the ritual made for
      Python.

      Raises
      ------

      NotImplementedError
        Called on an object of a class of a program built on
        QScxmlCompiler.Loader, as 'super().load(...)': Qt has no 'load' of
        its own to run.
      """
      #  Written by hand on 2026-12-14 (the ledger's P79): the call to Qt,
      #  for a loader Qt made of a class of its own. Qt is handed the C++
      #  list behind 'errors', or no address for None.
      #  QByteArray QScxmlCompiler::Loader::load(const QString &name, const
      #  QString &baseDir, QStringList *errors)
      if self.uglySide.isOurs():
        infoSpec = """Qt's QScxmlCompiler.Loader has no 'load' of its own:
        it is an abstract method, which '%s' writes itself."""
        info = infoSpec % type(self).__name__
        raise NotImplementedError(' '.join(info.split()))
      held = None if errors is None else self._valueOf(errors)
      address = self.uglySide.call(
          'ritual_ZN14QScxmlCompiler6Loader4loadERK7QStringS3_P5QListIS1_E',
          name, baseDir, held,
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlCompiler'

  #  Whether it was made with a QXmlStreamReader, which 'compile' reads by.
  #  Written by hand on 2026-12-23 (the ledger's P247).
  __has_reader__ = True

  #  What C++ makes a QScxmlCompiler of, unasked, where a QScxmlCompiler is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QScxmlCompiler is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QXmlStreamReader',)

  #  Qt's '~QScxmlCompiler()'. Naming it makes this a value class: Python
  #  owns every C++ QScxmlCompiler behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QScxmlCompilerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QScxmlCompiler::fileName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompiler.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QScxmlCompiler::fileName() const
    return self.uglySide.call('ritual_ZNK14QScxmlCompiler8fileNameEv')

  def loader(self) -> Optional[Loader]:
    """
    Calls Qt's 'Loader *QScxmlCompiler::loader() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompiler.html#loader

    Returns
    -------

    Optional[Loader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Loader *QScxmlCompiler::loader() const
    address = self.uglySide.call('ritual_ZNK14QScxmlCompiler6loaderEv')
    return QScxmlCompiler.Loader._cuteAt(address)

  def errors(self) -> QList[QScxmlError]:
    """
    Calls Qt's 'QList<QScxmlError> QScxmlCompiler::errors() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompiler.html#errors

    Returns
    -------

    QList[QScxmlError]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QScxmlError> QScxmlCompiler::errors() const
    address = self.uglySide.call('ritual_ZNK14QScxmlCompiler6errorsEv')
    from . import QScxmlError
    return QList[QScxmlError]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setFileName(self, fileName: str) -> None:
    """
    Calls Qt's 'void QScxmlCompiler::setFileName(const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompiler.html#setFileName

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QScxmlCompiler::setFileName(const QString &fileName)
    self.uglySide.call(
        'ritual_ZN14QScxmlCompiler11setFileNameERK7QString', fileName,
    )

  @overload(Loader)
  @overload(NoneType)
  def setLoader(self, newLoader: Optional[Loader]) -> None:
    """
    Calls Qt's 'void QScxmlCompiler::setLoader(Loader *newLoader)'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompiler.html#setLoader

    Parameters
    ----------

    newLoader : Optional[Loader]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScxmlCompiler::setLoader(Loader *newLoader)
    self.uglySide.call(
        'ritual_ZN14QScxmlCompiler9setLoaderEPNS_6LoaderE',
        self._addressOf(newLoader),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Never:
    """
    Refuses to copy a QScxmlCompiler. Written by hand on 2026-12-16 (the
    ledger's P114). Qt writes no copy constructor for the class, so C++
    writes one itself, which copies only the address of the data the
    QScxmlCompiler holds. The copy and the original would then both remove
    that one piece of data as they go, which ends the program.

    Raises
    ------

    TypeError
      Always.
    """
    infoSpec = """A QScxmlCompiler cannot be copied: Qt writes no copy
    constructor for it, and the one C++ writes itself copies only the
    address of its data, which the copy and the original would both
    remove as they go: that ends the program. Make a new QScxmlCompiler
    of a new QXmlStreamReader over the same document."""
    raise TypeError(' '.join(infoSpec.split()))

  def __deepcopy__(self, memo: dict) -> Never:
    """As '__copy__': a QScxmlCompiler cannot be copied, and
    'TypeError' says so."""
    return self.__copy__()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QXmlStreamReader)
  @overload(NoneType)
  def __init__(self, xmlReader: Optional[QXmlStreamReader]) -> None:
    """
    Calls Qt's 'QScxmlCompiler::QScxmlCompiler(QXmlStreamReader *xmlReader)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompiler.html#QScxmlCompiler

    Parameters
    ----------

    xmlReader : Optional[QXmlStreamReader]
      Passed on as the address of its C++ object, which 'compile' reads: it
      stays Python's own, and the QScxmlCompiler holds it for as long as it
      lives. None is passed on as no object.
    """
    #  QScxmlCompiler::QScxmlCompiler(QXmlStreamReader *xmlReader)
    self._noteCreation(QScxmlCompiler, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN14QScxmlCompilerC1EP16QXmlStreamReader',
        self._madeOnAddress(xmlReader),
    ))
    self._getUglySide()
    self.__has_reader__ = xmlReader is not None

  @overload(THIS)
  def __init__(self, other: QScxmlCompiler) -> None:
    """
    Refuses 'QScxmlCompiler(other)', the copy of a QScxmlCompiler, as
    '__copy__' does and for its reason: the constructor C++ writes itself,
    'QScxmlCompiler::QScxmlCompiler(const QScxmlCompiler &other)', which Qt
    does not write, ends the program when both objects go. Written by hand
    on 2026-12-16 (the ledger's P114); nothing reaches C++.

    Parameters
    ----------

    other : QScxmlCompiler
      Not read.

    Raises
    ------

    TypeError
      Always.
    """
    other.__copy__()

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

  def compile(self) -> Optional[QScxmlStateMachine]:
    """
    Calls Qt's 'QScxmlStateMachine *QScxmlCompiler::compile()'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompiler.html#compile

    Returns
    -------

    Optional[QScxmlStateMachine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlStateMachine *QScxmlCompiler::compile()
    if not self.__has_reader__:
      #  Qt reads by it at once: by hand on 2026-12-23 (the ledger's P247).
      infoSpec = """%r has no QXmlStreamReader to read a document by."""
      raise RuntimeError(' '.join((infoSpec % (self,)).split()))
    address = self.uglySide.call('ritual_ZN14QScxmlCompiler7compileEv')
    from . import QScxmlStateMachine
    return QScxmlStateMachine._cuteAt(address)
