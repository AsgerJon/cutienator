//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qabstracttextdocumentlayout.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qabstracttextdocumentlayout.h>

//  QAbstractTextDocumentLayout::PaintContext::PaintContext()
extern "C" Q_DECL_EXPORT
QAbstractTextDocumentLayout::PaintContext *ritual_ZN27QAbstractTextDocumentLayout12PaintContextC1Ev() {
  return new QAbstractTextDocumentLayout::PaintContext();
}

//  QAbstractTextDocumentLayout::PaintContext::~PaintContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAbstractTextDocumentLayout12PaintContextD1Ev(
    QAbstractTextDocumentLayout::PaintContext *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qpalette.h>
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  QAbstractTextDocumentLayout::PaintContext::PaintContext(const
//      QAbstractTextDocumentLayout::PaintContext &other)
extern "C" Q_DECL_EXPORT
QAbstractTextDocumentLayout::PaintContext *ritual_ZN27QAbstractTextDocumentLayout12PaintContextC1ERKS0_(
    const QAbstractTextDocumentLayout::PaintContext *other) {
  return new QAbstractTextDocumentLayout::PaintContext(*other);
}

//  reads the data member int
//      QAbstractTextDocumentLayout::PaintContext::cursorPosition
extern "C" Q_DECL_EXPORT
int ritual_get_27QAbstractTextDocumentLayout12PaintContext14cursorPosition(
    QAbstractTextDocumentLayout::PaintContext *self) {
  return self->cursorPosition;
}

//  writes the data member int
//      QAbstractTextDocumentLayout::PaintContext::cursorPosition
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractTextDocumentLayout12PaintContext14cursorPosition(
    QAbstractTextDocumentLayout::PaintContext *self,
    int value) {
  self->cursorPosition = value;
}

//  reads the data member QPalette
//      QAbstractTextDocumentLayout::PaintContext::palette
extern "C" Q_DECL_EXPORT
QPalette *ritual_get_27QAbstractTextDocumentLayout12PaintContext7palette(
    QAbstractTextDocumentLayout::PaintContext *self) {
  return &self->palette;
}

//  writes the data member QPalette
//      QAbstractTextDocumentLayout::PaintContext::palette
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractTextDocumentLayout12PaintContext7palette(
    QAbstractTextDocumentLayout::PaintContext *self,
    const QPalette *value) {
  self->palette = *value;
}

//  reads the data member QRectF
//      QAbstractTextDocumentLayout::PaintContext::clip
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_27QAbstractTextDocumentLayout12PaintContext4clip(
    QAbstractTextDocumentLayout::PaintContext *self) {
  return &self->clip;
}

//  writes the data member QRectF
//      QAbstractTextDocumentLayout::PaintContext::clip
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractTextDocumentLayout12PaintContext4clip(
    QAbstractTextDocumentLayout::PaintContext *self,
    const QRectF *value) {
  self->clip = *value;
}

//  reads the data member QList<Selection>
//      QAbstractTextDocumentLayout::PaintContext::selections
extern "C" Q_DECL_EXPORT
QList<QAbstractTextDocumentLayout::Selection> *ritual_get_27QAbstractTextDocumentLayout12PaintContext10selections(
    QAbstractTextDocumentLayout::PaintContext *self) {
  return &self->selections;
}

//  writes the data member QList<Selection>
//      QAbstractTextDocumentLayout::PaintContext::selections
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractTextDocumentLayout12PaintContext10selections(
    QAbstractTextDocumentLayout::PaintContext *self,
    const QList<QAbstractTextDocumentLayout::Selection> *value) {
  self->selections = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractTextDocumentLayout::PaintContext, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractTextDocumentLayout_PaintContext() {
  return new QMetaType(QMetaType::fromType<QAbstractTextDocumentLayout::PaintContext>());
}
