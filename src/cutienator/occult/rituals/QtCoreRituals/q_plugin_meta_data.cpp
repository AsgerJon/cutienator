//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qplugin.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qplugin.h>
#include <QtCore/qmetatype.h>

//  quint8 QPluginMetaData::archRequirements()
extern "C" Q_DECL_EXPORT
quint8 ritual_ZN15QPluginMetaData16archRequirementsEv() {
  return QPluginMetaData::archRequirements();
}

//  QPluginMetaData::QPluginMetaData()
extern "C" Q_DECL_EXPORT
QPluginMetaData *ritual_ZN15QPluginMetaDataC1Ev() {
  return new QPluginMetaData();
}

//  QPluginMetaData::QPluginMetaData(const QPluginMetaData &other)
extern "C" Q_DECL_EXPORT
QPluginMetaData *ritual_ZN15QPluginMetaDataC1ERKS_(
    const QPluginMetaData *other) {
  return new QPluginMetaData(*other);
}

//  QPluginMetaData::~QPluginMetaData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPluginMetaDataD1Ev(QPluginMetaData *self) {
  delete self;
}

//  reads the data member const void * QPluginMetaData::data
extern "C" Q_DECL_EXPORT
const void *ritual_get_15QPluginMetaData4data(QPluginMetaData *self) {
  return self->data;
}

//  writes the data member const void * QPluginMetaData::data
extern "C" Q_DECL_EXPORT
void ritual_set_15QPluginMetaData4data(
    QPluginMetaData *self,
    const void *value) {
  self->data = value;
}

//  reads the data member size_t QPluginMetaData::size
extern "C" Q_DECL_EXPORT
size_t ritual_get_15QPluginMetaData4size(QPluginMetaData *self) {
  return self->size;
}

//  writes the data member size_t QPluginMetaData::size
extern "C" Q_DECL_EXPORT
void ritual_set_15QPluginMetaData4size(QPluginMetaData *self, size_t value) {
  self->size = value;
}

//  the QMetaType of QPluginMetaData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPluginMetaData() {
  return new QMetaType(QMetaType::fromType<QPluginMetaData>());
}
