//  Written by dev_tooling.RitualGenerator from the records of
//  QtPrintSupport/6.12.0/QtPrintSupport/private/qprinter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtPrintSupport/qtprintsupportglobal.h>
#include <QtPrintSupport/private/qtprintsupportglobal_p.h>
#if !defined(QT_NO_PRINTER)
#include <QtPrintSupport/private/qtprintsupportglobal_p.h>
#include <QtPrintSupport/qprinter.h>
#include <QtPrintSupport/QtPrintSupport>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPrintSupport/private/qprinter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPrintSupport/qprinterinfo.h>
#include <QtCore/qvariant.h>
#include <QtCore/QList>
#include <QtGui/QPicture>

//  QPrinter *QPrinterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QPrinter *ritual_ZN15QPrinterPrivate6q_funcEv(QPrinterPrivate *self) {
  return self->q_func();
}

//  const QPrinter *QPrinterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QPrinter *ritual_ZNK15QPrinterPrivate6q_funcEv(
    const QPrinterPrivate *self) {
  return self->q_func();
}

//  QPrinterPrivate::QPrinterPrivate(QPrinter *printer)
extern "C" Q_DECL_EXPORT
QPrinterPrivate *ritual_ZN15QPrinterPrivateC1EP8QPrinter(QPrinter *printer) {
  return new QPrinterPrivate(printer);
}

//  QPrinterPrivate::~QPrinterPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPrinterPrivateD1Ev(QPrinterPrivate *self) {
  delete self;
}

//  QPrinterPrivate *QPrinterPrivate::get(QPrinter *printer)
extern "C" Q_DECL_EXPORT
QPrinterPrivate *ritual_ZN15QPrinterPrivate3getEP8QPrinter(
    QPrinter *printer) {
  return QPrinterPrivate::get(printer);
}

//  void QPrinterPrivate::init(const QPrinterInfo &printer,
//      QPrinter::PrinterMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPrinterPrivate4initERK12QPrinterInfoN8QPrinter11PrinterModeE(
    QPrinterPrivate *self,
    const QPrinterInfo *printer,
    QPrinter::PrinterMode mode) {
  self->init(*printer, mode);
}

//  QPrinterInfo QPrinterPrivate::findValidPrinter(const QPrinterInfo
//      &printer)
extern "C" Q_DECL_EXPORT
QPrinterInfo *ritual_ZN15QPrinterPrivate16findValidPrinterERK12QPrinterInfo(
    QPrinterPrivate *self,
    const QPrinterInfo *printer) {
  return new QPrinterInfo(self->findValidPrinter(*printer));
}

//  void QPrinterPrivate::initEngines(QPrinter::OutputFormat format, const
//      QPrinterInfo &printer)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPrinterPrivate11initEnginesEN8QPrinter12OutputFormatERK12QPrinterInfo(
    QPrinterPrivate *self,
    QPrinter::OutputFormat format,
    const QPrinterInfo *printer) {
  self->initEngines(format, *printer);
}

//  void QPrinterPrivate::changeEngines(QPrinter::OutputFormat format, const
//      QPrinterInfo &printer)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPrinterPrivate13changeEnginesEN8QPrinter12OutputFormatERK12QPrinterInfo(
    QPrinterPrivate *self,
    QPrinter::OutputFormat format,
    const QPrinterInfo *printer) {
  self->changeEngines(format, *printer);
}

#if QT_CONFIG(printpreviewwidget)
//  QList<const QPicture *> QPrinterPrivate::previewPages() const
extern "C" Q_DECL_EXPORT
QList<const QPicture *> *ritual_ZNK15QPrinterPrivate12previewPagesEv(
    const QPrinterPrivate *self) {
  return new QList<const QPicture *>(self->previewPages());
}
#endif  // QT_CONFIG(printpreviewwidget)

#if QT_CONFIG(printpreviewwidget)
//  void QPrinterPrivate::setPreviewMode(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPrinterPrivate14setPreviewModeEb(
    QPrinterPrivate *self,
    bool a0) {
  self->setPreviewMode(a0);
}
#endif  // QT_CONFIG(printpreviewwidget)

#if QT_CONFIG(printpreviewwidget)
//  bool QPrinterPrivate::previewMode() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QPrinterPrivate11previewModeEv(
    const QPrinterPrivate *self) {
  return self->previewMode();
}
#endif  // QT_CONFIG(printpreviewwidget)

