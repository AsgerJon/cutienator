//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypeloaderdata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypeloaderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlTypeLoaderThreadData::QQmlTypeLoaderThreadData()
extern "C" Q_DECL_EXPORT
QQmlTypeLoaderThreadData *ritual_ZN24QQmlTypeLoaderThreadDataC1Ev() {
  return new QQmlTypeLoaderThreadData();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member ChecksumCache
//      QQmlTypeLoaderThreadData::checksumCache
extern "C" Q_DECL_EXPORT
QHash<unsigned long long, QByteArray> *ritual_get_24QQmlTypeLoaderThreadData13checksumCache(
    QQmlTypeLoaderThreadData *self) {
  return &self->checksumCache;
}

//  writes the data member ChecksumCache
//      QQmlTypeLoaderThreadData::checksumCache
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlTypeLoaderThreadData13checksumCache(
    QQmlTypeLoaderThreadData *self,
    const QHash<unsigned long long, QByteArray> *value) {
  self->checksumCache = *value;
}

//  reads the data member QSet<QString>
//      QQmlTypeLoaderThreadData::modulesForWhichPluginsHaveBeenProcessed
extern "C" Q_DECL_EXPORT
QSet<QString> *ritual_get_24QQmlTypeLoaderThreadData39modulesForWhichPluginsHaveBeenProcessed(
    QQmlTypeLoaderThreadData *self) {
  return &self->modulesForWhichPluginsHaveBeenProcessed;
}

//  writes the data member QSet<QString>
//      QQmlTypeLoaderThreadData::modulesForWhichPluginsHaveBeenProcessed
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlTypeLoaderThreadData39modulesForWhichPluginsHaveBeenProcessed(
    QQmlTypeLoaderThreadData *self,
    const QSet<QString> *value) {
  self->modulesForWhichPluginsHaveBeenProcessed = *value;
}

//  reads the data member QSet<QString>
//      QQmlTypeLoaderThreadData::initializedPlugins
extern "C" Q_DECL_EXPORT
QSet<QString> *ritual_get_24QQmlTypeLoaderThreadData18initializedPlugins(
    QQmlTypeLoaderThreadData *self) {
  return &self->initializedPlugins;
}

//  writes the data member QSet<QString>
//      QQmlTypeLoaderThreadData::initializedPlugins
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlTypeLoaderThreadData18initializedPlugins(
    QQmlTypeLoaderThreadData *self,
    const QSet<QString> *value) {
  self->initializedPlugins = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypeLoaderThreadData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypeLoaderThreadData() {
  return new QMetaType(QMetaType::fromType<QQmlTypeLoaderThreadData>());
}
