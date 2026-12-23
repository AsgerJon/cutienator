//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt's functions that belong to no class, of
//  QtQml: one ritual for each form. 'qmlRegisterUncreatableMetaObject' by
//  hand on 2026-12-22 (the ledger's P210).
#include <QtQml/qqml.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qurl.h>
#include <QtQml/qqmlengine.h>
#include <QtQml/qqmlcontext.h>
#include <QtQml/qjsengine.h>

//  QQmlEngine *qmlEngine(const QObject *object)
extern "C" Q_DECL_EXPORT
QQmlEngine *ritual_cute_qml_engine(QObject *object) {
  return qmlEngine(object);
}

//  QQmlContext *qmlContext(const QObject *object)
extern "C" Q_DECL_EXPORT
QQmlContext *ritual_cute_qml_context(QObject *object) {
  return qmlContext(object);
}

//  QJSEngine *qjsEngine(const QObject *object)
extern "C" Q_DECL_EXPORT
QJSEngine *ritual_cute_qjs_engine(QObject *object) {
  return qjsEngine(object);
}

//  int qmlRegisterType(const QUrl &url, const char *uri, int versionMajor,
//      int versionMinor, const char *qmlName)
extern "C" Q_DECL_EXPORT
int ritual_cute_qml_register_type(
    const QUrl *url,
    const char *uri,
    int versionMajor,
    int versionMinor,
    const char *qmlName) {
  return qmlRegisterType(*url, uri, versionMajor, versionMinor, qmlName);
}

//  int qmlRegisterSingletonType(const QUrl &url, const char *uri, int
//      versionMajor, int versionMinor, const char *qmlName)
extern "C" Q_DECL_EXPORT
int ritual_cute_qml_register_singleton_type(
    const QUrl *url,
    const char *uri,
    int versionMajor,
    int versionMinor,
    const char *qmlName) {
  return qmlRegisterSingletonType(*url, uri, versionMajor, versionMinor,
      qmlName);
}

//  int qmlRegisterTypeNotAvailable(const char *uri, int versionMajor, int
//      versionMinor, const char *qmlName, const QString &message)
extern "C" Q_DECL_EXPORT
int ritual_cute_qml_register_type_not_available(
    const char *uri,
    int versionMajor,
    int versionMinor,
    const char *qmlName,
    const QString *message) {
  return qmlRegisterTypeNotAvailable(uri, versionMajor, versionMinor,
      qmlName, *message);
}

//  int qmlRegisterUncreatableMetaObject(const QMetaObject
//      &staticMetaObject, const char *uri, int versionMajor, int
//      versionMinor, const char *qmlName, const QString &reason)
extern "C" Q_DECL_EXPORT
int ritual_cute_qml_register_uncreatable_meta_object(
    const QMetaObject *staticMetaObject,
    const char *uri,
    int versionMajor,
    int versionMinor,
    const char *qmlName,
    const QString *reason) {
  return qmlRegisterUncreatableMetaObject(*staticMetaObject, uri,
      versionMajor, versionMinor, qmlName, *reason);
}

//  int qmlTypeId(const char *uri, int versionMajor, int versionMinor, const
//      char *qmlName)
extern "C" Q_DECL_EXPORT
int ritual_cute_qml_type_id(
    const char *uri,
    int versionMajor,
    int versionMinor,
    const char *qmlName) {
  return qmlTypeId(uri, versionMajor, versionMinor, qmlName);
}

//  bool qmlProtectModule(const char *uri, int majVersion)
extern "C" Q_DECL_EXPORT
bool ritual_cute_qml_protect_module(const char *uri, int majVersion) {
  return qmlProtectModule(uri, majVersion);
}

//  void qmlRegisterModule(const char *uri, int versionMajor, int
//      versionMinor)
extern "C" Q_DECL_EXPORT
void ritual_cute_qml_register_module(
    const char *uri,
    int versionMajor,
    int versionMinor) {
  qmlRegisterModule(uri, versionMajor, versionMinor);
}