//  void QPrinterPrivate::setProperty(QPrintEngine::PrintEnginePropertyKey
//      key, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPrinterPrivate11setPropertyEN12QPrintEngine22PrintEnginePropertyKeyERK8QVariant(
    QPrinterPrivate *self,
    QPrintEngine::PrintEnginePropertyKey key,
    const QVariant *value) {
  self->setProperty(key, *value);
}

//  a QList<const QPicture *> a ritual of QPrinterPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPrinterPrivate__QList_const_QPicture(
    QList<const QPicture *> *self) {
  delete self;
}

#endif  // !defined(QT_NO_PRINTER)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_PRINTER)

//  QPrinterPrivate::QPrinterPrivate(const QPrinterPrivate &other)
extern "C" Q_DECL_EXPORT
QPrinterPrivate *ritual_ZN15QPrinterPrivateC1ERKS_(
    const QPrinterPrivate *other) {
  return new QPrinterPrivate(*other);
}

//  reads the data member QPrinter::PrinterMode QPrinterPrivate::printerMode
extern "C" Q_DECL_EXPORT
QPrinter::PrinterMode ritual_get_15QPrinterPrivate11printerMode(
    QPrinterPrivate *self) {
  return self->printerMode;
}

//  writes the data member QPrinter::PrinterMode QPrinterPrivate::printerMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate11printerMode(
    QPrinterPrivate *self,
    QPrinter::PrinterMode value) {
  self->printerMode = value;
}

//  reads the data member QPrinter::OutputFormat
//      QPrinterPrivate::outputFormat
extern "C" Q_DECL_EXPORT
QPrinter::OutputFormat ritual_get_15QPrinterPrivate12outputFormat(
    QPrinterPrivate *self) {
  return self->outputFormat;
}

//  writes the data member QPrinter::OutputFormat
//      QPrinterPrivate::outputFormat
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate12outputFormat(
    QPrinterPrivate *self,
    QPrinter::OutputFormat value) {
  self->outputFormat = value;
}

//  reads the data member QPrintEngine * QPrinterPrivate::printEngine
extern "C" Q_DECL_EXPORT
QPrintEngine *ritual_get_15QPrinterPrivate11printEngine(
    QPrinterPrivate *self) {
  return self->printEngine;
}

//  writes the data member QPrintEngine * QPrinterPrivate::printEngine
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate11printEngine(
    QPrinterPrivate *self,
    QPrintEngine *value) {
  self->printEngine = value;
}

//  reads the data member QPaintEngine * QPrinterPrivate::paintEngine
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_get_15QPrinterPrivate11paintEngine(
    QPrinterPrivate *self) {
  return self->paintEngine;
}

//  writes the data member QPaintEngine * QPrinterPrivate::paintEngine
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate11paintEngine(
    QPrinterPrivate *self,
    QPaintEngine *value) {
  self->paintEngine = value;
}

//  reads the data member QPrintEngine * QPrinterPrivate::realPrintEngine
extern "C" Q_DECL_EXPORT
QPrintEngine *ritual_get_15QPrinterPrivate15realPrintEngine(
    QPrinterPrivate *self) {
  return self->realPrintEngine;
}

//  writes the data member QPrintEngine * QPrinterPrivate::realPrintEngine
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate15realPrintEngine(
    QPrinterPrivate *self,
    QPrintEngine *value) {
  self->realPrintEngine = value;
}

//  reads the data member QPaintEngine * QPrinterPrivate::realPaintEngine
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_get_15QPrinterPrivate15realPaintEngine(
    QPrinterPrivate *self) {
  return self->realPaintEngine;
}

//  writes the data member QPaintEngine * QPrinterPrivate::realPaintEngine
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate15realPaintEngine(
    QPrinterPrivate *self,
    QPaintEngine *value) {
  self->realPaintEngine = value;
}

#if QT_CONFIG(printpreviewwidget)
//  reads the data member QPreviewPaintEngine *
//      QPrinterPrivate::previewEngine
extern "C" Q_DECL_EXPORT
QPreviewPaintEngine *ritual_get_15QPrinterPrivate13previewEngine(
    QPrinterPrivate *self) {
  return self->previewEngine;
}
#endif  // QT_CONFIG(printpreviewwidget)

#if QT_CONFIG(printpreviewwidget)
//  writes the data member QPreviewPaintEngine *
//      QPrinterPrivate::previewEngine
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate13previewEngine(
    QPrinterPrivate *self,
    QPreviewPaintEngine *value) {
  self->previewEngine = value;
}
#endif  // QT_CONFIG(printpreviewwidget)

