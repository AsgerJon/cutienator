//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpainter_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpainter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpainterpath.h>
#include <QtGui/qtransform.h>
#include <QtGui/qregion.h>
#include <QtCore/qrect.h>

//  QPainterClipInfo::QPainterClipInfo()
extern "C" Q_DECL_EXPORT
QPainterClipInfo *ritual_ZN16QPainterClipInfoC1Ev() {
  return new QPainterClipInfo();
}

//  QPainterClipInfo::QPainterClipInfo(const QPainterPath &p,
//      Qt::ClipOperation op, const QTransform &m)
extern "C" Q_DECL_EXPORT
QPainterClipInfo *ritual_ZN16QPainterClipInfoC1ERK12QPainterPathN2Qt13ClipOperationERK10QTransform(
    const QPainterPath *p,
    Qt::ClipOperation op,
    const QTransform *m) {
  return new QPainterClipInfo(*p, op, *m);
}

//  QPainterClipInfo::QPainterClipInfo(const QRegion &r, Qt::ClipOperation
//      op, const QTransform &m)
extern "C" Q_DECL_EXPORT
QPainterClipInfo *ritual_ZN16QPainterClipInfoC1ERK7QRegionN2Qt13ClipOperationERK10QTransform(
    const QRegion *r,
    Qt::ClipOperation op,
    const QTransform *m) {
  return new QPainterClipInfo(*r, op, *m);
}

//  QPainterClipInfo::QPainterClipInfo(const QRect &r, Qt::ClipOperation op,
//      const QTransform &m)
extern "C" Q_DECL_EXPORT
QPainterClipInfo *ritual_ZN16QPainterClipInfoC1ERK5QRectN2Qt13ClipOperationERK10QTransform(
    const QRect *r,
    Qt::ClipOperation op,
    const QTransform *m) {
  return new QPainterClipInfo(*r, op, *m);
}

//  QPainterClipInfo::QPainterClipInfo(const QRectF &r, Qt::ClipOperation op,
//      const QTransform &m)
extern "C" Q_DECL_EXPORT
QPainterClipInfo *ritual_ZN16QPainterClipInfoC1ERK6QRectFN2Qt13ClipOperationERK10QTransform(
    const QRectF *r,
    Qt::ClipOperation op,
    const QTransform *m) {
  return new QPainterClipInfo(*r, op, *m);
}

//  QPainterClipInfo::~QPainterClipInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QPainterClipInfoD1Ev(QPainterClipInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QPainterClipInfo::QPainterClipInfo(const QPainterClipInfo &other)
extern "C" Q_DECL_EXPORT
QPainterClipInfo *ritual_ZN16QPainterClipInfoC1ERKS_(
    const QPainterClipInfo *other) {
  return new QPainterClipInfo(*other);
}

//  reads the data member ClipType QPainterClipInfo::clipType
extern "C" Q_DECL_EXPORT
QPainterClipInfo::ClipType ritual_get_16QPainterClipInfo8clipType(
    QPainterClipInfo *self) {
  return self->clipType;
}

//  writes the data member ClipType QPainterClipInfo::clipType
extern "C" Q_DECL_EXPORT
void ritual_set_16QPainterClipInfo8clipType(
    QPainterClipInfo *self,
    QPainterClipInfo::ClipType value) {
  self->clipType = value;
}

//  reads the data member QTransform QPainterClipInfo::matrix
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_16QPainterClipInfo6matrix(QPainterClipInfo *self) {
  return &self->matrix;
}

//  writes the data member QTransform QPainterClipInfo::matrix
extern "C" Q_DECL_EXPORT
void ritual_set_16QPainterClipInfo6matrix(
    QPainterClipInfo *self,
    const QTransform *value) {
  self->matrix = *value;
}

//  reads the data member Qt::ClipOperation QPainterClipInfo::operation
extern "C" Q_DECL_EXPORT
Qt::ClipOperation ritual_get_16QPainterClipInfo9operation(
    QPainterClipInfo *self) {
  return self->operation;
}

//  writes the data member Qt::ClipOperation QPainterClipInfo::operation
extern "C" Q_DECL_EXPORT
void ritual_set_16QPainterClipInfo9operation(
    QPainterClipInfo *self,
    Qt::ClipOperation value) {
  self->operation = value;
}

//  reads the data member QPainterPath QPainterClipInfo::path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_16QPainterClipInfo4path(QPainterClipInfo *self) {
  return &self->path;
}

//  writes the data member QPainterPath QPainterClipInfo::path
extern "C" Q_DECL_EXPORT
void ritual_set_16QPainterClipInfo4path(
    QPainterClipInfo *self,
    const QPainterPath *value) {
  self->path = *value;
}

//  reads the data member QRegion QPainterClipInfo::region
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_16QPainterClipInfo6region(QPainterClipInfo *self) {
  return &self->region;
}

//  writes the data member QRegion QPainterClipInfo::region
extern "C" Q_DECL_EXPORT
void ritual_set_16QPainterClipInfo6region(
    QPainterClipInfo *self,
    const QRegion *value) {
  self->region = *value;
}

//  reads the data member QRect QPainterClipInfo::rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_16QPainterClipInfo4rect(QPainterClipInfo *self) {
  return &self->rect;
}

//  writes the data member QRect QPainterClipInfo::rect
extern "C" Q_DECL_EXPORT
void ritual_set_16QPainterClipInfo4rect(
    QPainterClipInfo *self,
    const QRect *value) {
  self->rect = *value;
}

//  reads the data member QRectF QPainterClipInfo::rectf
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_16QPainterClipInfo5rectf(QPainterClipInfo *self) {
  return &self->rectf;
}

//  writes the data member QRectF QPainterClipInfo::rectf
extern "C" Q_DECL_EXPORT
void ritual_set_16QPainterClipInfo5rectf(
    QPainterClipInfo *self,
    const QRectF *value) {
  self->rectf = *value;
}

//  QList<QPainterClipInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QPainterClipInfo> *ritual_list_make_QPainterClipInfo() {
  return new QList<QPainterClipInfo>();
}

//  void QList<QPainterClipInfo>::append(const QPainterClipInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPainterClipInfo(
    QList<QPainterClipInfo> *self,
    const QPainterClipInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QPainterClipInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPainterClipInfo(
    const QList<QPainterClipInfo> *self) {
  return self->size();
}

//  const QPainterClipInfo &QList<QPainterClipInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QPainterClipInfo *ritual_list_at_QPainterClipInfo(
    const QList<QPainterClipInfo> *self,
    long long index) {
  return new QPainterClipInfo(self->at(index));
}

//  QList<QPainterClipInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPainterClipInfo(QList<QPainterClipInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPainterClipInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPainterClipInfo() {
  return new QMetaType(QMetaType::fromType<QPainterClipInfo>());
}

//  the QMetaType of QList<QPainterClipInfo>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPainterClipInfo() {
  return new QMetaType(QMetaType::fromType<QList<QPainterClipInfo>>());
}

//  the QMetaSequence of QList<QPainterClipInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPainterClipInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPainterClipInfo>>());
}
