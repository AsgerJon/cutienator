//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qabstracttextdocumentlayout_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/qabstracttextdocumentlayout.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qabstracttextdocumentlayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>

//  QAbstractTextDocumentLayout *QAbstractTextDocumentLayoutPrivate::q_func()
extern "C" Q_DECL_EXPORT
QAbstractTextDocumentLayout *ritual_ZN34QAbstractTextDocumentLayoutPrivate6q_funcEv(
    QAbstractTextDocumentLayoutPrivate *self) {
  return self->q_func();
}

//  const QAbstractTextDocumentLayout
//      *QAbstractTextDocumentLayoutPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAbstractTextDocumentLayout *ritual_ZNK34QAbstractTextDocumentLayoutPrivate6q_funcEv(
    const QAbstractTextDocumentLayoutPrivate *self) {
  return self->q_func();
}

//  QAbstractTextDocumentLayoutPrivate::QAbstractTextDocumentLayoutPrivate()
extern "C" Q_DECL_EXPORT
QAbstractTextDocumentLayoutPrivate *ritual_ZN34QAbstractTextDocumentLayoutPrivateC1Ev() {
  return new QAbstractTextDocumentLayoutPrivate();
}

//  QAbstractTextDocumentLayoutPrivate::~QAbstractTextDocumentLayoutPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QAbstractTextDocumentLayoutPrivateD1Ev(
    QAbstractTextDocumentLayoutPrivate *self) {
  delete self;
}

//  void QAbstractTextDocumentLayoutPrivate::setDocument(QTextDocument *doc)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QAbstractTextDocumentLayoutPrivate11setDocumentEP13QTextDocument(
    QAbstractTextDocumentLayoutPrivate *self,
    QTextDocument *doc) {
  self->setDocument(doc);
}

//  QAbstractTextDocumentLayoutPrivate
//      *QAbstractTextDocumentLayoutPrivate::get(QAbstractTextDocumentLayout
//      *layout)
extern "C" Q_DECL_EXPORT
QAbstractTextDocumentLayoutPrivate *ritual_ZN34QAbstractTextDocumentLayoutPrivate3getEP27QAbstractTextDocumentLayout(
    QAbstractTextDocumentLayout *layout) {
  return QAbstractTextDocumentLayoutPrivate::get(layout);
}

//  bool QAbstractTextDocumentLayoutPrivate::hasHandlers() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK34QAbstractTextDocumentLayoutPrivate11hasHandlersEv(
    const QAbstractTextDocumentLayoutPrivate *self) {
  return self->hasHandlers();
}

//  int QAbstractTextDocumentLayoutPrivate::_q_dynamicPageCountSlot() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK34QAbstractTextDocumentLayoutPrivate23_q_dynamicPageCountSlotEv(
    const QAbstractTextDocumentLayoutPrivate *self) {
  return self->_q_dynamicPageCountSlot();
}

//  QSizeF QAbstractTextDocumentLayoutPrivate::_q_dynamicDocumentSizeSlot()
//      const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK34QAbstractTextDocumentLayoutPrivate26_q_dynamicDocumentSizeSlotEv(
    const QAbstractTextDocumentLayoutPrivate *self) {
  return new QSizeF(self->_q_dynamicDocumentSizeSlot());
}

//  void QAbstractTextDocumentLayoutPrivate::_q_handlerDestroyed(QObject
//      *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QAbstractTextDocumentLayoutPrivate19_q_handlerDestroyedEP7QObject(
    QAbstractTextDocumentLayoutPrivate *self,
    QObject *obj) {
  self->_q_handlerDestroyed(obj);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member HandlerHash
//      QAbstractTextDocumentLayoutPrivate::handlers
extern "C" Q_DECL_EXPORT
QHash<int, QTextObjectHandler> *ritual_get_34QAbstractTextDocumentLayoutPrivate8handlers(
    QAbstractTextDocumentLayoutPrivate *self) {
  return &self->handlers;
}

//  writes the data member HandlerHash
//      QAbstractTextDocumentLayoutPrivate::handlers
extern "C" Q_DECL_EXPORT
void ritual_set_34QAbstractTextDocumentLayoutPrivate8handlers(
    QAbstractTextDocumentLayoutPrivate *self,
    const QHash<int, QTextObjectHandler> *value) {
  self->handlers = *value;
}

//  reads the data member QPaintDevice *
//      QAbstractTextDocumentLayoutPrivate::paintDevice
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_get_34QAbstractTextDocumentLayoutPrivate11paintDevice(
    QAbstractTextDocumentLayoutPrivate *self) {
  return self->paintDevice;
}

//  writes the data member QPaintDevice *
//      QAbstractTextDocumentLayoutPrivate::paintDevice
extern "C" Q_DECL_EXPORT
void ritual_set_34QAbstractTextDocumentLayoutPrivate11paintDevice(
    QAbstractTextDocumentLayoutPrivate *self,
    QPaintDevice *value) {
  self->paintDevice = value;
}

//  reads the data member QTextDocument *
//      QAbstractTextDocumentLayoutPrivate::document
extern "C" Q_DECL_EXPORT
QTextDocument *ritual_get_34QAbstractTextDocumentLayoutPrivate8document(
    QAbstractTextDocumentLayoutPrivate *self) {
  return self->document;
}

//  writes the data member QTextDocument *
//      QAbstractTextDocumentLayoutPrivate::document
extern "C" Q_DECL_EXPORT
void ritual_set_34QAbstractTextDocumentLayoutPrivate8document(
    QAbstractTextDocumentLayoutPrivate *self,
    QTextDocument *value) {
  self->document = value;
}

//  reads the data member QTextDocumentPrivate *
//      QAbstractTextDocumentLayoutPrivate::docPrivate
extern "C" Q_DECL_EXPORT
QTextDocumentPrivate *ritual_get_34QAbstractTextDocumentLayoutPrivate10docPrivate(
    QAbstractTextDocumentLayoutPrivate *self) {
  return self->docPrivate;
}

//  writes the data member QTextDocumentPrivate *
//      QAbstractTextDocumentLayoutPrivate::docPrivate
extern "C" Q_DECL_EXPORT
void ritual_set_34QAbstractTextDocumentLayoutPrivate10docPrivate(
    QAbstractTextDocumentLayoutPrivate *self,
    QTextDocumentPrivate *value) {
  self->docPrivate = value;
}
