//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qabstracttextdocumentlayout.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qabstracttextdocumentlayout.h>
#include <QtGui/qtextcursor.h>
#include <QtGui/qtextformat.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

//  QAbstractTextDocumentLayout::Selection::Selection()
extern "C" Q_DECL_EXPORT
QAbstractTextDocumentLayout::Selection *ritual_ZN27QAbstractTextDocumentLayout9SelectionC1Ev() {
  return new QAbstractTextDocumentLayout::Selection();
}

//  QAbstractTextDocumentLayout::Selection::Selection(const
//      QAbstractTextDocumentLayout::Selection &other)
extern "C" Q_DECL_EXPORT
QAbstractTextDocumentLayout::Selection *ritual_ZN27QAbstractTextDocumentLayout9SelectionC1ERKS0_(
    const QAbstractTextDocumentLayout::Selection *other) {
  return new QAbstractTextDocumentLayout::Selection(*other);
}

//  QAbstractTextDocumentLayout::Selection::~Selection()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAbstractTextDocumentLayout9SelectionD1Ev(
    QAbstractTextDocumentLayout::Selection *self) {
  delete self;
}

//  reads the data member QTextCursor
//      QAbstractTextDocumentLayout::Selection::cursor
extern "C" Q_DECL_EXPORT
QTextCursor *ritual_get_27QAbstractTextDocumentLayout9Selection6cursor(
    QAbstractTextDocumentLayout::Selection *self) {
  return &self->cursor;
}

//  writes the data member QTextCursor
//      QAbstractTextDocumentLayout::Selection::cursor
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractTextDocumentLayout9Selection6cursor(
    QAbstractTextDocumentLayout::Selection *self,
    const QTextCursor *value) {
  self->cursor = *value;
}

//  reads the data member QTextCharFormat
//      QAbstractTextDocumentLayout::Selection::format
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_get_27QAbstractTextDocumentLayout9Selection6format(
    QAbstractTextDocumentLayout::Selection *self) {
  return &self->format;
}

//  writes the data member QTextCharFormat
//      QAbstractTextDocumentLayout::Selection::format
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractTextDocumentLayout9Selection6format(
    QAbstractTextDocumentLayout::Selection *self,
    const QTextCharFormat *value) {
  self->format = *value;
}

//  the QMetaType of QAbstractTextDocumentLayout::Selection, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractTextDocumentLayout_Selection() {
  return new QMetaType(QMetaType::fromType<QAbstractTextDocumentLayout::Selection>());
}

//  QList<QAbstractTextDocumentLayout::Selection>::QList()
extern "C" Q_DECL_EXPORT
QList<QAbstractTextDocumentLayout::Selection> *ritual_list_make_QAbstractTextDocumentLayout__Selection() {
  return new QList<QAbstractTextDocumentLayout::Selection>();
}

//  void QList<QAbstractTextDocumentLayout::Selection>::append(const
//      QAbstractTextDocumentLayout::Selection &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAbstractTextDocumentLayout__Selection(
    QList<QAbstractTextDocumentLayout::Selection> *self,
    const QAbstractTextDocumentLayout::Selection *element) {
  self->append(*element);
}

//  qsizetype QList<QAbstractTextDocumentLayout::Selection>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAbstractTextDocumentLayout__Selection(
    const QList<QAbstractTextDocumentLayout::Selection> *self) {
  return self->size();
}

//  const QAbstractTextDocumentLayout::Selection
//      &QList<QAbstractTextDocumentLayout::Selection>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QAbstractTextDocumentLayout::Selection *ritual_list_at_QAbstractTextDocumentLayout__Selection(
    const QList<QAbstractTextDocumentLayout::Selection> *self,
    long long index) {
  return new QAbstractTextDocumentLayout::Selection(self->at(index));
}

//  QList<QAbstractTextDocumentLayout::Selection>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAbstractTextDocumentLayout__Selection(
    QList<QAbstractTextDocumentLayout::Selection> *self) {
  delete self;
}

//  the QMetaType of QList<QAbstractTextDocumentLayout::Selection>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QAbstractTextDocumentLayout__Selection() {
  return new QMetaType(QMetaType::fromType<QList<QAbstractTextDocumentLayout::Selection>>());
}

//  the QMetaSequence of QList<QAbstractTextDocumentLayout::Selection>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QAbstractTextDocumentLayout__Selection() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QAbstractTextDocumentLayout::Selection>>());
}
