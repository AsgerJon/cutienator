//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DAsset
//  Import/6.12.0/QtQuick3DAssetImport/private/qssgassetimportmanager_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DAssetImport/private/qtquick3dassetimportglobal_p.h>
#include <QtQuick3DAssetImport/QtQuick3DAssetImport>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetImport/private/qssgassetimportmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QSSGAssetImporterPluginInfo::~QSSGAssetImporterPluginInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSSGAssetImporterPluginInfoD1Ev(
    QSSGAssetImporterPluginInfo *self) {
  delete self;
}

//  QList<QSSGAssetImporterPluginInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGAssetImporterPluginInfo> *ritual_list_make_QSSGAssetImporterPluginInfo() {
  return new QList<QSSGAssetImporterPluginInfo>();
}

//  void QList<QSSGAssetImporterPluginInfo>::append(const
//      QSSGAssetImporterPluginInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGAssetImporterPluginInfo(
    QList<QSSGAssetImporterPluginInfo> *self,
    const QSSGAssetImporterPluginInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGAssetImporterPluginInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGAssetImporterPluginInfo(
    const QList<QSSGAssetImporterPluginInfo> *self) {
  return self->size();
}

//  const QSSGAssetImporterPluginInfo
//      &QList<QSSGAssetImporterPluginInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGAssetImporterPluginInfo *ritual_list_at_QSSGAssetImporterPluginInfo(
    const QList<QSSGAssetImporterPluginInfo> *self,
    long long index) {
  return new QSSGAssetImporterPluginInfo(self->at(index));
}

//  QList<QSSGAssetImporterPluginInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGAssetImporterPluginInfo(
    QList<QSSGAssetImporterPluginInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qjsonobject.h>

//  QSSGAssetImporterPluginInfo::QSSGAssetImporterPluginInfo()
extern "C" Q_DECL_EXPORT
QSSGAssetImporterPluginInfo *ritual_ZN27QSSGAssetImporterPluginInfoC1Ev() {
  return new QSSGAssetImporterPluginInfo();
}

//  QSSGAssetImporterPluginInfo::QSSGAssetImporterPluginInfo(const
//      QSSGAssetImporterPluginInfo &other)
extern "C" Q_DECL_EXPORT
QSSGAssetImporterPluginInfo *ritual_ZN27QSSGAssetImporterPluginInfoC1ERKS_(
    const QSSGAssetImporterPluginInfo *other) {
  return new QSSGAssetImporterPluginInfo(*other);
}

//  reads the data member QString QSSGAssetImporterPluginInfo::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QSSGAssetImporterPluginInfo4name(
    QSSGAssetImporterPluginInfo *self) {
  return new QString(self->name);
}

//  writes the data member QString QSSGAssetImporterPluginInfo::name
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGAssetImporterPluginInfo4name(
    QSSGAssetImporterPluginInfo *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QStringList
//      QSSGAssetImporterPluginInfo::inputExtensions
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_27QSSGAssetImporterPluginInfo15inputExtensions(
    QSSGAssetImporterPluginInfo *self) {
  return &self->inputExtensions;
}

//  writes the data member QStringList
//      QSSGAssetImporterPluginInfo::inputExtensions
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGAssetImporterPluginInfo15inputExtensions(
    QSSGAssetImporterPluginInfo *self,
    const QList<QString> *value) {
  self->inputExtensions = *value;
}

//  reads the data member QString
//      QSSGAssetImporterPluginInfo::outputExtension
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QSSGAssetImporterPluginInfo15outputExtension(
    QSSGAssetImporterPluginInfo *self) {
  return new QString(self->outputExtension);
}

//  writes the data member QString
//      QSSGAssetImporterPluginInfo::outputExtension
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGAssetImporterPluginInfo15outputExtension(
    QSSGAssetImporterPluginInfo *self,
    const QString *value) {
  self->outputExtension = *value;
}

//  reads the data member QString QSSGAssetImporterPluginInfo::type
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QSSGAssetImporterPluginInfo4type(
    QSSGAssetImporterPluginInfo *self) {
  return new QString(self->type);
}

//  writes the data member QString QSSGAssetImporterPluginInfo::type
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGAssetImporterPluginInfo4type(
    QSSGAssetImporterPluginInfo *self,
    const QString *value) {
  self->type = *value;
}

//  reads the data member QJsonObject
//      QSSGAssetImporterPluginInfo::importOptions
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_get_27QSSGAssetImporterPluginInfo13importOptions(
    QSSGAssetImporterPluginInfo *self) {
  return &self->importOptions;
}

//  writes the data member QJsonObject
//      QSSGAssetImporterPluginInfo::importOptions
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGAssetImporterPluginInfo13importOptions(
    QSSGAssetImporterPluginInfo *self,
    const QJsonObject *value) {
  self->importOptions = *value;
}

//  reads the data member QString
//      QSSGAssetImporterPluginInfo::typeDescription
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QSSGAssetImporterPluginInfo15typeDescription(
    QSSGAssetImporterPluginInfo *self) {
  return new QString(self->typeDescription);
}

//  writes the data member QString
//      QSSGAssetImporterPluginInfo::typeDescription
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGAssetImporterPluginInfo15typeDescription(
    QSSGAssetImporterPluginInfo *self,
    const QString *value) {
  self->typeDescription = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGAssetImporterPluginInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGAssetImporterPluginInfo() {
  return new QMetaType(QMetaType::fromType<QSSGAssetImporterPluginInfo>());
}

//  the QMetaType of QList<QSSGAssetImporterPluginInfo>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGAssetImporterPluginInfo() {
  return new QMetaType(QMetaType::fromType<QList<QSSGAssetImporterPluginInfo>>());
}

//  the QMetaSequence of QList<QSSGAssetImporterPluginInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGAssetImporterPluginInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGAssetImporterPluginInfo>>());
}
