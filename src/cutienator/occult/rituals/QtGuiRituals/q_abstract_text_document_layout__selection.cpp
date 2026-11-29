//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qabstracttextdocumentlayout.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qabstracttextdocumentlayout.h>

//  QAbstractTextDocumentLayout::Selection::~Selection()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAbstractTextDocumentLayout9SelectionD1Ev(
    QAbstractTextDocumentLayout::Selection *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qtextcursor.h>
#include <QtGui/qtextformat.h>
#include <QtCore/qlist.h>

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
