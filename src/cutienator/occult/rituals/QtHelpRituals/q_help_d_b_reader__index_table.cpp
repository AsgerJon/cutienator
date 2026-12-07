//  Written by dev_tooling.RitualGenerator from the records of
//  QtHelp/6.12.0/QtHelp/private/qhelpdbreader_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtHelp/QtHelp>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHelp/private/qhelpdbreader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHelpDBReader::IndexTable::~IndexTable()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QHelpDBReader10IndexTableD1Ev(
    QHelpDBReader::IndexTable *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QHelpDBReader::IndexTable::IndexTable()
extern "C" Q_DECL_EXPORT
QHelpDBReader::IndexTable *ritual_ZN13QHelpDBReader10IndexTableC1Ev() {
  return new QHelpDBReader::IndexTable();
}

//  QHelpDBReader::IndexTable::IndexTable(const QHelpDBReader::IndexTable
//      &other)
extern "C" Q_DECL_EXPORT
QHelpDBReader::IndexTable *ritual_ZN13QHelpDBReader10IndexTableC1ERKS0_(
    const QHelpDBReader::IndexTable *other) {
  return new QHelpDBReader::IndexTable(*other);
}

//  reads the data member QList<IndexItem>
//      QHelpDBReader::IndexTable::indexItems
extern "C" Q_DECL_EXPORT
QList<QHelpDBReader::IndexItem> *ritual_get_13QHelpDBReader10IndexTable10indexItems(
    QHelpDBReader::IndexTable *self) {
  return &self->indexItems;
}

//  writes the data member QList<IndexItem>
//      QHelpDBReader::IndexTable::indexItems
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader10IndexTable10indexItems(
    QHelpDBReader::IndexTable *self,
    const QList<QHelpDBReader::IndexItem> *value) {
  self->indexItems = *value;
}

//  reads the data member QList<FileItem>
//      QHelpDBReader::IndexTable::fileItems
extern "C" Q_DECL_EXPORT
QList<QHelpDBReader::FileItem> *ritual_get_13QHelpDBReader10IndexTable9fileItems(
    QHelpDBReader::IndexTable *self) {
  return &self->fileItems;
}

//  writes the data member QList<FileItem>
//      QHelpDBReader::IndexTable::fileItems
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader10IndexTable9fileItems(
    QHelpDBReader::IndexTable *self,
    const QList<QHelpDBReader::FileItem> *value) {
  self->fileItems = *value;
}

//  reads the data member QList<ContentsItem>
//      QHelpDBReader::IndexTable::contentsItems
extern "C" Q_DECL_EXPORT
QList<QHelpDBReader::ContentsItem> *ritual_get_13QHelpDBReader10IndexTable13contentsItems(
    QHelpDBReader::IndexTable *self) {
  return &self->contentsItems;
}

//  writes the data member QList<ContentsItem>
//      QHelpDBReader::IndexTable::contentsItems
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader10IndexTable13contentsItems(
    QHelpDBReader::IndexTable *self,
    const QList<QHelpDBReader::ContentsItem> *value) {
  self->contentsItems = *value;
}

//  reads the data member QStringList
//      QHelpDBReader::IndexTable::usedFilterAttributes
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13QHelpDBReader10IndexTable20usedFilterAttributes(
    QHelpDBReader::IndexTable *self) {
  return &self->usedFilterAttributes;
}

//  writes the data member QStringList
//      QHelpDBReader::IndexTable::usedFilterAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader10IndexTable20usedFilterAttributes(
    QHelpDBReader::IndexTable *self,
    const QList<QString> *value) {
  self->usedFilterAttributes = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHelpDBReader::IndexTable, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHelpDBReader_IndexTable() {
  return new QMetaType(QMetaType::fromType<QHelpDBReader::IndexTable>());
}
