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

//  QTextHtmlImporter::Table::Table()
extern "C" Q_DECL_EXPORT
QTextHtmlImporter::Table *ritual_ZN17QTextHtmlImporter5TableC1Ev() {
  return new QTextHtmlImporter::Table();
}

//  reads the data member bool QTextHtmlImporter::Table::isTextFrame
extern "C" Q_DECL_EXPORT
bool ritual_get_17QTextHtmlImporter5Table11isTextFrame(
    QTextHtmlImporter::Table *self) {
  return self->isTextFrame;
}

//  writes the data member bool QTextHtmlImporter::Table::isTextFrame
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter5Table11isTextFrame(
    QTextHtmlImporter::Table *self,
    bool value) {
  self->isTextFrame = value;
}

//  reads the data member int QTextHtmlImporter::Table::rows
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter5Table4rows(
    QTextHtmlImporter::Table *self) {
  return self->rows;
}

//  writes the data member int QTextHtmlImporter::Table::rows
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter5Table4rows(
    QTextHtmlImporter::Table *self,
    int value) {
  self->rows = value;
}

//  reads the data member int QTextHtmlImporter::Table::columns
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter5Table7columns(
    QTextHtmlImporter::Table *self) {
  return self->columns;
}

//  writes the data member int QTextHtmlImporter::Table::columns
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter5Table7columns(
    QTextHtmlImporter::Table *self,
    int value) {
  self->columns = value;
}

//  reads the data member int QTextHtmlImporter::Table::currentRow
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter5Table10currentRow(
    QTextHtmlImporter::Table *self) {
  return self->currentRow;
}

//  writes the data member int QTextHtmlImporter::Table::currentRow
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter5Table10currentRow(
    QTextHtmlImporter::Table *self,
    int value) {
  self->currentRow = value;
}

//  reads the data member int QTextHtmlImporter::Table::lastIndent
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextHtmlImporter5Table10lastIndent(
    QTextHtmlImporter::Table *self) {
  return self->lastIndent;
}

//  writes the data member int QTextHtmlImporter::Table::lastIndent
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter5Table10lastIndent(
    QTextHtmlImporter::Table *self,
    int value) {
  self->lastIndent = value;
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_TEXTHTMLPARSER)

//  QList<QTextHtmlImporter::Table>::QList()
extern "C" Q_DECL_EXPORT
QList<QTextHtmlImporter::Table> *ritual_list_make_QTextHtmlImporter__Table() {
  return new QList<QTextHtmlImporter::Table>();
}

//  void QList<QTextHtmlImporter::Table>::append(const
//      QTextHtmlImporter::Table &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTextHtmlImporter__Table(
    QList<QTextHtmlImporter::Table> *self,
    const QTextHtmlImporter::Table *element) {
  self->append(*element);
}

//  qsizetype QList<QTextHtmlImporter::Table>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTextHtmlImporter__Table(
    const QList<QTextHtmlImporter::Table> *self) {
  return self->size();
}

//  const QTextHtmlImporter::Table
//      &QList<QTextHtmlImporter::Table>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTextHtmlImporter::Table *ritual_list_at_QTextHtmlImporter__Table(
    const QList<QTextHtmlImporter::Table> *self,
    long long index) {
  return new QTextHtmlImporter::Table(self->at(index));
}

//  QList<QTextHtmlImporter::Table>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTextHtmlImporter__Table(
    QList<QTextHtmlImporter::Table> *self) {
  delete self;
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_TEXTHTMLPARSER)

//  QTextHtmlImporter::Table::~Table()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTextHtmlImporter5TableD1Ev(QTextHtmlImporter::Table *self) {
  delete self;
}

//  reads the data member TableCellIterator
//      QTextHtmlImporter::Table::currentCell
extern "C" Q_DECL_EXPORT
QTextHtmlImporter::TableCellIterator *ritual_get_17QTextHtmlImporter5Table11currentCell(
    QTextHtmlImporter::Table *self) {
  return &self->currentCell;
}

//  writes the data member TableCellIterator
//      QTextHtmlImporter::Table::currentCell
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter5Table11currentCell(
    QTextHtmlImporter::Table *self,
    const QTextHtmlImporter::TableCellIterator *value) {
  self->currentCell = *value;
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qtextobject.h>

#if !defined(QT_NO_TEXTHTMLPARSER)

//  reads the data member QPointer<QTextFrame>
//      QTextHtmlImporter::Table::frame
extern "C" Q_DECL_EXPORT
QTextFrame *ritual_get_17QTextHtmlImporter5Table5frame(
    QTextHtmlImporter::Table *self) {
  return (self->frame).data();
}

//  writes the data member QPointer<QTextFrame>
//      QTextHtmlImporter::Table::frame
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextHtmlImporter5Table5frame(
    QTextHtmlImporter::Table *self,
    QTextFrame *value) {
  self->frame = QPointer<QTextFrame>(value);
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_TEXTHTMLPARSER)

//  the QMetaType of QTextHtmlImporter::Table, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextHtmlImporter_Table() {
  return new QMetaType(QMetaType::fromType<QTextHtmlImporter::Table>());
}

//  the QMetaType of QList<QTextHtmlImporter::Table>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTextHtmlImporter__Table() {
  return new QMetaType(QMetaType::fromType<QList<QTextHtmlImporter::Table>>());
}

//  the QMetaSequence of QList<QTextHtmlImporter::Table>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTextHtmlImporter__Table() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTextHtmlImporter::Table>>());
}

#endif  // !defined(QT_NO_TEXTHTMLPARSER)
