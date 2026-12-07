//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextdocumentfragment_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_TEXTHTMLPARSER)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextdocumentfragment_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtexttable.h>

//  QTextHtmlImporter::TableCellIterator::TableCellIterator(QTextTable *t)
extern "C" Q_DECL_EXPORT
QTextHtmlImporter::TableCellIterator *ritual_ZN17QTextHtmlImporter17TableCellIteratorC1EP10QTextTable(
    QTextTable *t) {
  return new QTextHtmlImporter::TableCellIterator(t);
}

//  TableCellIterator &QTextHtmlImporter::TableCellIterator::operator++()
extern "C" Q_DECL_EXPORT
QTextHtmlImporter::TableCellIterator *ritual_ZN17QTextHtmlImporter17TableCellIteratorppEv(
    QTextHtmlImporter::TableCellIterator *self) {
  return &(self->operator++());
}

//  bool QTextHtmlImporter::TableCellIterator::atEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QTextHtmlImporter17TableCellIterator5atEndEv(
    const QTextHtmlImporter::TableCellIterator *self) {
  return self->atEnd();
}

//  QTextTableCell QTextHtmlImporter::TableCellIterator::cell() const
extern "C" Q_DECL_EXPORT
QTextTableCell *ritual_ZNK17QTextHtmlImporter17TableCellIterator4cellEv(
    const QTextHtmlImporter::TableCellIterator *self) {
  return new QTextTableCell(self->cell());
}

//  reads the data member QTextTable *
//      QTextHtmlImporter::TableCellIterator::table
extern "C" Q_DECL_EXPORT
QTextTable *ritual_get_17QTextHtmlImporter17TableCellIterator5table(
    QTextHtmlImporter::TableCellIterator *self) {
  return self->table;
}

//  writes the data member QTextTable *
//      QTextHtmlImporter::TableCellIterator::table
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter17TableCellIterator5table(
    QTextHtmlImporter::TableCellIterator *self,
    QTextTable *value) {
  self->table = value;
}

//  reads the data member int QTextHtmlImporter::TableCellIterator::row
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter17TableCellIterator3row(
    QTextHtmlImporter::TableCellIterator *self) {
  return self->row;
}

//  writes the data member int QTextHtmlImporter::TableCellIterator::row
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter17TableCellIterator3row(
    QTextHtmlImporter::TableCellIterator *self,
    int value) {
  self->row = value;
}

//  reads the data member int QTextHtmlImporter::TableCellIterator::column
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter17TableCellIterator6column(
    QTextHtmlImporter::TableCellIterator *self) {
  return self->column;
}

//  writes the data member int QTextHtmlImporter::TableCellIterator::column
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter17TableCellIterator6column(
    QTextHtmlImporter::TableCellIterator *self,
    int value) {
  self->column = value;
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_TEXTHTMLPARSER)

//  QTextHtmlImporter::TableCellIterator::~TableCellIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTextHtmlImporter17TableCellIteratorD1Ev(
    QTextHtmlImporter::TableCellIterator *self) {
  delete self;
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_TEXTHTMLPARSER)

//  the QMetaType of QTextHtmlImporter::TableCellIterator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextHtmlImporter_TableCellIterator() {
  return new QMetaType(QMetaType::fromType<QTextHtmlImporter::TableCellIterator>());
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)
