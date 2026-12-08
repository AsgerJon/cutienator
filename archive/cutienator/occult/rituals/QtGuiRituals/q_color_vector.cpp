//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcolormatrix_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcolormatrix_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QColorVector::QColorVector()
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZN12QColorVectorC1Ev() {
  return new QColorVector();
}

//  QColorVector::QColorVector(float x, float y, float z, float w)
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZN12QColorVectorC1Effff(
    float x,
    float y,
    float z,
    float w) {
  return new QColorVector(x, y, z, w);
}

//  QColorVector QColorVector::fromXYChromaticity(QPointF chr)
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZN12QColorVector18fromXYChromaticityE7QPointF(
    const QPointF *chr) {
  return new QColorVector(QColorVector::fromXYChromaticity(*chr));
}

//  bool QColorVector::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QColorVector6isNullEv(const QColorVector *self) {
  return self->isNull();
}

//  bool QColorVector::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QColorVector7isValidEv(const QColorVector *self) {
  return self->isValid();
}

//  bool QColorVector::isValidChromaticity(const QPointF &chr)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QColorVector19isValidChromaticityERK7QPointF(
    const QPointF *chr) {
  return QColorVector::isValidChromaticity(*chr);
}

//  QColorVector QColorVector::operator*(float f) const
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZNK12QColorVectormlEf(
    const QColorVector *self,
    float f) {
  return new QColorVector(self->operator*(f));
}

//  QColorVector QColorVector::operator+(const QColorVector &v) const
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZNK12QColorVectorplERKS_(
    const QColorVector *self,
    const QColorVector *v) {
  return new QColorVector(self->operator+(*v));
}

//  QColorVector QColorVector::operator-(const QColorVector &v) const
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZNK12QColorVectormiERKS_(
    const QColorVector *self,
    const QColorVector *v) {
  return new QColorVector(self->operator-(*v));
}

//  void QColorVector::operator+=(const QColorVector &v)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorVectorpLERKS_(
    QColorVector *self,
    const QColorVector *v) {
  self->operator+=(*v);
}

//  QPointF QColorVector::toChromaticity() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK12QColorVector14toChromaticityEv(
    const QColorVector *self) {
  return new QPointF(self->toChromaticity());
}

//  QPointF QColorVector::D50Chromaticity()
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZN12QColorVector15D50ChromaticityEv() {
  return new QPointF(QColorVector::D50Chromaticity());
}

//  QPointF QColorVector::D65Chromaticity()
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZN12QColorVector15D65ChromaticityEv() {
  return new QPointF(QColorVector::D65Chromaticity());
}

//  QColorVector QColorVector::D50()
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZN12QColorVector3D50Ev() {
  return new QColorVector(QColorVector::D50());
}

//  QColorVector QColorVector::D65()
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZN12QColorVector3D65Ev() {
  return new QColorVector(QColorVector::D65());
}

//  QColorVector QColorVector::xyzToLab() const
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZNK12QColorVector8xyzToLabEv(const QColorVector *self) {
  return new QColorVector(self->xyzToLab());
}

//  QColorVector QColorVector::labToXyz() const
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZNK12QColorVector8labToXyzEv(const QColorVector *self) {
  return new QColorVector(self->labToXyz());
}

//  bool operator==(const QColorVector &lhs, const QColorVector &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK12QColorVectorS1_(
    const QColorVector *lhs,
    const QColorVector *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QColorVector &lhs, const QColorVector &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK12QColorVectorS1_(
    const QColorVector *lhs,
    const QColorVector *rhs) {
  return operator!=(*lhs, *rhs);
}

//  float QColorVector::fastCbrt(float x)
extern "C" Q_DECL_EXPORT
float ritual_ZN12QColorVector8fastCbrtEf(float x) {
  return QColorVector::fastCbrt(x);
}

//  QColorVector::~QColorVector()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorVectorD1Ev(QColorVector *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QColorVector::QColorVector(const QColorVector &other)
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZN12QColorVectorC1ERKS_(const QColorVector *other) {
  return new QColorVector(*other);
}

//  reads the data member float QColorVector::x
extern "C" Q_DECL_EXPORT
float ritual_get_12QColorVector1x(QColorVector *self) {
  return self->x;
}

//  writes the data member float QColorVector::x
extern "C" Q_DECL_EXPORT
void ritual_set_12QColorVector1x(QColorVector *self, float value) {
  self->x = value;
}

//  reads the data member float QColorVector::y
extern "C" Q_DECL_EXPORT
float ritual_get_12QColorVector1y(QColorVector *self) {
  return self->y;
}

//  writes the data member float QColorVector::y
extern "C" Q_DECL_EXPORT
void ritual_set_12QColorVector1y(QColorVector *self, float value) {
  self->y = value;
}

//  reads the data member float QColorVector::z
extern "C" Q_DECL_EXPORT
float ritual_get_12QColorVector1z(QColorVector *self) {
  return self->z;
}

//  writes the data member float QColorVector::z
extern "C" Q_DECL_EXPORT
void ritual_set_12QColorVector1z(QColorVector *self, float value) {
  self->z = value;
}

//  reads the data member float QColorVector::w
extern "C" Q_DECL_EXPORT
float ritual_get_12QColorVector1w(QColorVector *self) {
  return self->w;
}

//  writes the data member float QColorVector::w
extern "C" Q_DECL_EXPORT
void ritual_set_12QColorVector1w(QColorVector *self, float value) {
  self->w = value;
}

//  QList<QColorVector>::QList()
extern "C" Q_DECL_EXPORT
QList<QColorVector> *ritual_list_make_QColorVector() {
  return new QList<QColorVector>();
}

//  void QList<QColorVector>::append(const QColorVector &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QColorVector(
    QList<QColorVector> *self,
    const QColorVector *element) {
  self->append(*element);
}

//  qsizetype QList<QColorVector>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QColorVector(const QList<QColorVector> *self) {
  return self->size();
}

//  const QColorVector &QList<QColorVector>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QColorVector *ritual_list_at_QColorVector(
    const QList<QColorVector> *self,
    long long index) {
  return new QColorVector(self->at(index));
}

//  QList<QColorVector>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QColorVector(QList<QColorVector> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QColorVector, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QColorVector() {
  return new QMetaType(QMetaType::fromType<QColorVector>());
}

//  the QMetaType of QList<QColorVector>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QColorVector() {
  return new QMetaType(QMetaType::fromType<QList<QColorVector>>());
}

//  the QMetaSequence of QList<QColorVector>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QColorVector() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QColorVector>>());
}
