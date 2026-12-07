//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qdesktopservices.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_DESKTOPSERVICES)
#include <QtGui/qdesktopservices.h>
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>

//  bool QDesktopServices::openUrl(const QUrl &url)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QDesktopServices7openUrlERK4QUrl(const QUrl *url) {
  return QDesktopServices::openUrl(*url);
}

//  void QDesktopServices::setUrlHandler(const QString &scheme, QObject
//      *receiver, const char *method)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDesktopServices13setUrlHandlerERK7QStringP7QObjectPKc(
    const QString *scheme,
    QObject *receiver,
    const char *method) {
  QDesktopServices::setUrlHandler(*scheme, receiver, method);
}

//  void QDesktopServices::unsetUrlHandler(const QString &scheme)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDesktopServices15unsetUrlHandlerERK7QString(
    const QString *scheme) {
  QDesktopServices::unsetUrlHandler(*scheme);
}

//  QDesktopServices::~QDesktopServices()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDesktopServicesD1Ev(QDesktopServices *self) {
  delete self;
}

#endif  // !defined(QT_NO_DESKTOPSERVICES)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DESKTOPSERVICES)

//  QDesktopServices::QDesktopServices()
extern "C" Q_DECL_EXPORT
QDesktopServices *ritual_ZN16QDesktopServicesC1Ev() {
  return new QDesktopServices();
}

//  QDesktopServices::QDesktopServices(const QDesktopServices &other)
extern "C" Q_DECL_EXPORT
QDesktopServices *ritual_ZN16QDesktopServicesC1ERKS_(
    const QDesktopServices *other) {
  return new QDesktopServices(*other);
}

#endif  // !defined(QT_NO_DESKTOPSERVICES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DESKTOPSERVICES)

//  the QMetaType of QDesktopServices, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDesktopServices() {
  return new QMetaType(QMetaType::fromType<QDesktopServices>());
}

#endif  // !defined(QT_NO_DESKTOPSERVICES)
