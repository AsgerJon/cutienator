//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextobject_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/qtextobject.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qtextobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTextObject *QTextObjectPrivate::q_func()
extern "C" Q_DECL_EXPORT
QTextObject *ritual_ZN18QTextObjectPrivate6q_funcEv(
    QTextObjectPrivate *self) {
  return self->q_func();
}

//  const QTextObject *QTextObjectPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QTextObject *ritual_ZNK18QTextObjectPrivate6q_funcEv(
    const QTextObjectPrivate *self) {
  return self->q_func();
}

//  QTextObjectPrivate::QTextObjectPrivate(QTextDocument *doc)
extern "C" Q_DECL_EXPORT
QTextObjectPrivate *ritual_ZN18QTextObjectPrivateC1EP13QTextDocument(
    QTextDocument *doc) {
  return new QTextObjectPrivate(doc);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QTextDocumentPrivate *
//      QTextObjectPrivate::pieceTable
extern "C" Q_DECL_EXPORT
QTextDocumentPrivate *ritual_get_18QTextObjectPrivate10pieceTable(
    QTextObjectPrivate *self) {
  return self->pieceTable;
}

//  writes the data member QTextDocumentPrivate *
//      QTextObjectPrivate::pieceTable
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextObjectPrivate10pieceTable(
    QTextObjectPrivate *self,
    QTextDocumentPrivate *value) {
  self->pieceTable = value;
}

//  reads the data member int QTextObjectPrivate::objectIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextObjectPrivate11objectIndex(QTextObjectPrivate *self) {
  return self->objectIndex;
}

//  writes the data member int QTextObjectPrivate::objectIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextObjectPrivate11objectIndex(
    QTextObjectPrivate *self,
    int value) {
  self->objectIndex = value;
}
