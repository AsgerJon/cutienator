//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdistancefield_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdistancefield_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtGui/qpainterpath.h>

//  QDistanceFieldData::QDistanceFieldData()
extern "C" Q_DECL_EXPORT
QDistanceFieldData *ritual_ZN18QDistanceFieldDataC1Ev() {
  return new QDistanceFieldData();
}

//  QDistanceFieldData::QDistanceFieldData(const QDistanceFieldData &other)
extern "C" Q_DECL_EXPORT
QDistanceFieldData *ritual_ZN18QDistanceFieldDataC1ERKS_(
    const QDistanceFieldData *other) {
  return new QDistanceFieldData(*other);
}

//  QDistanceFieldData::~QDistanceFieldData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDistanceFieldDataD1Ev(QDistanceFieldData *self) {
  delete self;
}

//  QDistanceFieldData *QDistanceFieldData::create(const QSize &size)
extern "C" Q_DECL_EXPORT
QDistanceFieldData *ritual_ZN18QDistanceFieldData6createERK5QSize(
    const QSize *size) {
  return QDistanceFieldData::create(*size);
}

//  QDistanceFieldData *QDistanceFieldData::create(const QPainterPath &path,
//      bool doubleResolution)
extern "C" Q_DECL_EXPORT
QDistanceFieldData *ritual_ZN18QDistanceFieldData6createERK12QPainterPathb(
    const QPainterPath *path,
    bool doubleResolution) {
  return QDistanceFieldData::create(*path, doubleResolution);
}

//  QDistanceFieldData *QDistanceFieldData::create(QSize size, const
//      QPainterPath &path, bool doubleResolution)
extern "C" Q_DECL_EXPORT
QDistanceFieldData *ritual_ZN18QDistanceFieldData6createE5QSizeRK12QPainterPathb(
    const QSize *size,
    const QPainterPath *path,
    bool doubleResolution) {
  return QDistanceFieldData::create(*size, *path, doubleResolution);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member glyph_t QDistanceFieldData::glyph
extern "C" Q_DECL_EXPORT
glyph_t ritual_get_18QDistanceFieldData5glyph(QDistanceFieldData *self) {
  return self->glyph;
}

//  writes the data member glyph_t QDistanceFieldData::glyph
extern "C" Q_DECL_EXPORT
void ritual_set_18QDistanceFieldData5glyph(
    QDistanceFieldData *self,
    glyph_t value) {
  self->glyph = value;
}

//  reads the data member int QDistanceFieldData::width
extern "C" Q_DECL_EXPORT
int ritual_get_18QDistanceFieldData5width(QDistanceFieldData *self) {
  return self->width;
}

//  writes the data member int QDistanceFieldData::width
extern "C" Q_DECL_EXPORT
void ritual_set_18QDistanceFieldData5width(
    QDistanceFieldData *self,
    int value) {
  self->width = value;
}

//  reads the data member int QDistanceFieldData::height
extern "C" Q_DECL_EXPORT
int ritual_get_18QDistanceFieldData6height(QDistanceFieldData *self) {
  return self->height;
}

//  writes the data member int QDistanceFieldData::height
extern "C" Q_DECL_EXPORT
void ritual_set_18QDistanceFieldData6height(
    QDistanceFieldData *self,
    int value) {
  self->height = value;
}

//  reads the data member int QDistanceFieldData::nbytes
extern "C" Q_DECL_EXPORT
int ritual_get_18QDistanceFieldData6nbytes(QDistanceFieldData *self) {
  return self->nbytes;
}

//  writes the data member int QDistanceFieldData::nbytes
extern "C" Q_DECL_EXPORT
void ritual_set_18QDistanceFieldData6nbytes(
    QDistanceFieldData *self,
    int value) {
  self->nbytes = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDistanceFieldData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDistanceFieldData() {
  return new QMetaType(QMetaType::fromType<QDistanceFieldData>());
}
