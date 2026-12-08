//  Written by dev_tooling.RitualGenerator from the records of
//  QtPrintSupport/6.12.0/QtPrintSupport/private/qwindowsprintersupport_p.h,
//  Qt 6.12.0.
//  Edited by hand on 2026-11-26: Qt's 'qprintdevice_p.h' is pulled in, which
//  defines the QPrintDevice that 'createPrintDevice' gives. Kept as it is
//  when the generator runs again.
#include <QtPrintSupport/qtprintsupportglobal.h>
#include <QtPrintSupport/private/qtprintsupportglobal_p.h>
#if defined(Q_OS_WIN)
#if !defined(QT_NO_PRINTER)
#include <QtPrintSupport/private/qtprintsupportglobal_p.h>
#include <QtPrintSupport/QtPrintSupport>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPrintSupport/private/qwindowsprintersupport_p.h>
#include <QtPrintSupport/private/qprintdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QString>

//  A QWindowsPrinterSupport that Python can take functions over in. Every QWindowsPrinterSupport
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_PRINTER)
typedef void * (*CuteQWindowsPrinterSupportCall0)(const void *, int, const QString *, int *);
#endif  // !defined(QT_NO_PRINTER)
#if !defined(QT_NO_PRINTER)
typedef void * (*CuteQWindowsPrinterSupportCall1)(const void *, QPrintEngine *, int, int *);
#endif  // !defined(QT_NO_PRINTER)
#if !defined(QT_NO_PRINTER)
typedef const QList<QString> * (*CuteQWindowsPrinterSupportCall2)(const void *, int *);
#endif  // !defined(QT_NO_PRINTER)
#if !defined(QT_NO_PRINTER)
typedef QString * (*CuteQWindowsPrinterSupportCall3)(const void *, int *);
#endif  // !defined(QT_NO_PRINTER)
class CuteQWindowsPrinterSupport : public QWindowsPrinterSupport {
public:
  using QWindowsPrinterSupport::QWindowsPrinterSupport;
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
  //  QPrintEngine *QWindowsPrinterSupport::createNativePrintEngine(QPrinte
  //      r::PrinterMode printerMode, const QString &deviceId)
  QPrintEngine *createNativePrintEngine(
      QPrinter::PrinterMode printerMode,
      const QString &deviceId) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWindowsPrinterSupportCall0 cuteCall = reinterpret_cast<CuteQWindowsPrinterSupportCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, static_cast<int>(printerMode), &deviceId, &cuteHandled);
      if (cuteHandled) return static_cast<QPrintEngine *>(cuteGiven);
    }
    return QWindowsPrinterSupport::createNativePrintEngine(printerMode, deviceId);
  }
#endif  // !defined(QT_NO_PRINTER)

#if !defined(QT_NO_PRINTER)
  //  QPaintEngine *QWindowsPrinterSupport::createPaintEngine(QPrintEngine
  //      *printEngine, QPrinter::PrinterMode a1)
  QPaintEngine *createPaintEngine(
      QPrintEngine *printEngine,
      QPrinter::PrinterMode a1) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWindowsPrinterSupportCall1 cuteCall = reinterpret_cast<CuteQWindowsPrinterSupportCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, printEngine, static_cast<int>(a1), &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWindowsPrinterSupport::createPaintEngine(printEngine, a1);
  }
#endif  // !defined(QT_NO_PRINTER)

#if !defined(QT_NO_PRINTER)
  //  QStringList QWindowsPrinterSupport::availablePrintDeviceIds() const
  QStringList availablePrintDeviceIds() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWindowsPrinterSupportCall2 cuteCall = reinterpret_cast<CuteQWindowsPrinterSupportCall2>(taken[2]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindowsPrinterSupport::availablePrintDeviceIds();
  }
#endif  // !defined(QT_NO_PRINTER)

#if !defined(QT_NO_PRINTER)
  //  QString QWindowsPrinterSupport::defaultPrintDeviceId() const
  QString defaultPrintDeviceId() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWindowsPrinterSupportCall3 cuteCall = reinterpret_cast<CuteQWindowsPrinterSupportCall3>(taken[3]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QWindowsPrinterSupport::defaultPrintDeviceId();
  }
#endif  // !defined(QT_NO_PRINTER)
};

//  QWindowsPrinterSupport::QWindowsPrinterSupport()
extern "C" Q_DECL_EXPORT
QWindowsPrinterSupport *ritual_ZN22QWindowsPrinterSupportC1Ev() {
  return new CuteQWindowsPrinterSupport();
}

//  QWindowsPrinterSupport::~QWindowsPrinterSupport()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWindowsPrinterSupportD1Ev(QWindowsPrinterSupport *self) {
  delete self;
}

