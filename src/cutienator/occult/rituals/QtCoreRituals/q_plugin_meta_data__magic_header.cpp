//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qplugin.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qplugin.h>

//  QPluginMetaData::MagicHeader::MagicHeader()
extern "C" Q_DECL_EXPORT
QPluginMetaData::MagicHeader *ritual_ZN15QPluginMetaData11MagicHeaderC1Ev() {
  return new QPluginMetaData::MagicHeader();
}

//  QPluginMetaData::MagicHeader::~MagicHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPluginMetaData11MagicHeaderD1Ev(
    QPluginMetaData::MagicHeader *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPluginMetaData::MagicHeader::MagicHeader(const
//      QPluginMetaData::MagicHeader &other)
extern "C" Q_DECL_EXPORT
QPluginMetaData::MagicHeader *ritual_ZN15QPluginMetaData11MagicHeaderC1ERKS0_(
    const QPluginMetaData::MagicHeader *other) {
  return new QPluginMetaData::MagicHeader(*other);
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPluginMetaData::MagicHeader, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPluginMetaData_MagicHeader() {
  return new QMetaType(QMetaType::fromType<QPluginMetaData::MagicHeader>());
}
