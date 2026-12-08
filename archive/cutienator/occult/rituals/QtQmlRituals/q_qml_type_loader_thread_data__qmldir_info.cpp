//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypeloaderdata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypeloaderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlTypeLoaderThreadData::QmldirInfo::~QmldirInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlTypeLoaderThreadData10QmldirInfoD1Ev(
    QQmlTypeLoaderThreadData::QmldirInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qtyperevision.h>
#include <QtCore/qstring.h>

//  QQmlTypeLoaderThreadData::QmldirInfo::QmldirInfo()
extern "C" Q_DECL_EXPORT
QQmlTypeLoaderThreadData::QmldirInfo *ritual_ZN24QQmlTypeLoaderThreadData10QmldirInfoC1Ev() {
  return new QQmlTypeLoaderThreadData::QmldirInfo();
}

//  QQmlTypeLoaderThreadData::QmldirInfo::QmldirInfo(const
//      QQmlTypeLoaderThreadData::QmldirInfo &other)
extern "C" Q_DECL_EXPORT
QQmlTypeLoaderThreadData::QmldirInfo *ritual_ZN24QQmlTypeLoaderThreadData10QmldirInfoC1ERKS0_(
    const QQmlTypeLoaderThreadData::QmldirInfo *other) {
  return new QQmlTypeLoaderThreadData::QmldirInfo(*other);
}

//  reads the data member QTypeRevision
//      QQmlTypeLoaderThreadData::QmldirInfo::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_24QQmlTypeLoaderThreadData10QmldirInfo7version(
    QQmlTypeLoaderThreadData::QmldirInfo *self) {
  return &self->version;
}

//  writes the data member QTypeRevision
//      QQmlTypeLoaderThreadData::QmldirInfo::version
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlTypeLoaderThreadData10QmldirInfo7version(
    QQmlTypeLoaderThreadData::QmldirInfo *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  reads the data member QString
//      QQmlTypeLoaderThreadData::QmldirInfo::qmldirFilePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QQmlTypeLoaderThreadData10QmldirInfo14qmldirFilePath(
    QQmlTypeLoaderThreadData::QmldirInfo *self) {
  return new QString(self->qmldirFilePath);
}

//  writes the data member QString
//      QQmlTypeLoaderThreadData::QmldirInfo::qmldirFilePath
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlTypeLoaderThreadData10QmldirInfo14qmldirFilePath(
    QQmlTypeLoaderThreadData::QmldirInfo *self,
    const QString *value) {
  self->qmldirFilePath = *value;
}

//  reads the data member QString
//      QQmlTypeLoaderThreadData::QmldirInfo::qmldirPathUrl
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QQmlTypeLoaderThreadData10QmldirInfo13qmldirPathUrl(
    QQmlTypeLoaderThreadData::QmldirInfo *self) {
  return new QString(self->qmldirPathUrl);
}

//  writes the data member QString
//      QQmlTypeLoaderThreadData::QmldirInfo::qmldirPathUrl
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlTypeLoaderThreadData10QmldirInfo13qmldirPathUrl(
    QQmlTypeLoaderThreadData::QmldirInfo *self,
    const QString *value) {
  self->qmldirPathUrl = *value;
}

//  reads the data member QmldirInfo *
//      QQmlTypeLoaderThreadData::QmldirInfo::next
extern "C" Q_DECL_EXPORT
QQmlTypeLoaderThreadData::QmldirInfo *ritual_get_24QQmlTypeLoaderThreadData10QmldirInfo4next(
    QQmlTypeLoaderThreadData::QmldirInfo *self) {
  return self->next;
}

//  writes the data member QmldirInfo *
//      QQmlTypeLoaderThreadData::QmldirInfo::next
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlTypeLoaderThreadData10QmldirInfo4next(
    QQmlTypeLoaderThreadData::QmldirInfo *self,
    QQmlTypeLoaderThreadData::QmldirInfo *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypeLoaderThreadData::QmldirInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypeLoaderThreadData_QmldirInfo() {
  return new QMetaType(QMetaType::fromType<QQmlTypeLoaderThreadData::QmldirInfo>());
}
