//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfixed_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfixed_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>

//  QFixedSize::QFixedSize()
extern "C" Q_DECL_EXPORT
QFixedSize *ritual_ZN10QFixedSizeC1Ev() {
  return new QFixedSize();
}

//  QFixedSize::QFixedSize(QFixed _width, QFixed _height)
extern "C" Q_DECL_EXPORT
QFixedSize *ritual_ZN10QFixedSizeC1E6QFixedS0_(
    const QFixed *_width,
    const QFixed *_height) {
  return new QFixedSize(*_width, *_height);
}

//  QSizeF QFixedSize::toSizeF() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK10QFixedSize7toSizeFEv(const QFixedSize *self) {
  return new QSizeF(self->toSizeF());
}

//  QFixedSize QFixedSize::fromSizeF(const QSizeF &s)
extern "C" Q_DECL_EXPORT
QFixedSize *ritual_ZN10QFixedSize9fromSizeFERK6QSizeF(const QSizeF *s) {
  return new QFixedSize(QFixedSize::fromSizeF(*s));
}

//  QFixedSize::~QFixedSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QFixedSizeD1Ev(QFixedSize *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QFixedSize::QFixedSize(const QFixedSize &other)
extern "C" Q_DECL_EXPORT
QFixedSize *ritual_ZN10QFixedSizeC1ERKS_(const QFixedSize *other) {
  return new QFixedSize(*other);
}

//  reads the data member QFixed QFixedSize::width
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_10QFixedSize5width(QFixedSize *self) {
  return &self->width;
}

//  writes the data member QFixed QFixedSize::width
extern "C" Q_DECL_EXPORT
void ritual_set_10QFixedSize5width(QFixedSize *self, const QFixed *value) {
  self->width = *value;
}

//  reads the data member QFixed QFixedSize::height
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_10QFixedSize6height(QFixedSize *self) {
  return &self->height;
}

//  writes the data member QFixed QFixedSize::height
extern "C" Q_DECL_EXPORT
void ritual_set_10QFixedSize6height(QFixedSize *self, const QFixed *value) {
  self->height = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFixedSize, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFixedSize() {
  return new QMetaType(QMetaType::fromType<QFixedSize>());
}