//  void qmlRegisterModuleImport(const char *uri, int moduleMajor, const char
//      *import, int importMajor, int importMinor)
extern "C" Q_DECL_EXPORT
void ritual_cute_qml_register_module_import(
    const char *uri,
    int moduleMajor,
    const char *import_,
    int importMajor,
    int importMinor) {
  qmlRegisterModuleImport(uri, moduleMajor, import_, importMajor,
      importMinor);
}

//  void qmlUnregisterModuleImport(const char *uri, int moduleMajor, const
//      char *import, int importMajor, int importMinor)
extern "C" Q_DECL_EXPORT
void ritual_cute_qml_unregister_module_import(
    const char *uri,
    int moduleMajor,
    const char *import_,
    int importMajor,
    int importMinor) {
  qmlUnregisterModuleImport(uri, moduleMajor, import_, importMajor,
      importMinor);
}

//  void qmlClearTypeRegistrations()
extern "C" Q_DECL_EXPORT
void ritual_cute_qml_clear_type_registrations() {
  qmlClearTypeRegistrations();
}

#include <QtQml/qqmlinfo.h>

//  QQmlInfo qmlInfo(const QObject *me)
extern "C" Q_DECL_EXPORT
QQmlInfo *ritual_cute_qml_info_1(
    const QObject *me) {
  return new QQmlInfo(qmlInfo(me));
}

//  QQmlInfo qmlInfo(const QObject *me, const QQmlError &error)
extern "C" Q_DECL_EXPORT
QQmlInfo *ritual_cute_qml_info_2(
    const QObject *me,
    const QQmlError *error) {
  return new QQmlInfo(qmlInfo(me, *error));
}

//  QQmlInfo qmlInfo(const QObject *me, const QList<QQmlError>
//      &errors)
extern "C" Q_DECL_EXPORT
QQmlInfo *ritual_cute_qml_info_3(
    const QObject *me,
    const QList<QQmlError> *errors) {
  return new QQmlInfo(qmlInfo(me, *errors));
}

//  QQmlInfo qmlWarning(const QObject *me)
extern "C" Q_DECL_EXPORT
QQmlInfo *ritual_cute_qml_warning_1(
    const QObject *me) {
  return new QQmlInfo(qmlWarning(me));
}

//  QQmlInfo qmlWarning(const QObject *me, const QQmlError &error)
extern "C" Q_DECL_EXPORT
QQmlInfo *ritual_cute_qml_warning_2(
    const QObject *me,
    const QQmlError *error) {
  return new QQmlInfo(qmlWarning(me, *error));
}

//  QQmlInfo qmlWarning(const QObject *me, const QList<QQmlError>
//      &errors)
extern "C" Q_DECL_EXPORT
QQmlInfo *ritual_cute_qml_warning_3(
    const QObject *me,
    const QList<QQmlError> *errors) {
  return new QQmlInfo(qmlWarning(me, *errors));
}

//  QQmlInfo qmlDebug(const QObject *me)
extern "C" Q_DECL_EXPORT
QQmlInfo *ritual_cute_qml_debug_1(
    const QObject *me) {
  return new QQmlInfo(qmlDebug(me));
}

//  QQmlInfo qmlDebug(const QObject *me, const QQmlError &error)
extern "C" Q_DECL_EXPORT
QQmlInfo *ritual_cute_qml_debug_2(
    const QObject *me,
    const QQmlError *error) {
  return new QQmlInfo(qmlDebug(me, *error));
}

//  QQmlInfo qmlDebug(const QObject *me, const QList<QQmlError>
//      &errors)
extern "C" Q_DECL_EXPORT
QQmlInfo *ritual_cute_qml_debug_3(
    const QObject *me,
    const QList<QQmlError> *errors) {
  return new QQmlInfo(qmlDebug(me, *errors));
}
