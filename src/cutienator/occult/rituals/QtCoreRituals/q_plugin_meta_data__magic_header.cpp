//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qplugin.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qplugin.h>
#include <QtCore/qmetatype.h>

//  QPluginMetaData::MagicHeader::MagicHeader()
extern "C" Q_DECL_EXPORT
QPluginMetaData::MagicHeader *ritual_ZN15QPluginMetaData11MagicHeaderC1Ev() {
  return new QPluginMetaData::MagicHeader();
}

//  QPluginMetaData::MagicHeader::MagicHeader(const
//      QPluginMetaData::MagicHeader &other)
extern "C" Q_DECL_EXPORT
QPluginMetaData::MagicHeader *ritual_ZN15QPluginMetaData11MagicHeaderC1ERKS0_(
    const QPluginMetaData::MagicHeader *other) {
  return new QPluginMetaData::MagicHeader(*other);
}

//  QPluginMetaData::MagicHeader::~MagicHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPluginMetaData11MagicHeaderD1Ev(
    QPluginMetaData::MagicHeader *self) {
  delete self;
}

//  reads the data member Header QPluginMetaData::MagicHeader::header
extern "C" Q_DECL_EXPORT
QPluginMetaData::Header *ritual_get_15QPluginMetaData11MagicHeader6header(
    QPluginMetaData::MagicHeader *self) {
  return &self->header;
}

//  writes the data member Header QPluginMetaData::MagicHeader::header
extern "C" Q_DECL_EXPORT
void ritual_set_15QPluginMetaData11MagicHeader6header(
    QPluginMetaData::MagicHeader *self,
    const QPluginMetaData::Header *value) {
  self->header = *value;
}

//  the QMetaType of QPluginMetaData::MagicHeader, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPluginMetaData_MagicHeader() {
  return new QMetaType(QMetaType::fromType<QPluginMetaData::MagicHeader>());
}