//  reads the data member QPrinter * QPrinterPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QPrinter *ritual_get_15QPrinterPrivate5q_ptr(QPrinterPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QPrinter * QPrinterPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate5q_ptr(
    QPrinterPrivate *self,
    QPrinter *value) {
  self->q_ptr = value;
}

//  reads the data member QPrinter::PrintRange QPrinterPrivate::printRange
extern "C" Q_DECL_EXPORT
QPrinter::PrintRange ritual_get_15QPrinterPrivate10printRange(
    QPrinterPrivate *self) {
  return self->printRange;
}

//  writes the data member QPrinter::PrintRange QPrinterPrivate::printRange
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate10printRange(
    QPrinterPrivate *self,
    QPrinter::PrintRange value) {
  self->printRange = value;
}

//  reads the data member uint QPrinterPrivate::use_default_engine
extern "C" Q_DECL_EXPORT
uint ritual_get_15QPrinterPrivate18use_default_engine(
    QPrinterPrivate *self) {
  return self->use_default_engine;
}

//  writes the data member uint QPrinterPrivate::use_default_engine
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate18use_default_engine(
    QPrinterPrivate *self,
    uint value) {
  self->use_default_engine = value;
}

//  reads the data member uint QPrinterPrivate::had_default_engines
extern "C" Q_DECL_EXPORT
uint ritual_get_15QPrinterPrivate19had_default_engines(
    QPrinterPrivate *self) {
  return self->had_default_engines;
}

//  writes the data member uint QPrinterPrivate::had_default_engines
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate19had_default_engines(
    QPrinterPrivate *self,
    uint value) {
  self->had_default_engines = value;
}

//  reads the data member uint QPrinterPrivate::validPrinter
extern "C" Q_DECL_EXPORT
uint ritual_get_15QPrinterPrivate12validPrinter(QPrinterPrivate *self) {
  return self->validPrinter;
}

//  writes the data member uint QPrinterPrivate::validPrinter
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate12validPrinter(
    QPrinterPrivate *self,
    uint value) {
  self->validPrinter = value;
}

//  reads the data member uint QPrinterPrivate::hasCustomPageMargins
extern "C" Q_DECL_EXPORT
uint ritual_get_15QPrinterPrivate20hasCustomPageMargins(
    QPrinterPrivate *self) {
  return self->hasCustomPageMargins;
}

//  writes the data member uint QPrinterPrivate::hasCustomPageMargins
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate20hasCustomPageMargins(
    QPrinterPrivate *self,
    uint value) {
  self->hasCustomPageMargins = value;
}

#endif  // !defined(QT_NO_PRINTER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

#if !defined(QT_NO_PRINTER)

//  reads the data member QPrinter::PdfVersion QPrinterPrivate::pdfVersion
extern "C" Q_DECL_EXPORT
QPrinter::PdfVersion ritual_get_15QPrinterPrivate10pdfVersion(
    QPrinterPrivate *self) {
  return self->pdfVersion;
}

//  writes the data member QPrinter::PdfVersion QPrinterPrivate::pdfVersion
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate10pdfVersion(
    QPrinterPrivate *self,
    QPrinter::PdfVersion value) {
  self->pdfVersion = value;
}

//  reads the data member QSet<QPrintEngine::PrintEnginePropertyKey>
//      QPrinterPrivate::m_properties
extern "C" Q_DECL_EXPORT
QSet<QPrintEngine::PrintEnginePropertyKey> *ritual_get_15QPrinterPrivate12m_properties(
    QPrinterPrivate *self) {
  return &self->m_properties;
}

//  writes the data member QSet<QPrintEngine::PrintEnginePropertyKey>
//      QPrinterPrivate::m_properties
extern "C" Q_DECL_EXPORT
void ritual_set_15QPrinterPrivate12m_properties(
    QPrinterPrivate *self,
    const QSet<QPrintEngine::PrintEnginePropertyKey> *value) {
  self->m_properties = *value;
}

#endif  // !defined(QT_NO_PRINTER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_PRINTER)

//  the QMetaType of QPrinterPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPrinterPrivate() {
  return new QMetaType(QMetaType::fromType<QPrinterPrivate>());
}

#endif  // !defined(QT_NO_PRINTER)
