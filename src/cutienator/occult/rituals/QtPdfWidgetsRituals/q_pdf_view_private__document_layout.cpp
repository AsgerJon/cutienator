//  Written by dev_tooling.RitualGenerator from the records of
//  QtPdfWidgets/6.12.0/QtPdfWidgets/private/qpdfview_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtPdfWidgets/QtPdfWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPdfWidgets/private/qpdfview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPdfViewPrivate::DocumentLayout::~DocumentLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPdfViewPrivate14DocumentLayoutD1Ev(
    QPdfViewPrivate::DocumentLayout *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>

//  QPdfViewPrivate::DocumentLayout::DocumentLayout()
extern "C" Q_DECL_EXPORT
QPdfViewPrivate::DocumentLayout *ritual_ZN15QPdfViewPrivate14DocumentLayoutC1Ev() {
  return new QPdfViewPrivate::DocumentLayout();
}

//  QPdfViewPrivate::DocumentLayout::DocumentLayout(const
//      QPdfViewPrivate::DocumentLayout &other)
extern "C" Q_DECL_EXPORT
QPdfViewPrivate::DocumentLayout *ritual_ZN15QPdfViewPrivate14DocumentLayoutC1ERKS0_(
    const QPdfViewPrivate::DocumentLayout *other) {
  return new QPdfViewPrivate::DocumentLayout(*other);
}

//  reads the data member QSize QPdfViewPrivate::DocumentLayout::documentSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_15QPdfViewPrivate14DocumentLayout12documentSize(
    QPdfViewPrivate::DocumentLayout *self) {
  return &self->documentSize;
}

//  writes the data member QSize
//      QPdfViewPrivate::DocumentLayout::documentSize
extern "C" Q_DECL_EXPORT
void ritual_set_15QPdfViewPrivate14DocumentLayout12documentSize(
    QPdfViewPrivate::DocumentLayout *self,
    const QSize *value) {
  self->documentSize = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPdfViewPrivate::DocumentLayout, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPdfViewPrivate_DocumentLayout() {
  return new QMetaType(QMetaType::fromType<QPdfViewPrivate::DocumentLayout>());
}
