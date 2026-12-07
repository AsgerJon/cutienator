//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontdatabase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtFontSize::~QtFontSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtFontSizeD1Ev(QtFontSize *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtFontSize::QtFontSize()
extern "C" Q_DECL_EXPORT
QtFontSize *ritual_ZN10QtFontSizeC1Ev() {
  return new QtFontSize();
}

//  QtFontSize::QtFontSize(const QtFontSize &other)
extern "C" Q_DECL_EXPORT
QtFontSize *ritual_ZN10QtFontSizeC1ERKS_(const QtFontSize *other) {
  return new QtFontSize(*other);
}

//  reads the data member void * QtFontSize::handle
extern "C" Q_DECL_EXPORT
void *ritual_get_10QtFontSize6handle(QtFontSize *self) {
  return self->handle;
}

//  writes the data member void * QtFontSize::handle
extern "C" Q_DECL_EXPORT
void ritual_set_10QtFontSize6handle(QtFontSize *self, void *value) {
  self->handle = value;
}

//  reads the data member unsigned short QtFontSize::pixelSize
extern "C" Q_DECL_EXPORT
unsigned short ritual_get_10QtFontSize9pixelSize(QtFontSize *self) {
  return self->pixelSize;
}

//  writes the data member unsigned short QtFontSize::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_10QtFontSize9pixelSize(
    QtFontSize *self,
    unsigned short value) {
  self->pixelSize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtFontSize, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtFontSize() {
  return new QMetaType(QMetaType::fromType<QtFontSize>());
}
