//  Written by dev_tooling.RitualGenerator from the records of
//  QtPrintSupport/6.12.0/QtPrintSupport/private/qcocoaprintersupport_p.h, Qt
//  6.12.0.
//  Edited by hand on 2026-11-26: Qt's 'qprintdevice_p.h' is pulled in, which
//  defines the QPrintDevice that 'createPrintDevice' gives; it, the ritual
//  of 'createPrintDevice' and the ritual dropping a QPrintDevice stand under
//  '__has_include(<cups/ppd.h>)', since on macOS Qt's 'qprint_p.h', which it
//  includes, includes that header of CUPS, as in q_print_device.cpp. Kept as
//  it is when the generator runs again.
#include <QtPrintSupport/qtprintsupportglobal.h>
#include <QtPrintSupport/private/qtprintsupportglobal_p.h>
#if defined(Q_OS_MACOS)
#if !defined(QT_NO_PRINTER)
#include <QtPrintSupport/private/qtprintsupportglobal_p.h>
#include <QtPrintSupport/QtPrintSupport>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPrintSupport/private/qcocoaprintersupport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#if __has_include(<cups/ppd.h>)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPrintSupport/private/qprintdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif  // __has_include(<cups/ppd.h>)
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QString>

//  A QCocoaPrinterSupport that Python can take functions over in. Every QCocoaPrinterSupport
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_PRINTER)
typedef void * (*CuteQCocoaPrinterSupportCall0)(const void *, int, const QString *, int *);
#endif  // !defined(QT_NO_PRINTER)
#if !defined(QT_NO_PRINTER)
typedef void * (*CuteQCocoaPrinterSupportCall1)(const void *, QPrintEngine *, int, int *);
#endif  // !defined(QT_NO_PRINTER)
#if !defined(QT_NO_PRINTER)
typedef const QList<QString> * (*CuteQCocoaPrinterSupportCall2)(const void *, int *);
#endif  // !defined(QT_NO_PRINTER)
#if !defined(QT_NO_PRINTER)
typedef QString * (*CuteQCocoaPrinterSupportCall3)(const void *, int *);
#endif  // !defined(QT_NO_PRINTER)
class CuteQCocoaPrinterSupport : public QCocoaPrinterSupport {
public:
  using QCocoaPrinterSupport::QCocoaPrinterSupport;
  CuteQCocoaPrinterSupport(const QCocoaPrinterSupport & other) : QCocoaPrinterSupport(other) {}
  void *taken[4] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_PRINTER)
    if (!std::strcmp(key, "_ZN23QPlatformPrinterSupport23createNativePrintEngineEN8QPrinter11PrinterModeERK7QString")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_PRINTER)
#if !defined(QT_NO_PRINTER)
    if (!std::strcmp(key, "_ZN23QPlatformPrinterSupport17createPaintEngineEP12QPrintEngineN8QPrinter11PrinterModeE")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_PRINTER)
#if !defined(QT_NO_PRINTER)
    if (!std::strcmp(key, "_ZNK23QPlatformPrinterSupport23availablePrintDeviceIdsEv")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_PRINTER)
#if !defined(QT_NO_PRINTER)
    if (!std::strcmp(key, "_ZNK23QPlatformPrinterSupport20defaultPrintDeviceIdEv")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_PRINTER)
    return false;
  }

#if !defined(QT_NO_PRINTER)
  //  QPrintEngine
  //      *QCocoaPrinterSupport::createNativePrintEngine(QPrinter::PrinterM
  //      ode printerMode, const QString &deviceId)
  QPrintEngine *createNativePrintEngine(
      QPrinter::PrinterMode printerMode,
      const QString &deviceId) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQCocoaPrinterSupportCall0 cuteCall = reinterpret_cast<CuteQCocoaPrinterSupportCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, static_cast<int>(printerMode), &deviceId, &cuteHandled);
      if (cuteHandled) return static_cast<QPrintEngine *>(cuteGiven);
    }
    return QCocoaPrinterSupport::createNativePrintEngine(printerMode, deviceId);
  }
#endif  // !defined(QT_NO_PRINTER)

#if !defined(QT_NO_PRINTER)
  //  QPaintEngine *QCocoaPrinterSupport::createPaintEngine(QPrintEngine
  //      *a0, QPrinter::PrinterMode printerMode)
  QPaintEngine *createPaintEngine(
      QPrintEngine *a0,
      QPrinter::PrinterMode printerMode) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQCocoaPrinterSupportCall1 cuteCall = reinterpret_cast<CuteQCocoaPrinterSupportCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, a0, static_cast<int>(printerMode), &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QCocoaPrinterSupport::createPaintEngine(a0, printerMode);
  }
#endif  // !defined(QT_NO_PRINTER)

#if !defined(QT_NO_PRINTER)
  //  QStringList QCocoaPrinterSupport::availablePrintDeviceIds() const
  QStringList availablePrintDeviceIds() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQCocoaPrinterSupportCall2 cuteCall = reinterpret_cast<CuteQCocoaPrinterSupportCall2>(taken[2]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QCocoaPrinterSupport::availablePrintDeviceIds();
  }
#endif  // !defined(QT_NO_PRINTER)

#if !defined(QT_NO_PRINTER)
  //  QString QCocoaPrinterSupport::defaultPrintDeviceId() const
  QString defaultPrintDeviceId() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQCocoaPrinterSupportCall3 cuteCall = reinterpret_cast<CuteQCocoaPrinterSupportCall3>(taken[3]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QCocoaPrinterSupport::defaultPrintDeviceId();
  }
#endif  // !defined(QT_NO_PRINTER)
};

