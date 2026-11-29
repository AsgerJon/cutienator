//  Written by dev_tooling.RitualGenerator from the records of
//  QtPdfWidgets/6.12.0/QtPdfWidgets/private/qpdfpageselector_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtPdfWidgets/QtPdfWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPdfWidgets/6.12.0/QtPdfWidgets/private/qpdfpageselector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPdfPageSelectorPrivate::~QPdfPageSelectorPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPdfPageSelectorPrivateD1Ev(QPdfPageSelectorPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPdfPageSelectorPrivate::QPdfPageSelectorPrivate()
extern "C" Q_DECL_EXPORT
QPdfPageSelectorPrivate *ritual_ZN23QPdfPageSelectorPrivateC1Ev() {
  return new QPdfPageSelectorPrivate();
}

//  QPdfPageSelectorPrivate::QPdfPageSelectorPrivate(const
//      QPdfPageSelectorPrivate &other)
extern "C" Q_DECL_EXPORT
QPdfPageSelectorPrivate *ritual_ZN23QPdfPageSelectorPrivateC1ERKS_(
    const QPdfPageSelectorPrivate *other) {
  return new QPdfPageSelectorPrivate(*other);
}

//  reads the data member QPdfPageSelectorSpinBox *
//      QPdfPageSelectorPrivate::spinBox
extern "C" Q_DECL_EXPORT
QPdfPageSelectorSpinBox *ritual_get_23QPdfPageSelectorPrivate7spinBox(
    QPdfPageSelectorPrivate *self) {
  return self->spinBox;
}

//  writes the data member QPdfPageSelectorSpinBox *
//      QPdfPageSelectorPrivate::spinBox
extern "C" Q_DECL_EXPORT
void ritual_set_23QPdfPageSelectorPrivate7spinBox(
    QPdfPageSelectorPrivate *self,
    QPdfPageSelectorSpinBox *value) {
  self->spinBox = value;
}
