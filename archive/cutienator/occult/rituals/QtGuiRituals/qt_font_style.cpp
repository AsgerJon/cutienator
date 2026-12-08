//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontdatabase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtFontStyle::QtFontStyle(const Key &k)
extern "C" Q_DECL_EXPORT
QtFontStyle *ritual_ZN11QtFontStyleC1ERKNS_3KeyE(const QtFontStyle::Key *k) {
  return new QtFontStyle(*k);
}

//  QtFontStyle::~QtFontStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QtFontStyleD1Ev(QtFontStyle *self) {
  delete self;
}

//  QtFontSize *QtFontStyle::pixelSize(unsigned short size, bool a1)
extern "C" Q_DECL_EXPORT
QtFontSize *ritual_ZN11QtFontStyle9pixelSizeEtb(
    QtFontStyle *self,
    unsigned short size,
    bool a1) {
  return self->pixelSize(size, a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QtFontStyle::QtFontStyle(const QtFontStyle &other)
extern "C" Q_DECL_EXPORT
QtFontStyle *ritual_ZN11QtFontStyleC1ERKS_(const QtFontStyle *other) {
  return new QtFontStyle(*other);
}

//  reads the data member Key QtFontStyle::key
extern "C" Q_DECL_EXPORT
QtFontStyle::Key *ritual_get_11QtFontStyle3key(QtFontStyle *self) {
  return &self->key;
}

//  writes the data member Key QtFontStyle::key
extern "C" Q_DECL_EXPORT
void ritual_set_11QtFontStyle3key(
    QtFontStyle *self,
    const QtFontStyle::Key *value) {
  self->key = *value;
}

//  reads the data member bool QtFontStyle::bitmapScalable
extern "C" Q_DECL_EXPORT
bool ritual_get_11QtFontStyle14bitmapScalable(QtFontStyle *self) {
  return self->bitmapScalable;
}

//  writes the data member bool QtFontStyle::bitmapScalable
extern "C" Q_DECL_EXPORT
void ritual_set_11QtFontStyle14bitmapScalable(
    QtFontStyle *self,
    bool value) {
  self->bitmapScalable = value;
}

//  reads the data member bool QtFontStyle::smoothScalable
extern "C" Q_DECL_EXPORT
bool ritual_get_11QtFontStyle14smoothScalable(QtFontStyle *self) {
  return self->smoothScalable;
}

//  writes the data member bool QtFontStyle::smoothScalable
extern "C" Q_DECL_EXPORT
void ritual_set_11QtFontStyle14smoothScalable(
    QtFontStyle *self,
    bool value) {
  self->smoothScalable = value;
}

//  reads the data member int QtFontStyle::count
extern "C" Q_DECL_EXPORT
int ritual_get_11QtFontStyle5count(QtFontStyle *self) {
  return self->count;
}

//  writes the data member int QtFontStyle::count
extern "C" Q_DECL_EXPORT
void ritual_set_11QtFontStyle5count(QtFontStyle *self, int value) {
  self->count = value;
}

//  reads the data member QtFontSize * QtFontStyle::pixelSizes
extern "C" Q_DECL_EXPORT
QtFontSize *ritual_get_11QtFontStyle10pixelSizes(QtFontStyle *self) {
  return self->pixelSizes;
}

//  writes the data member QtFontSize * QtFontStyle::pixelSizes
extern "C" Q_DECL_EXPORT
void ritual_set_11QtFontStyle10pixelSizes(
    QtFontStyle *self,
    QtFontSize *value) {
  self->pixelSizes = value;
}

//  reads the data member QString QtFontStyle::styleName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QtFontStyle9styleName(QtFontStyle *self) {
  return new QString(self->styleName);
}

//  writes the data member QString QtFontStyle::styleName
extern "C" Q_DECL_EXPORT
void ritual_set_11QtFontStyle9styleName(
    QtFontStyle *self,
    const QString *value) {
  self->styleName = *value;
}

//  reads the data member bool QtFontStyle::antialiased
extern "C" Q_DECL_EXPORT
bool ritual_get_11QtFontStyle11antialiased(QtFontStyle *self) {
  return self->antialiased;
}

//  writes the data member bool QtFontStyle::antialiased
extern "C" Q_DECL_EXPORT
void ritual_set_11QtFontStyle11antialiased(QtFontStyle *self, bool value) {
  self->antialiased = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtFontStyle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtFontStyle() {
  return new QMetaType(QMetaType::fromType<QtFontStyle>());
}
