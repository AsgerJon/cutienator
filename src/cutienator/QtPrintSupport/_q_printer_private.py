"""
QPrinterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPrintSupport/6.12.0/QtPrintSupport/private/qprinter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPrinterPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QSet
from ..QtGui import QPagedPaintDevice
from . import QPrintEngine, QPrinter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QVariant
  from . import QPrinterInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPrinterInfo = WAIT['QPrinterInfo']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPrinterPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPrinterPrivate: a plain Python object standing in
  front of one C++ QPrinterPrivate.

  C++ hands a QPrinterPrivate around as a copy, so every C++ QPrinterPrivate
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPrinterPrivate that has a ritual and that Python
  can call so far, 9 names in all: 'q_func', 'get', 'init',
  'findValidPrinter', 'initEngines', 'changeEngines', 'setPreviewMode',
  'previewMode', 'setProperty'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QPrinterPrivate that Python can read
  are attributes, 15 in all: 'printerMode', 'outputFormat', 'pdfVersion',
  'printEngine', 'paintEngine', 'realPrintEngine', 'realPaintEngine',
  'previewEngine', 'q_ptr', 'printRange', 'use_default_engine',
  'had_default_engines', 'validPrinter', 'hasCustomPageMargins',
  'm_properties'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPrinter *QPrinterPrivate::q_func() const': takes in Python
    what 'QPrinter *QPrinterPrivate::q_func()' takes.
  - Qt's 'QPrinterPrivate::~QPrinterPrivate()': the destructor: Python
    removes its C++ QPrinterPrivate by it, and has no other use for it.
  - Qt's 'QList<const QPicture *> QPrinterPrivate::previewPages() const':
    gives a type Python has no way to take yet.
  - Qt's 'writes the data member QPrinter::PdfVersion
    QPrinterPrivate::pdfVersion': names the enum 'QPrinter::PdfVersion',
    whose class cannot be named here.

  What to expect
  --------------

  - The C++ QPrinterPrivate is created at the first use, not by
    'QPrinterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPrinterPrivate back gives a copy the ritual made for
    Python, in a new cute QPrinterPrivate.
  - Each name of Qt's QPrinterPrivate that has no cute function yet,
    'previewPages', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPrinter)
  @overload(NoneType)
  def get(printer: Optional[QPrinter]) -> Optional[QPrinterPrivate]:
    """
    Calls Qt's 'QPrinterPrivate *QPrinterPrivate::get(QPrinter *printer)'.

    Qt's own words: https://doc.qt.io/qt-6/qprinterprivate.html#get

    Parameters
    ----------

    printer : Optional[QPrinter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPrinterPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPrinterPrivate *QPrinterPrivate::get(QPrinter *printer)
    address = Rituals.callFrom(
        'QtPrintSupport', 'ritual_ZN15QPrinterPrivate3getEP8QPrinter',
        CuteMixin._addressOf(printer),
    )
    return QPrinterPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPrinterPrivate'

  #  What C++ makes a QPrinterPrivate of, unasked, where a QPrinterPrivate is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QPrinterPrivate is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QPrinter',)

  #  Qt's '~QPrinterPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QPrinterPrivate behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QPrinterPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPrinterPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  printerMode = Field()
  outputFormat = Field()
  pdfVersion = Field()
  printEngine = Field()
  paintEngine = Field()
  realPrintEngine = Field()
  realPaintEngine = Field()
  previewEngine = Field()
  q_ptr = Field()
  printRange = Field()
  use_default_engine = Field()
  had_default_engines = Field()
  validPrinter = Field()
  hasCustomPageMargins = Field()
  m_properties = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @printerMode.GET
  def _getPrinterMode(self) -> QPrinter.PrinterMode:
    """
    Reads Qt's data member 'QPrinter::PrinterMode
    QPrinterPrivate::printerMode'.
    """
    #  reads the data member QPrinter::PrinterMode
    #      QPrinterPrivate::printerMode
    return QPrinter.PrinterMode(self.uglySide.call(
        'ritual_get_15QPrinterPrivate11printerMode',
    ))

  @outputFormat.GET
  def _getOutputFormat(self) -> QPrinter.OutputFormat:
    """
    Reads Qt's data member 'QPrinter::OutputFormat
    QPrinterPrivate::outputFormat'.
    """
    #  reads the data member QPrinter::OutputFormat
    #      QPrinterPrivate::outputFormat
    return QPrinter.OutputFormat(self.uglySide.call(
        'ritual_get_15QPrinterPrivate12outputFormat',
    ))

  @pdfVersion.GET
  def _getPdfVersion(self) -> QPagedPaintDevice.PdfVersion:
    """
    Reads Qt's data member 'QPrinter::PdfVersion
    QPrinterPrivate::pdfVersion'.
    """
    #  reads the data member QPrinter::PdfVersion QPrinterPrivate::pdfVersion
    return QPagedPaintDevice.PdfVersion(self.uglySide.call(
        'ritual_get_15QPrinterPrivate10pdfVersion',
    ))

  @printEngine.GET
  def _getPrintEngine(self) -> Optional[QPrintEngine]:
    """
    Reads Qt's data member 'QPrintEngine * QPrinterPrivate::printEngine'.
    """
    #  reads the data member QPrintEngine * QPrinterPrivate::printEngine
    address = self.uglySide.call('ritual_get_15QPrinterPrivate11printEngine')
    return QPrintEngine._cuteAt(address)

  @paintEngine.GET
  def _getPaintEngine(self) -> Optional[QPaintEngine]:
    """
    Reads Qt's data member 'QPaintEngine * QPrinterPrivate::paintEngine'.
    """
    #  reads the data member QPaintEngine * QPrinterPrivate::paintEngine
    address = self.uglySide.call('ritual_get_15QPrinterPrivate11paintEngine')
    from ..QtGui import QPaintEngine
    return QPaintEngine._cuteAt(address)

  @realPrintEngine.GET
  def _getRealPrintEngine(self) -> Optional[QPrintEngine]:
    """
    Reads Qt's data member 'QPrintEngine * QPrinterPrivate::realPrintEngine'.
    """
    #  reads the data member QPrintEngine * QPrinterPrivate::realPrintEngine
    address = self.uglySide.call(
        'ritual_get_15QPrinterPrivate15realPrintEngine',
    )
    return QPrintEngine._cuteAt(address)

  @realPaintEngine.GET
  def _getRealPaintEngine(self) -> Optional[QPaintEngine]:
    """
    Reads Qt's data member 'QPaintEngine * QPrinterPrivate::realPaintEngine'.
    """
    #  reads the data member QPaintEngine * QPrinterPrivate::realPaintEngine
    address = self.uglySide.call(
        'ritual_get_15QPrinterPrivate15realPaintEngine',
    )
    from ..QtGui import QPaintEngine
    return QPaintEngine._cuteAt(address)

  @previewEngine.GET
  def _getPreviewEngine(self) -> Optional[QPreviewPaintEngine]:
    """
    Reads Qt's data member 'QPreviewPaintEngine *
    QPrinterPrivate::previewEngine'.
    """
    #  reads the data member QPreviewPaintEngine *
    #      QPrinterPrivate::previewEngine
    address = self.uglySide.call(
        'ritual_get_15QPrinterPrivate13previewEngine',
    )
    from . import QPreviewPaintEngine
    return QPreviewPaintEngine._cuteAt(address)

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QPrinter]:
    """
    Reads Qt's data member 'QPrinter * QPrinterPrivate::q_ptr'.
    """
    #  reads the data member QPrinter * QPrinterPrivate::q_ptr
    address = self.uglySide.call('ritual_get_15QPrinterPrivate5q_ptr')
    return QPrinter._cuteAt(address)

  @printRange.GET
  def _getPrintRange(self) -> QPrinter.PrintRange:
    """
    Reads Qt's data member 'QPrinter::PrintRange
    QPrinterPrivate::printRange'.
    """
    #  reads the data member QPrinter::PrintRange QPrinterPrivate::printRange
    return QPrinter.PrintRange(self.uglySide.call(
        'ritual_get_15QPrinterPrivate10printRange',
    ))

  @use_default_engine.GET
  def _getUse_default_engine(self) -> int:
    """
    Reads Qt's data member 'uint QPrinterPrivate::use_default_engine'.
    """
    #  reads the data member uint QPrinterPrivate::use_default_engine
    return self.uglySide.call(
        'ritual_get_15QPrinterPrivate18use_default_engine',
    )

  @had_default_engines.GET
  def _getHad_default_engines(self) -> int:
    """
    Reads Qt's data member 'uint QPrinterPrivate::had_default_engines'.
    """
    #  reads the data member uint QPrinterPrivate::had_default_engines
    return self.uglySide.call(
        'ritual_get_15QPrinterPrivate19had_default_engines',
    )

  @validPrinter.GET
  def _getValidPrinter(self) -> int:
    """
    Reads Qt's data member 'uint QPrinterPrivate::validPrinter'.
    """
    #  reads the data member uint QPrinterPrivate::validPrinter
    return self.uglySide.call('ritual_get_15QPrinterPrivate12validPrinter')

  @hasCustomPageMargins.GET
  def _getHasCustomPageMargins(self) -> int:
    """
    Reads Qt's data member 'uint QPrinterPrivate::hasCustomPageMargins'.
    """
    #  reads the data member uint QPrinterPrivate::hasCustomPageMargins
    return self.uglySide.call(
        'ritual_get_15QPrinterPrivate20hasCustomPageMargins',
    )

  @m_properties.GET
  def _getM_properties(self) -> QSet[QPrintEngine.PrintEnginePropertyKey]:
    """
    Reads Qt's data member 'QSet<QPrintEngine::PrintEnginePropertyKey>
    QPrinterPrivate::m_properties' in place: what it gives stands for the
    member itself, and a change made through it changes this QPrinterPrivate.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QPrintEngine::PrintEnginePropertyKey>
    #      QPrinterPrivate::m_properties
    address = self.uglySide.call(
        'ritual_get_15QPrinterPrivate12m_properties',
    )
    return QSet[QPrintEngine.PrintEnginePropertyKey]._cuteInside(address, self)

  def previewMode(self) -> bool:
    """
    Calls Qt's 'bool QPrinterPrivate::previewMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprinterprivate.html#previewMode
    """
    #  bool QPrinterPrivate::previewMode() const
    return self.uglySide.call('ritual_ZNK15QPrinterPrivate11previewModeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @printerMode.SET
  def _setPrinterMode(self, value: QPrinter.PrinterMode) -> None:
    """
    Writes Qt's data member 'QPrinter::PrinterMode
    QPrinterPrivate::printerMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPrinter.PrinterMode):
      raise TypeException('printerMode', value, QPrinter.PrinterMode)
    #  writes the data member QPrinter::PrinterMode
    #      QPrinterPrivate::printerMode
    self.uglySide.call(
        'ritual_set_15QPrinterPrivate11printerMode', value.value,
    )

  @outputFormat.SET
  def _setOutputFormat(self, value: QPrinter.OutputFormat) -> None:
    """
    Writes Qt's data member 'QPrinter::OutputFormat
    QPrinterPrivate::outputFormat'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPrinter.OutputFormat):
      raise TypeException('outputFormat', value, QPrinter.OutputFormat)
    #  writes the data member QPrinter::OutputFormat
    #      QPrinterPrivate::outputFormat
    self.uglySide.call(
        'ritual_set_15QPrinterPrivate12outputFormat', value.value,
    )

  @printEngine.SET
  def _setPrintEngine(self, value: QPrintEngine) -> None:
    """
    Writes Qt's data member 'QPrintEngine * QPrinterPrivate::printEngine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QPrintEngine, NoneType)):
      raise TypeException('printEngine', value, QPrintEngine, NoneType)
    #  writes the data member QPrintEngine * QPrinterPrivate::printEngine
    self.uglySide.call(
        'ritual_set_15QPrinterPrivate11printEngine',
        self._addressOf(value, 'QPrintEngine'),
    )

  @paintEngine.SET
  def _setPaintEngine(self, value: QPaintEngine) -> None:
    """
    Writes Qt's data member 'QPaintEngine * QPrinterPrivate::paintEngine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPaintEngine
    if not isinstance(value, (QPaintEngine, NoneType)):
      raise TypeException('paintEngine', value, QPaintEngine, NoneType)
    #  writes the data member QPaintEngine * QPrinterPrivate::paintEngine
    self.uglySide.call(
        'ritual_set_15QPrinterPrivate11paintEngine', self._addressOf(value),
    )

  @realPrintEngine.SET
  def _setRealPrintEngine(self, value: QPrintEngine) -> None:
    """
    Writes Qt's data member 'QPrintEngine *
    QPrinterPrivate::realPrintEngine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QPrintEngine, NoneType)):
      raise TypeException('realPrintEngine', value, QPrintEngine, NoneType)
    #  writes the data member QPrintEngine * QPrinterPrivate::realPrintEngine
    self.uglySide.call(
        'ritual_set_15QPrinterPrivate15realPrintEngine',
        self._addressOf(value, 'QPrintEngine'),
    )

  @realPaintEngine.SET
  def _setRealPaintEngine(self, value: QPaintEngine) -> None:
    """
    Writes Qt's data member 'QPaintEngine *
    QPrinterPrivate::realPaintEngine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QPaintEngine
    if not isinstance(value, (QPaintEngine, NoneType)):
      raise TypeException('realPaintEngine', value, QPaintEngine, NoneType)
    #  writes the data member QPaintEngine * QPrinterPrivate::realPaintEngine
    self.uglySide.call(
        'ritual_set_15QPrinterPrivate15realPaintEngine',
        self._addressOf(value),
    )

  @previewEngine.SET
  def _setPreviewEngine(self, value: QPreviewPaintEngine) -> None:
    """
    Writes Qt's data member 'QPreviewPaintEngine *
    QPrinterPrivate::previewEngine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPreviewPaintEngine
    if not isinstance(value, (QPreviewPaintEngine, NoneType)):
      raise TypeException(
          'previewEngine', value, QPreviewPaintEngine, NoneType)
    #  writes the data member QPreviewPaintEngine *
    #      QPrinterPrivate::previewEngine
    self.uglySide.call(
        'ritual_set_15QPrinterPrivate13previewEngine',
        self._addressOf(value),
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QPrinter) -> None:
    """
    Writes Qt's data member 'QPrinter * QPrinterPrivate::q_ptr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QPrinter, NoneType)):
      raise TypeException('q_ptr', value, QPrinter, NoneType)
    #  writes the data member QPrinter * QPrinterPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_15QPrinterPrivate5q_ptr', self._addressOf(value),
    )

  @printRange.SET
  def _setPrintRange(self, value: QPrinter.PrintRange) -> None:
    """
    Writes Qt's data member 'QPrinter::PrintRange
    QPrinterPrivate::printRange'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPrinter.PrintRange):
      raise TypeException('printRange', value, QPrinter.PrintRange)
    #  writes the data member QPrinter::PrintRange
    #      QPrinterPrivate::printRange
    self.uglySide.call(
        'ritual_set_15QPrinterPrivate10printRange', value.value,
    )

  @use_default_engine.SET
  def _setUse_default_engine(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPrinterPrivate::use_default_engine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('use_default_engine', value, int)
    #  writes the data member uint QPrinterPrivate::use_default_engine
    self.uglySide.call(
        'ritual_set_15QPrinterPrivate18use_default_engine', value,
    )

  @had_default_engines.SET
  def _setHad_default_engines(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPrinterPrivate::had_default_engines'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('had_default_engines', value, int)
    #  writes the data member uint QPrinterPrivate::had_default_engines
    self.uglySide.call(
        'ritual_set_15QPrinterPrivate19had_default_engines', value,
    )

  @validPrinter.SET
  def _setValidPrinter(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPrinterPrivate::validPrinter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('validPrinter', value, int)
    #  writes the data member uint QPrinterPrivate::validPrinter
    self.uglySide.call('ritual_set_15QPrinterPrivate12validPrinter', value)

  @hasCustomPageMargins.SET
  def _setHasCustomPageMargins(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPrinterPrivate::hasCustomPageMargins'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasCustomPageMargins', value, int)
    #  writes the data member uint QPrinterPrivate::hasCustomPageMargins
    self.uglySide.call(
        'ritual_set_15QPrinterPrivate20hasCustomPageMargins', value,
    )

  @m_properties.SET
  def _setM_properties(
      self,
      value: QSet[QPrintEngine.PrintEnginePropertyKey],
  ) -> None:
    """
    Writes Qt's data member 'QSet<QPrintEngine::PrintEnginePropertyKey>
    QPrinterPrivate::m_properties'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QPrintEngine.PrintEnginePropertyKey](value)
    if not isinstance(value, QSet[QPrintEngine.PrintEnginePropertyKey]):
      raise TypeException(
          'm_properties', value, QSet[QPrintEngine.PrintEnginePropertyKey])
    #  writes the data member QSet<QPrintEngine::PrintEnginePropertyKey>
    #      QPrinterPrivate::m_properties
    self.uglySide.call(
        'ritual_set_15QPrinterPrivate12m_properties', self._valueOf(value),
    )

  @overload(bool)
  def setPreviewMode(self, enable: bool) -> None:
    """
    Calls Qt's 'void QPrinterPrivate::setPreviewMode(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprinterprivate.html#setPreviewMode

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QPrinterPrivate::setPreviewMode(bool a0)
    self.uglySide.call(
        'ritual_ZN15QPrinterPrivate14setPreviewModeEb', enable,
    )

  @overload(QPrintEngine.PrintEnginePropertyKey, QVariant)
  def setProperty(
      self,
      key: QPrintEngine.PrintEnginePropertyKey,
      value: QVariant,
  ) -> None:
    """
    Calls Qt's 'void
    QPrinterPrivate::setProperty(QPrintEngine::PrintEnginePropertyKey key,
    const QVariant &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qprinterprivate.html#setProperty

    Parameters
    ----------

    key : QPrintEngine.PrintEnginePropertyKey
      Passed on as its number.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QPrinterPrivate::setProperty(QPrintEngine::PrintEnginePropertyKey
    #      key, const QVariant &value)
    self.uglySide.call(
        'ritual_ZN15QPrinterPrivate11setPropertyEN12QPrintEngine22PrintEngi'
        'nePropertyKeyERK8QVariant',
        key.value, self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPrinterPrivate:
    """
    Gives a new QPrinterPrivate made by Qt's copy constructor: a C++
    QPrinterPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPrinterPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPrinterPrivate:
    """As '__copy__': C++ copies a QPrinterPrivate whole."""
    return QPrinterPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPrinter)
  @overload(NoneType)
  def __init__(self, printer: Optional[QPrinter]) -> None:
    """
    Notes what was given, for Qt's 'QPrinterPrivate::QPrinterPrivate(QPrinter
    *printer)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qprinterprivate.html#QPrinterPrivate

    Parameters
    ----------

    printer : Optional[QPrinter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPrinterPrivate::QPrinterPrivate(QPrinter *printer)
    self._noteCreation(QPrinterPrivate, lambda: Rituals.callFrom(
        'QtPrintSupport', 'ritual_ZN15QPrinterPrivateC1EP8QPrinter',
        self._addressOf(printer),
    ))

  @overload(THIS)
  def __init__(self, other: QPrinterPrivate) -> None:
    """
    Notes what was given, for Qt's 'QPrinterPrivate::QPrinterPrivate(const
    QPrinterPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qprinterprivate.html#QPrinterPrivate

    Parameters
    ----------

    other : QPrinterPrivate
      Passed on as a value: Qt reads the C++ QPrinterPrivate, which stays
      Python's own.
    """
    #  QPrinterPrivate::QPrinterPrivate(const QPrinterPrivate &other)
    self._noteCreation(QPrinterPrivate, lambda: Rituals.callFrom(
        'QtPrintSupport', 'ritual_ZN15QPrinterPrivateC1ERKS_',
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

  def q_func(self) -> Optional[QPrinter]:
    """
    Calls Qt's 'QPrinter *QPrinterPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qprinterprivate.html#q_func

    Returns
    -------

    Optional[QPrinter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPrinter *QPrinterPrivate::q_func()
    address = self.uglySide.call('ritual_ZN15QPrinterPrivate6q_funcEv')
    return QPrinter._cuteAt(address)

  @overload(QPrinterInfo, QPrinter.PrinterMode)
  def init(self, printer: QPrinterInfo, mode: QPrinter.PrinterMode) -> None:
    """
    Calls Qt's 'void QPrinterPrivate::init(const QPrinterInfo &printer,
    QPrinter::PrinterMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qprinterprivate.html#init

    Parameters
    ----------

    printer : QPrinterInfo
      Passed on as a value: Qt reads the C++ QPrinterInfo, which stays
      Python's own.

    mode : QPrinter.PrinterMode
      Passed on as its number.
    """
    #  void QPrinterPrivate::init(const QPrinterInfo &printer,
    #      QPrinter::PrinterMode mode)
    self.uglySide.call(
        'ritual_ZN15QPrinterPrivate4initERK12QPrinterInfoN8QPrinter11Printe'
        'rModeE',
        self._valueOf(printer), mode.value,
    )

  @overload()
  @overload(QPrinterInfo)
  def findValidPrinter(
      self,
      printer: Optional[QPrinterInfo] = None,
  ) -> QPrinterInfo:
    """
    Calls Qt's 'QPrinterInfo QPrinterPrivate::findValidPrinter(const
    QPrinterInfo &printer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprinterprivate.html#findValidPrinter

    Parameters
    ----------

    printer : Optional[QPrinterInfo]
      Passed on as a value: Qt reads the C++ QPrinterInfo, which stays
      Python's own. May be left out, as in Qt: a new 'QPrinterInfo()' is then
      passed on.

    Returns
    -------

    QPrinterInfo
      A new cute QPrinterInfo around the copy Qt gave back. Python owns it.
    """
    #  QPrinterInfo QPrinterPrivate::findValidPrinter(const QPrinterInfo
    #      &printer)
    if printer is None:
      from . import QPrinterInfo
      printer = QPrinterInfo()
    address = self.uglySide.call(
        'ritual_ZN15QPrinterPrivate16findValidPrinterERK12QPrinterInfo',
        self._valueOf(printer),
    )
    from . import QPrinterInfo
    return QPrinterInfo._cuteOwning(address)

  @overload(QPrinter.OutputFormat, QPrinterInfo)
  def initEngines(
      self,
      format: QPrinter.OutputFormat,
      printer: QPrinterInfo,
  ) -> None:
    """
    Calls Qt's 'void QPrinterPrivate::initEngines(QPrinter::OutputFormat
    format, const QPrinterInfo &printer)'.

    Qt's own words: https://doc.qt.io/qt-6/qprinterprivate.html#initEngines

    Parameters
    ----------

    format : QPrinter.OutputFormat
      Passed on as its number.

    printer : QPrinterInfo
      Passed on as a value: Qt reads the C++ QPrinterInfo, which stays
      Python's own.
    """
    #  void QPrinterPrivate::initEngines(QPrinter::OutputFormat format, const
    #      QPrinterInfo &printer)
    self.uglySide.call(
        'ritual_ZN15QPrinterPrivate11initEnginesEN8QPrinter12OutputFormatER'
        'K12QPrinterInfo',
        format.value, self._valueOf(printer),
    )

  @overload(QPrinter.OutputFormat, QPrinterInfo)
  def changeEngines(
      self,
      format: QPrinter.OutputFormat,
      printer: QPrinterInfo,
  ) -> None:
    """
    Calls Qt's 'void QPrinterPrivate::changeEngines(QPrinter::OutputFormat
    format, const QPrinterInfo &printer)'.

    Qt's own words: https://doc.qt.io/qt-6/qprinterprivate.html#changeEngines

    Parameters
    ----------

    format : QPrinter.OutputFormat
      Passed on as its number.

    printer : QPrinterInfo
      Passed on as a value: Qt reads the C++ QPrinterInfo, which stays
      Python's own.
    """
    #  void QPrinterPrivate::changeEngines(QPrinter::OutputFormat format,
    #      const QPrinterInfo &printer)
    self.uglySide.call(
        'ritual_ZN15QPrinterPrivate13changeEnginesEN8QPrinter12OutputFormat'
        'ERK12QPrinterInfo',
        format.value, self._valueOf(printer),
    )

  @staticmethod
  def previewPages(*__, **_) -> Never:
    """
    Qt's 'QList<const QPicture *> QPrinterPrivate::previewPages() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QPrinterPrivate.previewPages' has no cute function yet. Qt's "
        "'QList<const QPicture *> QPrinterPrivate::previewPages() const': "
        "gives a type Python has no way to take yet.")
