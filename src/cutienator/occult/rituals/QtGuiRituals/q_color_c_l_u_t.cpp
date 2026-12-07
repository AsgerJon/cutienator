//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcolorclut_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcolorclut_p.h>
#include <QtGui/private/qcolormatrix_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QColorVector QColorCLUT::interpolate(const QColorVector &a, const
//      QColorVector &b, float t)
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZN10QColorCLUT11interpolateERK12QColorVectorS2_f(
    const QColorVector *a,
    const QColorVector *b,
    float t) {
  return new QColorVector(QColorCLUT::interpolate(*a, *b, t));
}

//  void QColorCLUT::interpolateIn(QColorVector &a, const QColorVector &b,
//      float t)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QColorCLUT13interpolateInER12QColorVectorRKS0_f(
    QColorVector *a,
    const QColorVector *b,
    float t) {
  QColorCLUT::interpolateIn(*a, *b, t);
}

//  bool QColorCLUT::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QColorCLUT7isEmptyEv(const QColorCLUT *self) {
  return self->isEmpty();
}

//  QColorVector QColorCLUT::apply(const QColorVector &v) const
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZNK10QColorCLUT5applyERK12QColorVector(
    const QColorCLUT *self,
    const QColorVector *v) {
  return new QColorVector(self->apply(*v));
}

//  QColorCLUT::~QColorCLUT()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QColorCLUTD1Ev(QColorCLUT *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QColorCLUT::QColorCLUT()
extern "C" Q_DECL_EXPORT
QColorCLUT *ritual_ZN10QColorCLUTC1Ev() {
  return new QColorCLUT();
}

//  QColorCLUT::QColorCLUT(const QColorCLUT &other)
extern "C" Q_DECL_EXPORT
QColorCLUT *ritual_ZN10QColorCLUTC1ERKS_(const QColorCLUT *other) {
  return new QColorCLUT(*other);
}

//  reads the data member uint32_t QColorCLUT::gridPointsX
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_10QColorCLUT11gridPointsX(QColorCLUT *self) {
  return self->gridPointsX;
}

//  writes the data member uint32_t QColorCLUT::gridPointsX
extern "C" Q_DECL_EXPORT
void ritual_set_10QColorCLUT11gridPointsX(QColorCLUT *self, uint32_t value) {
  self->gridPointsX = value;
}

//  reads the data member uint32_t QColorCLUT::gridPointsY
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_10QColorCLUT11gridPointsY(QColorCLUT *self) {
  return self->gridPointsY;
}

//  writes the data member uint32_t QColorCLUT::gridPointsY
extern "C" Q_DECL_EXPORT
void ritual_set_10QColorCLUT11gridPointsY(QColorCLUT *self, uint32_t value) {
  self->gridPointsY = value;
}

//  reads the data member uint32_t QColorCLUT::gridPointsZ
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_10QColorCLUT11gridPointsZ(QColorCLUT *self) {
  return self->gridPointsZ;
}

//  writes the data member uint32_t QColorCLUT::gridPointsZ
extern "C" Q_DECL_EXPORT
void ritual_set_10QColorCLUT11gridPointsZ(QColorCLUT *self, uint32_t value) {
  self->gridPointsZ = value;
}

//  reads the data member uint32_t QColorCLUT::gridPointsW
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_10QColorCLUT11gridPointsW(QColorCLUT *self) {
  return self->gridPointsW;
}

//  writes the data member uint32_t QColorCLUT::gridPointsW
extern "C" Q_DECL_EXPORT
void ritual_set_10QColorCLUT11gridPointsW(QColorCLUT *self, uint32_t value) {
  self->gridPointsW = value;
}

//  reads the data member QList<QColorVector> QColorCLUT::table
extern "C" Q_DECL_EXPORT
QList<QColorVector> *ritual_get_10QColorCLUT5table(QColorCLUT *self) {
  return &self->table;
}

//  writes the data member QList<QColorVector> QColorCLUT::table
extern "C" Q_DECL_EXPORT
void ritual_set_10QColorCLUT5table(
    QColorCLUT *self,
    const QList<QColorVector> *value) {
  self->table = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QColorCLUT, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QColorCLUT() {
  return new QMetaType(QMetaType::fromType<QColorCLUT>());
}
