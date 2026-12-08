//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qplugin.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qplugin.h>
#include <QtCore/qmetatype.h>

//  QPluginMetaData::Header::Header()
extern "C" Q_DECL_EXPORT
QPluginMetaData::Header *ritual_ZN15QPluginMetaData6HeaderC1Ev() {
  return new QPluginMetaData::Header();
}

//  QPluginMetaData::Header::Header(const QPluginMetaData::Header &other)
extern "C" Q_DECL_EXPORT
QPluginMetaData::Header *ritual_ZN15QPluginMetaData6HeaderC1ERKS0_(
    const QPluginMetaData::Header *other) {
  return new QPluginMetaData::Header(*other);
}

//  QPluginMetaData::Header::~Header()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPluginMetaData6HeaderD1Ev(QPluginMetaData::Header *self) {
  delete self;
}

//  reads the data member quint8 QPluginMetaData::Header::version
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QPluginMetaData6Header7version(
    QPluginMetaData::Header *self) {
  return self->version;
}

//  writes the data member quint8 QPluginMetaData::Header::version
extern "C" Q_DECL_EXPORT
void ritual_set_15QPluginMetaData6Header7version(
    QPluginMetaData::Header *self,
    quint8 value) {
  self->version = value;
}

//  reads the data member quint8 QPluginMetaData::Header::qt_major_version
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QPluginMetaData6Header16qt_major_version(
    QPluginMetaData::Header *self) {
  return self->qt_major_version;
}

//  writes the data member quint8 QPluginMetaData::Header::qt_major_version
extern "C" Q_DECL_EXPORT
void ritual_set_15QPluginMetaData6Header16qt_major_version(
    QPluginMetaData::Header *self,
    quint8 value) {
  self->qt_major_version = value;
}

//  reads the data member quint8 QPluginMetaData::Header::qt_minor_version
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QPluginMetaData6Header16qt_minor_version(
    QPluginMetaData::Header *self) {
  return self->qt_minor_version;
}

//  writes the data member quint8 QPluginMetaData::Header::qt_minor_version
extern "C" Q_DECL_EXPORT
void ritual_set_15QPluginMetaData6Header16qt_minor_version(
    QPluginMetaData::Header *self,
    quint8 value) {
  self->qt_minor_version = value;
}

//  reads the data member quint8
//      QPluginMetaData::Header::plugin_arch_requirements
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QPluginMetaData6Header24plugin_arch_requirements(
    QPluginMetaData::Header *self) {
  return self->plugin_arch_requirements;
}

//  writes the data member quint8
//      QPluginMetaData::Header::plugin_arch_requirements
extern "C" Q_DECL_EXPORT
void ritual_set_15QPluginMetaData6Header24plugin_arch_requirements(
    QPluginMetaData::Header *self,
    quint8 value) {
  self->plugin_arch_requirements = value;
}

//  the QMetaType of QPluginMetaData::Header, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPluginMetaData_Header() {
  return new QMetaType(QMetaType::fromType<QPluginMetaData::Header>());
}
