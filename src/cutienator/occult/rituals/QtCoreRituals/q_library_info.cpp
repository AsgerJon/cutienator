//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qlibraryinfo.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qlibraryinfo.h>
#include <QtCore/qversionnumber.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  const char *QLibraryInfo::build()
extern "C" Q_DECL_EXPORT
const char *ritual_ZN12QLibraryInfo5buildEv() {
  return QLibraryInfo::build();
}

//  bool QLibraryInfo::isDebugBuild()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLibraryInfo12isDebugBuildEv() {
  return QLibraryInfo::isDebugBuild();
}

//  bool QLibraryInfo::isSharedBuild()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLibraryInfo13isSharedBuildEv() {
  return QLibraryInfo::isSharedBuild();
}

#if !defined(QT_BOOTSTRAPPED)
//  QVersionNumber QLibraryInfo::version()
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_ZN12QLibraryInfo7versionEv() {
  return new QVersionNumber(QLibraryInfo::version());
}
#endif  // !defined(QT_BOOTSTRAPPED)

//  QString QLibraryInfo::path(LibraryPath p)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QLibraryInfo4pathENS_11LibraryPathE(
    QLibraryInfo::LibraryPath p) {
  return new QString(QLibraryInfo::path(p));
}

//  QStringList QLibraryInfo::paths(LibraryPath p)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN12QLibraryInfo5pathsENS_11LibraryPathE(
    QLibraryInfo::LibraryPath p) {
  return new QList<QString>(QLibraryInfo::paths(p));
}

#if QT_DEPRECATED_SINCE(6, 0)
//  QString QLibraryInfo::location(LibraryLocation location)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QLibraryInfo8locationENS_11LibraryPathE(
    QLibraryInfo::LibraryLocation location) {
  return new QString(QLibraryInfo::location(location));
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

//  QStringList QLibraryInfo::platformPluginArguments(const QString
//      &platformName)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN12QLibraryInfo23platformPluginArgumentsERK7QString(
    const QString *platformName) {
  return new QList<QString>(
      QLibraryInfo::platformPluginArguments(
          *platformName));
}

//  QLibraryInfo::QLibraryInfo()
extern "C" Q_DECL_EXPORT
QLibraryInfo *ritual_ZN12QLibraryInfoC1Ev() {
  return new QLibraryInfo();
}

//  QLibraryInfo::~QLibraryInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLibraryInfoD1Ev(QLibraryInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLibraryInfo::QLibraryInfo(const QLibraryInfo &other)
extern "C" Q_DECL_EXPORT
QLibraryInfo *ritual_ZN12QLibraryInfoC1ERKS_(const QLibraryInfo *other) {
  return new QLibraryInfo(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLibraryInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLibraryInfo() {
  return new QMetaType(QMetaType::fromType<QLibraryInfo>());
}

//  the meta-object moc wrote for QLibraryInfo, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLibraryInfo() {
  return &QLibraryInfo::staticMetaObject;
}
