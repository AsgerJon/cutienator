//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypeloaderdata_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: QScopedPointer needs the complete
//  'QQmlProfiler', so its header is included. The compiler refused the file
//  for the incomplete type. Kept as it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#include <QtQml/private/qqmlprofiler_p.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypeloaderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlTypeLoaderConfiguredData::QQmlTypeLoaderConfiguredData()
extern "C" Q_DECL_EXPORT
QQmlTypeLoaderConfiguredData *ritual_ZN28QQmlTypeLoaderConfiguredDataC1Ev() {
  return new QQmlTypeLoaderConfiguredData();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtQml/qqmlabstracturlinterceptor.h>
#include <QtCore/qlist.h>

//  reads the data member QStringList
//      QQmlTypeLoaderConfiguredData::importPaths
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_28QQmlTypeLoaderConfiguredData11importPaths(
    QQmlTypeLoaderConfiguredData *self) {
  return &self->importPaths;
}

//  writes the data member QStringList
//      QQmlTypeLoaderConfiguredData::importPaths
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlTypeLoaderConfiguredData11importPaths(
    QQmlTypeLoaderConfiguredData *self,
    const QList<QString> *value) {
  self->importPaths = *value;
}

//  reads the data member QStringList
//      QQmlTypeLoaderConfiguredData::pluginPaths
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_28QQmlTypeLoaderConfiguredData11pluginPaths(
    QQmlTypeLoaderConfiguredData *self) {
  return &self->pluginPaths;
}

//  writes the data member QStringList
//      QQmlTypeLoaderConfiguredData::pluginPaths
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlTypeLoaderConfiguredData11pluginPaths(
    QQmlTypeLoaderConfiguredData *self,
    const QList<QString> *value) {
  self->pluginPaths = *value;
}

//  reads the data member QList<QQmlAbstractUrlInterceptor *>
//      QQmlTypeLoaderConfiguredData::urlInterceptors
extern "C" Q_DECL_EXPORT
QList<QQmlAbstractUrlInterceptor *> *ritual_get_28QQmlTypeLoaderConfiguredData15urlInterceptors(
    QQmlTypeLoaderConfiguredData *self) {
  return &self->urlInterceptors;
}

//  writes the data member QList<QQmlAbstractUrlInterceptor *>
//      QQmlTypeLoaderConfiguredData::urlInterceptors
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlTypeLoaderConfiguredData15urlInterceptors(
    QQmlTypeLoaderConfiguredData *self,
    const QList<QQmlAbstractUrlInterceptor *> *value) {
  self->urlInterceptors = *value;
}

//  reads the data member QV4::ExecutionEngine::DiskCacheOptions
//      QQmlTypeLoaderConfiguredData::diskCacheOptions
extern "C" Q_DECL_EXPORT
int ritual_get_28QQmlTypeLoaderConfiguredData16diskCacheOptions(
    QQmlTypeLoaderConfiguredData *self) {
  return static_cast<int>(self->diskCacheOptions.toInt());
}

//  writes the data member QV4::ExecutionEngine::DiskCacheOptions
//      QQmlTypeLoaderConfiguredData::diskCacheOptions
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlTypeLoaderConfiguredData16diskCacheOptions(
    QQmlTypeLoaderConfiguredData *self,
    int value) {
  self->diskCacheOptions = QFlags<QV4::ExecutionEngine::DiskCache>::fromInt(value);
}

//  reads the data member bool QQmlTypeLoaderConfiguredData::isDebugging
extern "C" Q_DECL_EXPORT
bool ritual_get_28QQmlTypeLoaderConfiguredData11isDebugging(
    QQmlTypeLoaderConfiguredData *self) {
  return self->isDebugging;
}

//  writes the data member bool QQmlTypeLoaderConfiguredData::isDebugging
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlTypeLoaderConfiguredData11isDebugging(
    QQmlTypeLoaderConfiguredData *self,
    bool value) {
  self->isDebugging = value;
}

//  reads the data member bool QQmlTypeLoaderConfiguredData::initialized
extern "C" Q_DECL_EXPORT
bool ritual_get_28QQmlTypeLoaderConfiguredData11initialized(
    QQmlTypeLoaderConfiguredData *self) {
  return self->initialized;
}

//  writes the data member bool QQmlTypeLoaderConfiguredData::initialized
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlTypeLoaderConfiguredData11initialized(
    QQmlTypeLoaderConfiguredData *self,
    bool value) {
  self->initialized = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypeLoaderConfiguredData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypeLoaderConfiguredData() {
  return new QMetaType(QMetaType::fromType<QQmlTypeLoaderConfiguredData>());
}
