//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qmetaobjectbuilder_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmetaobjectbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QMetaStringTable::QMetaStringTable(const QByteArray &className)
extern "C" Q_DECL_EXPORT
QMetaStringTable *ritual_ZN16QMetaStringTableC1ERK10QByteArray(
    const QByteArray *className) {
  return new QMetaStringTable(*className);
}

//  int QMetaStringTable::enter(const QByteArray &value)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QMetaStringTable5enterERK10QByteArray(
    QMetaStringTable *self,
    const QByteArray *value) {
  return self->enter(*value);
}

//  int QMetaStringTable::preferredAlignment()
extern "C" Q_DECL_EXPORT
int ritual_ZN16QMetaStringTable18preferredAlignmentEv() {
  return QMetaStringTable::preferredAlignment();
}

//  int QMetaStringTable::blobSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QMetaStringTable8blobSizeEv(const QMetaStringTable *self) {
  return self->blobSize();
}

//  void QMetaStringTable::writeBlob(char *out) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16QMetaStringTable9writeBlobEPc(
    const QMetaStringTable *self,
    char *out) {
  self->writeBlob(out);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QMetaStringTable::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_16QMetaStringTable7m_index(QMetaStringTable *self) {
  return self->m_index;
}

//  writes the data member int QMetaStringTable::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_16QMetaStringTable7m_index(
    QMetaStringTable *self,
    int value) {
  self->m_index = value;
}

//  reads the data member QByteArray QMetaStringTable::m_className
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16QMetaStringTable11m_className(
    QMetaStringTable *self) {
  return &self->m_className;
}

//  writes the data member QByteArray QMetaStringTable::m_className
extern "C" Q_DECL_EXPORT
void ritual_set_16QMetaStringTable11m_className(
    QMetaStringTable *self,
    const QByteArray *value) {
  self->m_className = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member Entries QMetaStringTable::m_entries
extern "C" Q_DECL_EXPORT
QHash<QByteArray, int> *ritual_get_16QMetaStringTable9m_entries(
    QMetaStringTable *self) {
  return &self->m_entries;
}

//  writes the data member Entries QMetaStringTable::m_entries
extern "C" Q_DECL_EXPORT
void ritual_set_16QMetaStringTable9m_entries(
    QMetaStringTable *self,
    const QHash<QByteArray, int> *value) {
  self->m_entries = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMetaStringTable, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaStringTable() {
  return new QMetaType(QMetaType::fromType<QMetaStringTable>());
}