//  QPrintEngine
//      *QWindowsPrinterSupport::createNativePrintEngine(QPrinter::PrinterMod
//      e printerMode, const QString &deviceId)
extern "C" Q_DECL_EXPORT
QPrintEngine *ritual_ZN22QWindowsPrinterSupport23createNativePrintEngineEN8QPrinter11PrinterModeERK7QString(
    QWindowsPrinterSupport *self,
    QPrinter::PrinterMode printerMode,
    const QString *deviceId) {
  return self->createNativePrintEngine(printerMode, *deviceId);
}

//  QPaintEngine *QWindowsPrinterSupport::createPaintEngine(QPrintEngine
//      *printEngine, QPrinter::PrinterMode a1)
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_ZN22QWindowsPrinterSupport17createPaintEngineEP12QPrintEngineN8QPrinter11PrinterModeE(
    QWindowsPrinterSupport *self,
    QPrintEngine *printEngine,
    QPrinter::PrinterMode a1) {
  return self->createPaintEngine(printEngine, a1);
}

//  QPrintDevice QWindowsPrinterSupport::createPrintDevice(const QString &id)
extern "C" Q_DECL_EXPORT
QPrintDevice *ritual_ZN22QWindowsPrinterSupport17createPrintDeviceERK7QString(
    QWindowsPrinterSupport *self,
    const QString *id) {
  return new QPrintDevice(self->createPrintDevice(*id));
}

//  QStringList QWindowsPrinterSupport::availablePrintDeviceIds() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK22QWindowsPrinterSupport23availablePrintDeviceIdsEv(
    const QWindowsPrinterSupport *self) {
  return new QList<QString>(self->availablePrintDeviceIds());
}

//  QString QWindowsPrinterSupport::defaultPrintDeviceId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QWindowsPrinterSupport20defaultPrintDeviceIdEv(
    const QWindowsPrinterSupport *self) {
  return new QString(self->defaultPrintDeviceId());
}

//  a Python function taken by a CuteQWindowsPrinterSupport, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWindowsPrinterSupport(
    QWindowsPrinterSupport *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWindowsPrinterSupport *>(self)->take(key, call);
}

//  QPrintEngine
//      *QWindowsPrinterSupport::createNativePrintEngine(QPrinter::PrinterMod
//      e printerMode, const QString &deviceId)
extern "C" Q_DECL_EXPORT
QPrintEngine *ritual_own_ZN22QWindowsPrinterSupport23createNativePrintEngineEN8QPrinter11PrinterModeERK7QString(
    QWindowsPrinterSupport *self,
    QPrinter::PrinterMode printerMode,
    const QString *deviceId) {
  return self->QWindowsPrinterSupport::createNativePrintEngine(
      printerMode,
      *deviceId);
}

//  QPaintEngine *QWindowsPrinterSupport::createPaintEngine(QPrintEngine
//      *printEngine, QPrinter::PrinterMode a1)
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_own_ZN22QWindowsPrinterSupport17createPaintEngineEP12QPrintEngineN8QPrinter11PrinterModeE(
    QWindowsPrinterSupport *self,
    QPrintEngine *printEngine,
    QPrinter::PrinterMode a1) {
  return self->QWindowsPrinterSupport::createPaintEngine(printEngine, a1);
}

//  QString QWindowsPrinterSupport::defaultPrintDeviceId() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK22QWindowsPrinterSupport20defaultPrintDeviceIdEv(
    const QWindowsPrinterSupport *self) {
  return new QString(self->QWindowsPrinterSupport::defaultPrintDeviceId());
}

//  a QPrintDevice a ritual of QWindowsPrinterSupport gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWindowsPrinterSupport__QPrintDevice(QPrintDevice *self) {
  delete self;
}

#endif  // !defined(QT_NO_PRINTER)
#endif  // defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(Q_OS_WIN)
#if !defined(QT_NO_PRINTER)

//  QStringList QWindowsPrinterSupport::availablePrintDeviceIds() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK22QWindowsPrinterSupport23availablePrintDeviceIdsEv(
    const QWindowsPrinterSupport *self) {
  return new QList<QString>(
      self->QWindowsPrinterSupport::availablePrintDeviceIds());
}

#endif  // !defined(QT_NO_PRINTER)
#endif  // defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(Q_OS_WIN)
#if !defined(QT_NO_PRINTER)

//  the QMetaType of QWindowsPrinterSupport, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowsPrinterSupport() {
  return new QMetaType(QMetaType::fromType<QWindowsPrinterSupport>());
}

#endif  // !defined(QT_NO_PRINTER)
#endif  // defined(Q_OS_WIN)