//  QCocoaPrinterSupport::QCocoaPrinterSupport()
extern "C" Q_DECL_EXPORT
QCocoaPrinterSupport *ritual_ZN20QCocoaPrinterSupportC1Ev() {
  return new CuteQCocoaPrinterSupport();
}

//  QCocoaPrinterSupport::~QCocoaPrinterSupport()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCocoaPrinterSupportD1Ev(QCocoaPrinterSupport *self) {
  delete self;
}

//  QPrintEngine
//      *QCocoaPrinterSupport::createNativePrintEngine(QPrinter::PrinterMode
//      printerMode, const QString &deviceId)
extern "C" Q_DECL_EXPORT
QPrintEngine *ritual_ZN20QCocoaPrinterSupport23createNativePrintEngineEN8QPrinter11PrinterModeERK7QString(
    QCocoaPrinterSupport *self,
    QPrinter::PrinterMode printerMode,
    const QString *deviceId) {
  return self->createNativePrintEngine(printerMode, *deviceId);
}

//  QPaintEngine *QCocoaPrinterSupport::createPaintEngine(QPrintEngine *a0,
//      QPrinter::PrinterMode printerMode)
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_ZN20QCocoaPrinterSupport17createPaintEngineEP12QPrintEngineN8QPrinter11PrinterModeE(
    QCocoaPrinterSupport *self,
    QPrintEngine *a0,
    QPrinter::PrinterMode printerMode) {
  return self->createPaintEngine(a0, printerMode);
}

#if __has_include(<cups/ppd.h>)
//  QPrintDevice QCocoaPrinterSupport::createPrintDevice(const QString &id)
extern "C" Q_DECL_EXPORT
QPrintDevice *ritual_ZN20QCocoaPrinterSupport17createPrintDeviceERK7QString(
    QCocoaPrinterSupport *self,
    const QString *id) {
  return new QPrintDevice(self->createPrintDevice(*id));
}
#endif  // __has_include(<cups/ppd.h>)

//  QStringList QCocoaPrinterSupport::availablePrintDeviceIds() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK20QCocoaPrinterSupport23availablePrintDeviceIdsEv(
    const QCocoaPrinterSupport *self) {
  return new QList<QString>(self->availablePrintDeviceIds());
}

//  QString QCocoaPrinterSupport::defaultPrintDeviceId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QCocoaPrinterSupport20defaultPrintDeviceIdEv(
    const QCocoaPrinterSupport *self) {
  return new QString(self->defaultPrintDeviceId());
}

//  a Python function taken by a CuteQCocoaPrinterSupport, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCocoaPrinterSupport(
    QCocoaPrinterSupport *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCocoaPrinterSupport *>(self)->take(key, call);
}

//  QPrintEngine
//      *QCocoaPrinterSupport::createNativePrintEngine(QPrinter::PrinterMode
//      printerMode, const QString &deviceId)
extern "C" Q_DECL_EXPORT
QPrintEngine *ritual_own_ZN20QCocoaPrinterSupport23createNativePrintEngineEN8QPrinter11PrinterModeERK7QString(
    QCocoaPrinterSupport *self,
    QPrinter::PrinterMode printerMode,
    const QString *deviceId) {
  return self->QCocoaPrinterSupport::createNativePrintEngine(
      printerMode,
      *deviceId);
}

//  QPaintEngine *QCocoaPrinterSupport::createPaintEngine(QPrintEngine *a0,
//      QPrinter::PrinterMode printerMode)
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_own_ZN20QCocoaPrinterSupport17createPaintEngineEP12QPrintEngineN8QPrinter11PrinterModeE(
    QCocoaPrinterSupport *self,
    QPrintEngine *a0,
    QPrinter::PrinterMode printerMode) {
  return self->QCocoaPrinterSupport::createPaintEngine(a0, printerMode);
}

//  QString QCocoaPrinterSupport::defaultPrintDeviceId() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK20QCocoaPrinterSupport20defaultPrintDeviceIdEv(
    const QCocoaPrinterSupport *self) {
  return new QString(self->QCocoaPrinterSupport::defaultPrintDeviceId());
}

#if __has_include(<cups/ppd.h>)
//  a QPrintDevice a ritual of QCocoaPrinterSupport gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QCocoaPrinterSupport__QPrintDevice(QPrintDevice *self) {
  delete self;
}
#endif  // __has_include(<cups/ppd.h>)

#endif  // !defined(QT_NO_PRINTER)
#endif  // defined(Q_OS_MACOS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_MACOS)
#if !defined(QT_NO_PRINTER)

//  QCocoaPrinterSupport::QCocoaPrinterSupport(const QCocoaPrinterSupport
//      &other)
extern "C" Q_DECL_EXPORT
QCocoaPrinterSupport *ritual_ZN20QCocoaPrinterSupportC1ERKS_(
    const QCocoaPrinterSupport *other) {
  return new CuteQCocoaPrinterSupport(*other);
}

#endif  // !defined(QT_NO_PRINTER)
#endif  // defined(Q_OS_MACOS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(Q_OS_MACOS)
#if !defined(QT_NO_PRINTER)

//  QStringList QCocoaPrinterSupport::availablePrintDeviceIds() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK20QCocoaPrinterSupport23availablePrintDeviceIdsEv(
    const QCocoaPrinterSupport *self) {
  return new QList<QString>(
      self->QCocoaPrinterSupport::availablePrintDeviceIds());
}

#endif  // !defined(QT_NO_PRINTER)
#endif  // defined(Q_OS_MACOS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(Q_OS_MACOS)
#if !defined(QT_NO_PRINTER)

//  the QMetaType of QCocoaPrinterSupport, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCocoaPrinterSupport() {
  return new QMetaType(QMetaType::fromType<QCocoaPrinterSupport>());
}

#endif  // !defined(QT_NO_PRINTER)
#endif  // defined(Q_OS_MACOS)
