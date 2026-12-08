//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qplugin.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qplugin.h>
#include <QtCore/qmetatype.h>

//  QPluginMetaData::ElfNoteHeader::ElfNoteHeader(quint32 payloadSize)
extern "C" Q_DECL_EXPORT
QPluginMetaData::ElfNoteHeader *ritual_ZN15QPluginMetaData13ElfNoteHeaderC1Ej(
    quint32 payloadSize) {
  return new QPluginMetaData::ElfNoteHeader(payloadSize);
}

//  QPluginMetaData::ElfNoteHeader::ElfNoteHeader(const
//      QPluginMetaData::ElfNoteHeader &other)
extern "C" Q_DECL_EXPORT
QPluginMetaData::ElfNoteHeader *ritual_ZN15QPluginMetaData13ElfNoteHeaderC1ERKS0_(
    const QPluginMetaData::ElfNoteHeader *other) {
  return new QPluginMetaData::ElfNoteHeader(*other);
}

//  QPluginMetaData::ElfNoteHeader::~ElfNoteHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPluginMetaData13ElfNoteHeaderD1Ev(
    QPluginMetaData::ElfNoteHeader *self) {
  delete self;
}

//  reads the data member quint32 QPluginMetaData::ElfNoteHeader::n_namesz
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QPluginMetaData13ElfNoteHeader8n_namesz(
    QPluginMetaData::ElfNoteHeader *self) {
  return self->n_namesz;
}

//  writes the data member quint32 QPluginMetaData::ElfNoteHeader::n_namesz
extern "C" Q_DECL_EXPORT
void ritual_set_15QPluginMetaData13ElfNoteHeader8n_namesz(
    QPluginMetaData::ElfNoteHeader *self,
    quint32 value) {
  self->n_namesz = value;
}

//  reads the data member quint32 QPluginMetaData::ElfNoteHeader::n_descsz
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QPluginMetaData13ElfNoteHeader8n_descsz(
    QPluginMetaData::ElfNoteHeader *self) {
  return self->n_descsz;
}

//  writes the data member quint32 QPluginMetaData::ElfNoteHeader::n_descsz
extern "C" Q_DECL_EXPORT
void ritual_set_15QPluginMetaData13ElfNoteHeader8n_descsz(
    QPluginMetaData::ElfNoteHeader *self,
    quint32 value) {
  self->n_descsz = value;
}

//  reads the data member quint32 QPluginMetaData::ElfNoteHeader::n_type
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QPluginMetaData13ElfNoteHeader6n_type(
    QPluginMetaData::ElfNoteHeader *self) {
  return self->n_type;
}

//  writes the data member quint32 QPluginMetaData::ElfNoteHeader::n_type
extern "C" Q_DECL_EXPORT
void ritual_set_15QPluginMetaData13ElfNoteHeader6n_type(
    QPluginMetaData::ElfNoteHeader *self,
    quint32 value) {
  self->n_type = value;
}

//  reads the data member Header QPluginMetaData::ElfNoteHeader::header
extern "C" Q_DECL_EXPORT
QPluginMetaData::Header *ritual_get_15QPluginMetaData13ElfNoteHeader6header(
    QPluginMetaData::ElfNoteHeader *self) {
  return &self->header;
}

//  writes the data member Header QPluginMetaData::ElfNoteHeader::header
extern "C" Q_DECL_EXPORT
void ritual_set_15QPluginMetaData13ElfNoteHeader6header(
    QPluginMetaData::ElfNoteHeader *self,
    const QPluginMetaData::Header *value) {
  self->header = *value;
}

//  the QMetaType of QPluginMetaData::ElfNoteHeader, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPluginMetaData_ElfNoteHeader() {
  return new QMetaType(QMetaType::fromType<QPluginMetaData::ElfNoteHeader>());
}
