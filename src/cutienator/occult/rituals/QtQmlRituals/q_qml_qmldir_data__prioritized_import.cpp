//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldirdata_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldirdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlQmldirData::PrioritizedImport::PrioritizedImport()
extern "C" Q_DECL_EXPORT
QQmlQmldirData::PrioritizedImport *ritual_ZN14QQmlQmldirData17PrioritizedImportC1Ev() {
  return new QQmlQmldirData::PrioritizedImport();
}

//  reads the data member int QQmlQmldirData::PrioritizedImport::priority
extern "C" Q_DECL_EXPORT
int ritual_get_14QQmlQmldirData17PrioritizedImport8priority(
    QQmlQmldirData::PrioritizedImport *self) {
  return self->priority;
}

//  writes the data member int QQmlQmldirData::PrioritizedImport::priority
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlQmldirData17PrioritizedImport8priority(
    QQmlQmldirData::PrioritizedImport *self,
    int value) {
  self->priority = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlQmldirData::PrioritizedImport::~PrioritizedImport()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlQmldirData17PrioritizedImportD1Ev(
    QQmlQmldirData::PrioritizedImport *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQml/private/qqmltypeloader_p.h>

//  reads the data member PendingImportPtr
//      QQmlQmldirData::PrioritizedImport::import
extern "C" Q_DECL_EXPORT
std::shared_ptr<QQmlTypeLoader::Blob::PendingImport> *ritual_get_14QQmlQmldirData17PrioritizedImport6import(
    QQmlQmldirData::PrioritizedImport *self) {
  return new std::shared_ptr<QQmlTypeLoader::Blob::PendingImport>(self->import);
}

//  writes the data member PendingImportPtr
//      QQmlQmldirData::PrioritizedImport::import
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlQmldirData17PrioritizedImport6import(
    QQmlQmldirData::PrioritizedImport *self,
    const std::shared_ptr<QQmlTypeLoader::Blob::PendingImport> *value) {
  self->import = value ? *value : std::shared_ptr<QQmlTypeLoader::Blob::PendingImport>();
}

//  a std::shared_ptr<QQmlTypeLoader::Blob::PendingImport> Python holds (get)
extern "C" Q_DECL_EXPORT
QQmlTypeLoader::Blob::PendingImport *ritual_get_QQmlQmldirData_PrioritizedImport__ssp_QQmlTypeLoader_Blob_PendingImport(
    std::shared_ptr<QQmlTypeLoader::Blob::PendingImport> *self) {
  return self->get();
}

//  a std::shared_ptr<QQmlTypeLoader::Blob::PendingImport> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QQmlTypeLoader::Blob::PendingImport> *ritual_share_QQmlQmldirData_PrioritizedImport__ssp_QQmlTypeLoader_Blob_PendingImport(
    QQmlTypeLoader::Blob::PendingImport *self) {
  return new std::shared_ptr<QQmlTypeLoader::Blob::PendingImport>(self);
}

//  a std::shared_ptr<QQmlTypeLoader::Blob::PendingImport> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlQmldirData_PrioritizedImport__ssp_QQmlTypeLoader_Blob_PendingImport(
    std::shared_ptr<QQmlTypeLoader::Blob::PendingImport> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlQmldirData::PrioritizedImport, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlQmldirData_PrioritizedImport() {
  return new QMetaType(QMetaType::fromType<QQmlQmldirData::PrioritizedImport>());
}
