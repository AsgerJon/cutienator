//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qplugin.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qplugin.h>

//  quint8 QPluginMetaData::archRequirements()
extern "C" Q_DECL_EXPORT
quint8 ritual_ZN15QPluginMetaData16archRequirementsEv() {
  return QPluginMetaData::archRequirements();
}

//  QPluginMetaData::~QPluginMetaData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPluginMetaDataD1Ev(QPluginMetaData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPluginMetaData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPluginMetaData() {
  return new QMetaType(QMetaType::fromType<QPluginMetaData>());
}
